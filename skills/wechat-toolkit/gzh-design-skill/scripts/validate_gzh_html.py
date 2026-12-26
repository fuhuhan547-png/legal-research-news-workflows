#!/usr/bin/env python3
"""微信公众号 HTML 合规校验 + 排版体检。

把 SKILL.md 里"必须遵守的平台限制"从模型自觉变成确定性兜底。
排版生成后必跑：检查禁用标签/属性/样式，核查文字节点是否用 <span leaf="">
包裹（公众号编辑器粘贴后保持样式的关键），并输出结构化排版诊断
（字数/阅读时长、段落长度、表格数、断点密度、强调与加粗、字体白名单、图片规格）。

用法:
    validate_gzh_html.py <file.html> [--json]
    validate_gzh_html.py --stdin < file.html [--json]

状态: BLOCK（有 ERROR，必须修复）/ CHECK（有 WARNING）/ PASS（完全合规）
退出码: 1 = 有 ERROR（会被公众号过滤或粘贴后样式丢失）; 0 = 通过。
"""

import argparse
import json
import re
import sys
from html.parser import HTMLParser

# (正则, 级别, 说明) —— ERROR 会被公众号编辑器过滤掉或导致样式失效
FORBIDDEN = [
    (re.compile(r"<style[\s>]", re.I), "ERROR", "<style> 标签会被过滤，样式必须内联"),
    (re.compile(r"<script[\s>]", re.I), "ERROR", "<script> 标签会被过滤"),
    (re.compile(r"</?div[\s>]", re.I), "ERROR", "<div> 会被改写，请用 <section>"),
    (re.compile(r"<link[\s>]", re.I), "ERROR", "外部 <link>（CSS/字体）会被过滤"),
    (re.compile(r"\sclass\s*=", re.I), "ERROR", "class 属性会被剥离，请用内联 style"),
    (re.compile(r"\sid\s*=", re.I), "ERROR", "id 属性会被剥离"),
    (re.compile(r"position\s*:\s*(fixed|absolute|sticky)", re.I), "ERROR",
     "position fixed/absolute/sticky 不被支持"),
    (re.compile(r"float\s*:", re.I), "ERROR", "float 不被支持"),
    (re.compile(r"@media", re.I), "ERROR", "@media 媒体查询不被支持"),
    (re.compile(r"@keyframes", re.I), "ERROR", "@keyframes 动画不被支持"),
    (re.compile(r"@import", re.I), "ERROR", "@import 不被支持"),
    (re.compile(r"@font-face", re.I), "ERROR", "@font-face 自定义字体不被支持，只用系统字体"),
    (re.compile(r"display\s*:\s*grid", re.I), "ERROR", "display:grid 不被支持，请用 table/inline-block"),
    (re.compile(r"var\s*\(\s*--", re.I), "ERROR", "CSS 变量 var(--x) 不被支持，请写死值"),
    (re.compile(r"url\s*\(\s*['\"]?https?://[^)]*\.(woff2?|ttf|otf|eot)", re.I),
     "ERROR", "外部字体不被支持"),
]

# 防溢出：公众号「存在特殊排版／居中不一致／宽度差异／溢出」提示的高发写法
OVERFLOW = [
    (re.compile(r"display\s*:\s*(inline-)?flex", re.I), "ERROR",
     "display:flex 在公众号易失效，导致编号错位/掉行/两列溢出；"
     "并排改用 display:table + table-cell 或 inline-block"),
    (re.compile(r"(?<![\w-])(?:row-|column-)?gap\s*:", re.I), "ERROR",
     "gap 不被公众号支持，改用元素 margin"),
    (re.compile(r"text-align\s*:\s*justify", re.I), "ERROR",
     "text-align:justify 在窄屏会拉大字距、行末顶破容器；正文改 text-align:left"),
    (re.compile(r"max-width\s*:\s*\d+px", re.I), "ERROR",
     "容器固定 max-width 会导致不同屏幕宽度不一致；改 width:100%;max-width:100%"),
    (re.compile(r"margin\s*:\s*0\s+auto", re.I), "ERROR",
     "margin:0 auto 在公众号居中不稳定；宽度改 width:100% 自适应"),
    (re.compile(r"calc\s*\(", re.I), "ERROR", "calc() 不被支持，改用固定值或百分比"),
    (re.compile(r"\d+(?:\.\d+)?v(w|h)\b", re.I), "ERROR", "vw/vh 不被支持，改用百分比"),
    (re.compile(r"transform\s*:", re.I), "ERROR", "transform 不被支持"),
    (re.compile(r"overflow-x\s*:", re.I), "WARNING",
     "overflow-x 会把超出内容直接裁掉，改用宽度自适应"),
]

CJK = re.compile(r"[一-鿿㐀-䶿]")
SKIP_TAGS = {"head", "title", "style", "script"}  # 不参与公众号正文粘贴的区域
# 中文字后紧跟半角逗号/分号/叹号/问号（应改全角）；只查"中文在前"避免中英混排误伤
HALF_PUNCT = re.compile(r"[一-鿿㐀-䶿][,;!?]")
ASCII_QUOTE = re.compile(r"[\"']")
# 代码区特征：等宽字体或 white-space:pre —— 其内半角符号是正常的
CODE_STYLE = re.compile(r"monospace|white-space\s*:\s*pre|courier|consolas|sf mono", re.I)

# 文字颜色（硬规则 21）：浅底文字纯黑 #000000，深底反白纯白 #FFFFFF；禁止灰色 / 主题色文字
COLOR_DECL = re.compile(r"(?<![-\w])color\s*:\s*([^;\"'}>]+)", re.I)
HEX_COLOR = re.compile(r"^#([0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$")
RGB_COLOR = re.compile(r"^rgba?\(\s*([^)]+)\)$")
GRAY_NAMES = {
    "gray", "grey", "silver", "darkgray", "darkgrey", "lightgray", "lightgrey",
    "dimgray", "dimgrey", "gainsboro", "whitesmoke", "slategray", "slategrey",
    "lightslategray", "lightslategrey", "darkslategray", "darkslategrey",
}

# 字体白名单（系统字体 + 开源字体）：只允许这些，商用字库一律 ERROR
FONT_SAFE = {
    "serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui",
    "-apple-system", "blinkmacsystemfont", "inherit", "initial", "unset",
    "pingfang sc", "hiragino sans gb", "hiragino sans", "heiti sc", "heiti tc",
    "microsoft yahei", "microsoft jhenghei", "simsun", "nsimsun", "simhei",
    "simkai", "kaiti sc", "stkaiti", "songti sc", "stsong", "stsongti-sc",
    "fangsong", "stfangsong", "stfangso", "noto sans sc", "noto serif sc",
    "noto sans", "noto serif", "source han sans sc", "source han serif sc",
    "思源黑体", "思源宋体", "思源黑体 cn", "思源宋体 cn",
    "georgia", "times new roman", "times", "arial", "arial black", "helvetica",
    "helvetica neue", "verdana", "tahoma", "trebuchet ms", "segoe ui",
    "calibri", "cambria", "garamond", "palatino", "palatino linotype",
    "book antiqua", "courier new", "courier", "consolas", "monaco", "menlo",
    "sf mono", "sfmono-regular", "ui-monospace", "impact", "lucida grande",
    "lucida sans unicode",
}
COMMERCIAL_FONT = re.compile(
    r"方正|汉仪|造字工房|文鼎|华康|蒙纳|叶根友|段宁|字魂|庞门正道|书体坊|锐字|"
    r"monotype|fz[a-z]|hy[a-z]|arphic", re.I)
STYLE_ATTR = re.compile(r"\bstyle\s*=\s*([\"'])(.*?)\1", re.I | re.S)
FONT_DECL = re.compile(r"font-family\s*:\s*([^;]+)", re.I)


def classify_text_color(raw):
    """返回 black / white / gray / colored / other。"""
    v = re.sub(r"\s*!important\s*$", "", raw.strip().lower())
    if v in ("#000", "#000000", "black", "inherit", "currentcolor"):
        return "black"
    if v in ("#fff", "#ffffff", "white"):
        return "white"
    if v in GRAY_NAMES:
        return "gray"
    m = HEX_COLOR.match(v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            r, g, b = (int(c * 2, 16) for c in h[:3])
            a = int(h[3] * 2, 16) if len(h) == 4 else 255
        else:
            r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
            a = int(h[6:8], 16) if len(h) == 8 else 255
        if a < 255:
            return "gray"  # 半透明文字会显得发灰
        if r == g == b:
            if r == 0:
                return "black"
            if r == 255:
                return "white"
            return "gray"
        return "colored"
    m = RGB_COLOR.match(v)
    if m:
        parts = [p for p in re.split(r"[\s,/]+", m.group(1).strip()) if p]
        if len(parts) >= 3:
            try:
                vals = [float(p[:-1]) * 2.55 if p.endswith("%") else float(p) for p in parts[:4]]
            except ValueError:
                return "other"
            alpha = 1.0
            if len(vals) == 4:
                alpha = vals[3] / 255 if vals[3] > 1 else vals[3]
            if alpha < 1:
                return "gray"
            if abs(vals[0] - vals[1]) < 1 and abs(vals[1] - vals[2]) < 1:
                if vals[0] <= 0:
                    return "black"
                if vals[0] >= 255:
                    return "white"
                return "gray"
            return "colored"
    return "other"


def find_bad_text_colors(html):
    """统计非纯黑/纯白文字 color 声明，返回 [(原始值, 次数, 类别)]。"""
    counts = {}
    for m in COLOR_DECL.finditer(html):
        raw = m.group(1).strip()
        kind = classify_text_color(raw)
        if kind in ("black", "white"):
            continue
        key = re.sub(r"\s+", " ", raw)
        c = counts.setdefault(key, [0, kind])
        c[0] += 1
    return [(k, c[0], c[1]) for k, c in counts.items()]


def find_fonts(html):
    """返回 (commercial, unknown, all_families)。"""
    commercial, unknown, seen = [], [], set()
    for sm in STYLE_ATTR.finditer(html):
        for fm in FONT_DECL.finditer(sm.group(2)):
            for part in fm.group(1).split(","):
                name = part.strip().strip("\"'").strip()
                if not name:
                    continue
                low = name.lower()
                low = re.sub(r"\s+", " ", low)
                if not low or low.startswith("var(") or low in seen:
                    continue
                seen.add(low)
                if COMMERCIAL_FONT.search(low):
                    commercial.append(name)
                elif low not in FONT_SAFE:
                    unknown.append(name)
    return commercial, unknown, sorted(seen)


def find_image_issues(html):
    """图片规格自检：占位图未替换 / 不支持格式 / 内嵌过大 / 缺 max-width。"""
    warns = []
    tags = re.findall(r"<img\b[^>]*>", html, re.I)
    missing_mw = 0
    for t in tags:
        if "max-width" not in t.lower():
            missing_mw += 1
        sm = re.search(r"\bsrc\s*=\s*([\"'])(.*?)\1", t, re.I | re.S)
        src = (sm.group(2) if sm else "").strip()
        low = src.lower()
        if not src or "{{" in src or "图片URL" in src or "名片或引导图URL" in src:
            warns.append("图片 src 仍是占位符，发布前必须换成真实图片 URL 或删掉整块")
            continue
        if low.startswith("data:image/"):
            fmt = low.split(";")[0].split("/")[1]
            est_kb = int(len(src) * 3 / 4 / 1024)
            if fmt == "webp":
                warns.append("图片使用 WebP（公众号编辑器兼容性差），请转 JPG/PNG")
            elif fmt in ("bmp", "tiff", "tif", "svg+xml"):
                warns.append(f"图片格式 data:image/{fmt} 不被公众号支持，请转 JPG/PNG")
            if fmt == "gif" and est_kb > 640:
                warns.append(f"内嵌 GIF 约 {est_kb}KB，建议压到 ≤640KB（≤640px 宽）")
            elif est_kb > 500:
                warns.append(f"内嵌图片约 {est_kb}KB，超过 500KB 建议压缩（正文图 750–1080px 宽）")
        else:
            path = low.split("?")[0].split("#")[0]
            if path.endswith(".webp"):
                warns.append("图片使用 WebP（公众号编辑器兼容性差），请转 JPG/PNG")
            elif path.endswith((".bmp", ".tif", ".tiff", ".svg")):
                warns.append("图片格式为 BMP/TIFF/SVG，公众号不支持外链 SVG 且前两者不被支持，请转 JPG/PNG")
    if tags and missing_mw:
        warns.append(f"有 {missing_mw} 张图片未设 max-width:100%，窄屏可能溢出容器")
    return warns, len(tags)


def analyze(html):
    """排版体检指标（启发式，用于交付说明，不参与 ERROR/WARNING 判定）。"""
    body = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    visible = re.sub(r"<[^>]+>", "", body)
    cjk = len(CJK.findall(visible))
    chars = len(re.sub(r"\s+", "", visible))

    paras = []
    for m in re.finditer(r"(?is)<p\b[^>]*>(.*?)</p>", body):
        txt = re.sub(r"<[^>]+>", "", m.group(1))
        n = len(re.sub(r"\s+", "", txt))
        if n > 0:
            paras.append((n, m.group(0)))
    plens = [n for n, _ in paras]
    over95 = [n for n in plens if n > 95]
    strong_in_p = sum(len(re.findall(r"<strong\b", h, re.I)) for _, h in paras)
    ls_in_p = sum(1 for _, h in paras if re.search(r"letter-spacing\s*:", h, re.I))

    tables = len(re.findall(r"<table\b", html, re.I))
    imgs = len(re.findall(r"<img\b", html, re.I))
    headings = len(re.findall(r"<h[1-6]\b", html, re.I))
    anchors = 0
    for m in STYLE_ATTR.finditer(body):
        st = m.group(2)
        if re.search(r"border-left\s*:", st, re.I) and re.search(r"background", st, re.I):
            anchors += 1
    breaks = headings + imgs + tables + anchors
    strong_total = len(re.findall(r"<strong\b", html, re.I))
    box_shadows = len(re.findall(r"box-shadow\s*:", body, re.I))
    font_sizes = sorted({m.group(1) for m in re.finditer(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", body, re.I)})

    return {
        "chars": cjk,
        "chars_with_punct": chars,
        "reading_minutes": max(1, round(cjk / 450)) if cjk else 0,
        "paragraphs": len(plens),
        "paragraph_avg_chars": round(sum(plens) / len(plens), 1) if plens else 0,
        "paragraph_max_chars": max(plens) if plens else 0,
        "paragraphs_over_95": len(over95),
        "over_95_lengths": over95[:10],
        "tables": tables,
        "images": imgs,
        "headings": headings,
        "anchor_blocks": anchors,
        "visual_breaks": breaks,
        "chars_per_break": round(cjk / breaks) if breaks and cjk else None,
        "strong_total": strong_total,
        "strong_in_paragraphs": strong_in_p,
        "letter_spacing_paragraphs": ls_in_p,
        "box_shadows": box_shadows,
        "font_sizes": font_sizes,
    }


def diagnose(metrics):
    """把指标翻译成可读体检结论 [(level, text)]，不含 ERROR 级。"""
    notes = []
    if metrics["paragraphs"] and metrics["paragraphs_over_95"]:
        notes.append(("WARN", f"单段 >95 字：{metrics['paragraphs_over_95']} 段"
                      f"（最长 {metrics['paragraph_max_chars']} 字）——按语义拆段"))
    t = metrics["tables"]
    if t > 3:
        notes.append(("WARN", f"表格 {t} 个，超过建议的 2–3 个——只留最必要的对照"))
    if metrics["strong_in_paragraphs"]:
        notes.append(("WARN", f"正文段落出现 <strong> {metrics['strong_in_paragraphs']} 处"
                      "（硬规则 5：正文不加粗，改独立成段或竖条块）"))
    if metrics["letter_spacing_paragraphs"]:
        notes.append(("WARN", f"正文段落含 letter-spacing {metrics['letter_spacing_paragraphs']} 处"
                      "（窄屏行末易溢出，正文不写字距）"))
    cpb = metrics["chars_per_break"]
    if metrics["chars"] >= 300:
        if cpb is None or cpb > 550:
            notes.append(("WARN", f"结构断点稀疏：约每 {cpb or metrics['chars']} 字 1 个"
                          "（建议每 300–400 字一个：小标题/图片/结论框/分隔线）"))
        elif cpb < 120:
            notes.append(("INFO", f"结构断点较密：约每 {cpb} 字 1 个，注意别让页面碎片化"))
    if metrics["chars"] and cpb and 300 <= cpb <= 400:
        notes.append(("INFO", f"断点密度健康：约每 {cpb} 字 1 个"))
    if metrics["anchor_blocks"] > 5:
        notes.append(("WARN", f"锚点块（左竖条/浅底强调块）约 {metrics['anchor_blocks']} 处，"
                      "硬规则 11：全篇强调 ≤5 处"))
    return notes


class LeafChecker(HTMLParser):
    """检查每个非空文本节点是否处于 <span leaf> 内。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []           # [(tag, is_leaf, is_code)]
        self.leaf_depth = 0       # 处于 span[leaf] 内的嵌套计数
        self.code_depth = 0       # 处于代码区（等宽/pre）内的嵌套计数
        self.span_leaf_count = 0  # 全文 span leaf 总数
        self.unwrapped = []       # (文本片段, 父标签) —— 未被 leaf 包裹的中文文本
        self.half_punct = []      # 正文里疑似半角标点的片段

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        is_leaf = tag == "span" and "leaf" in ad
        is_code = bool(CODE_STYLE.search(ad.get("style", "") or ""))
        if is_leaf:
            self.span_leaf_count += 1
            self.leaf_depth += 1
        if is_code:
            self.code_depth += 1
        self.stack.append((tag, is_leaf, is_code))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for _, was_leaf, was_code in self.stack[i:]:
                    if was_leaf:
                        self.leaf_depth -= 1
                    if was_code:
                        self.code_depth -= 1
                del self.stack[i:]
                break

    def handle_data(self, data):
        text = data.strip()
        if not text or not CJK.search(text):
            return
        if any(t in SKIP_TAGS for t, _, _ in self.stack):
            return  # <head>/<title>/<style>/<script> 内文字不进公众号正文
        if self.leaf_depth == 0:
            parent = self.stack[-1][0] if self.stack else "(root)"
            snippet = text[:24] + ("…" if len(text) > 24 else "")
            self.unwrapped.append((snippet, parent))
        if self.code_depth == 0 and (HALF_PUNCT.search(text)
                                     or ASCII_QUOTE.search(text)):
            snippet = text[:24] + ("…" if len(text) > 24 else "")
            self.half_punct.append(snippet)


def validate(html, name="<input>"):
    errors, warnings = [], []

    for rx, level, msg in FORBIDDEN + OVERFLOW:
        hits = len(rx.findall(html))
        if hits:
            (errors if level == "ERROR" else warnings).append(
                f"{msg}（命中 {hits} 处）")

    # 文字颜色（硬规则 21）：只允许纯黑 #000000 与深底反白 #FFFFFF
    bad_colors = find_bad_text_colors(html)
    if bad_colors:
        sample = "、".join(
            f"{val}×{n}" for val, n, _ in sorted(bad_colors, key=lambda x: -x[1])[:8])
        errors.append(
            "文字颜色必须纯黑 #000000（深底反白 #FFFFFF），禁用灰色 / 主题色文字"
            f"（命中 {sum(n for _, n, _ in bad_colors)} 处）：{sample}")

    # 字体版权与白名单
    commercial, unknown, _ = find_fonts(html)
    if commercial:
        errors.append("出现商用/非白名单字库字体：" + "、".join(sorted(set(commercial))[:8])
                      + "（只用系统字体与思源/Noto 开源字体，禁止 @font-face）")
    if unknown:
        warnings.append("出现白名单外的字体名：" + "、".join(sorted(set(unknown))[:8])
                        + "（确认是系统字体，否则改为系统/思源字体栈）")

    # 图片规格（格式 / 内嵌体积 / 占位符 / max-width）
    img_warns, _ = find_image_issues(html)
    warnings.extend(img_warns)

    # 表格缺 table-layout:fixed 的兜底检查
    if re.search(r"<table\b", html, re.I) and not re.search(
            r"table-layout\s*:\s*fixed", html, re.I):
        warnings.append("表格缺少 table-layout:fixed，长内容可能撑破列宽")

    checker = LeafChecker()
    try:
        checker.feed(html)
    except Exception as e:  # 容错：解析失败不致命，只提示
        warnings.append(f"HTML 解析中断: {e}")

    has_cjk = bool(CJK.search(html))
    if has_cjk and checker.span_leaf_count == 0:
        errors.append("全文没有任何 <span leaf=\"\"> 包裹——"
                      "粘贴到公众号后样式会大面积丢失")
    elif checker.unwrapped:
        sample = "；".join(f"「{s}」(在 <{p}> 内)"
                           for s, p in checker.unwrapped[:5])
        warnings.append(
            f"{len(checker.unwrapped)} 处中文文本未被 <span leaf> 包裹，"
            f"样式可能丢失。例：{sample}")

    if checker.half_punct:
        sample = "；".join(f"「{s}」" for s in checker.half_punct[:5])
        warnings.append(
            f"{len(checker.half_punct)} 处正文疑似半角标点/英文引号，应改中文全角"
            f"（代码块内不计）。例：{sample}")

    return errors, warnings, checker.span_leaf_count


def main():
    ap = argparse.ArgumentParser(description="公众号 HTML 合规校验 + 排版体检")
    ap.add_argument("file", nargs="?", help="HTML 文件路径")
    ap.add_argument("--stdin", action="store_true", help="从标准输入读取")
    ap.add_argument("--json", action="store_true", help="输出结构化 JSON（含诊断指标）")
    args = ap.parse_args()

    if args.stdin or not args.file:
        html = sys.stdin.read()
        name = "<stdin>"
    else:
        try:
            with open(args.file, encoding="utf-8", errors="replace") as f:
                html = f.read()
        except OSError as e:
            print(f"✗ 读取失败: {e}", file=sys.stderr)
            sys.exit(2)
        name = args.file

    errors, warnings, leaf_n = validate(html, name)
    metrics = analyze(html)
    diag = diagnose(metrics)
    status = "BLOCK" if errors else ("CHECK" if warnings else "PASS")

    if args.json:
        print(json.dumps({
            "file": name,
            "status": status,
            "errors": errors,
            "warnings": warnings,
            "span_leaf": leaf_n,
            "metrics": metrics,
            "diagnostics": [{"level": lv, "message": msg} for lv, msg in diag],
        }, ensure_ascii=False, indent=2))
        sys.exit(1 if errors else 0)

    print(f"📋 公众号 HTML 合规校验: {name}")
    print(f"   状态: {status} · span leaf 包裹: {leaf_n} 处")
    if errors:
        print(f"\n❌ ERROR ×{len(errors)}（必须修复，否则粘贴后失效）:")
        for e in errors:
            print(f"   • {e}")
    if warnings:
        print(f"\n⚠️  WARNING ×{len(warnings)}（建议检查）:")
        for w in warnings:
            print(f"   • {w}")

    print("\n📊 排版体检")
    print(f"   字数约 {metrics['chars']} 字 · 预计阅读 {metrics['reading_minutes']} 分钟")
    if metrics["paragraphs"]:
        print(f"   段落 {metrics['paragraphs']} 个（均 {metrics['paragraph_avg_chars']} 字 / "
              f"最长 {metrics['paragraph_max_chars']} 字；>95 字 {metrics['paragraphs_over_95']} 段）")
    print(f"   表格 {metrics['tables']} 个 · 图片 {metrics['images']} 张 · 结构断点 {metrics['visual_breaks']} 个"
          + (f"（约每 {metrics['chars_per_break']} 字 1 个）" if metrics["chars_per_break"] else ""))
    if metrics["font_sizes"]:
        print(f"   字号种类: {', '.join(metrics['font_sizes'])} px · box-shadow {metrics['box_shadows']} 处")
    if diag:
        print("   体检提示:")
        for lv, msg in diag:
            print(f"   {'⚠️ ' if lv == 'WARN' else 'ℹ️ '} {msg}")
    if status == "BLOCK":
        print("\n❌ 结论: BLOCK —— 修完 ERROR 后重跑")
    elif status == "CHECK":
        print("\n⚠️  结论: CHECK —— 无致命问题，warning 请逐条确认/修复到 0 再交付")
    else:
        print("\n✅ 结论: PASS —— 完全合规，可直接粘贴到公众号编辑器")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
