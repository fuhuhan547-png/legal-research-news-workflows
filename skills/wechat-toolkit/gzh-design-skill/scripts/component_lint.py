#!/usr/bin/env python3
"""组件库源头检查器 —— 可验证循环的第一道关。

扫描 references/ 下所有组件库 .md 里的 ```html 代码块，检测会导致
排版问题的反模式（含硬规则 20/21：固定 max-width、margin:0 auto、非纯黑/纯白的文字颜色）。
只看真实组件 HTML，不被说明文字干扰（grep 做不到）。

与 validate_gzh_html.py 配合构成闭环：
  改组件库 → component_lint.py 扫源头 → 生成产物 → validate_gzh_html.py 扫产物 → 修 → 重复

用法：
    component_lint.py [skill-dir]   # 默认当前目录
退出码：1 = 有 ERROR，0 = 通过。
"""

import glob
import os
import re
import sys

CJK = re.compile(r"[一-鿿㐀-䶿]")

# (正则, 级别, 说明) —— 在每个 ```html 组件块内检查
CHECKS = [
    (re.compile(r"white-space\s*:\s*pre", re.I), "ERROR",
     "用了 white-space:pre —— 会把 HTML 源码缩进/换行渲染成大左缩进+空行；"
     "代码块改成每行一个 <p style=\"margin:0\">，缩进用全角空格"),
    (re.compile(r"</?div[\s>]", re.I), "ERROR", "出现 <div>，应用 <section>"),
    (re.compile(r"\sclass\s*=", re.I), "ERROR", "出现 class 属性（会被公众号剥离）"),
    (re.compile(r"\sid\s*=", re.I), "ERROR", "出现 id 属性"),
    (re.compile(r"<style[\s>]", re.I), "ERROR", "出现 <style> 标签"),
    (re.compile(r"position\s*:\s*(fixed|absolute|sticky)", re.I), "ERROR",
     "position fixed/absolute/sticky 不被支持"),
    (re.compile(r"display\s*:\s*grid", re.I), "ERROR", "display:grid 不被支持"),
    (re.compile(r"var\s*\(\s*--", re.I), "ERROR", "用了 CSS 变量 var(--x)"),
    (re.compile(r"@(media|keyframes|import)", re.I), "ERROR", "@media/@keyframes/@import 不被支持"),
    (re.compile(r"display\s*:\s*(inline-)?flex", re.I), "WARN",
     "display:flex 在公众号易失效（编号错位/掉行/两列溢出）；"
     "生成时按 SKILL.md 第 20 条改 table/inline-block，建议组件库源头同步"),
    (re.compile(r"(?<![\w-])(?:row-|column-)?gap\s*:", re.I), "WARN",
     "gap 不被公众号支持，改用 margin"),
    (re.compile(r"text-align\s*:\s*justify", re.I), "WARN",
     "justify 在窄屏会拉大字距、行末溢出，改 text-align:left"),
    (re.compile(r"max-width\s*:\s*\d+px", re.I), "ERROR",
     "容器固定 max-width 会导致不同屏幕宽度不一致，改 width:100%;max-width:100%"),
    (re.compile(r"margin\s*:\s*0\s+auto", re.I), "ERROR",
     "margin:0 auto 在公众号居中不稳定，宽度改 width:100% 自适应"),
    (re.compile(r"calc\s*\(|\d+(?:\.\d+)?v(w|h)\b|transform\s*:", re.I), "WARN",
     "calc()/vw/vh/transform 不被支持，生成时须改写"),
]

# 四周虚线框：border: ... dashed（不含方向，如 border-left dashed 不算）
FOURSIDE_DASHED = re.compile(r"border\s*:\s*[^;{}]*dashed", re.I)
CENTERED = re.compile(r"text-align\s*:\s*center", re.I)

# 文字颜色（硬规则 21）：组件库里只允许纯黑 #000000 或深底反白 #FFFFFF
COLOR_DECL = re.compile(r"(?<![-\w])color\s*:\s*([^;\"'}>]+)", re.I)
HEX_COLOR = re.compile(r"^#([0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$")
RGB_COLOR = re.compile(r"^rgba?\(\s*([^)]+)\)$")
GRAY_NAMES = {
    "gray", "grey", "silver", "darkgray", "darkgrey", "lightgray", "lightgrey",
    "dimgray", "dimgrey", "gainsboro", "whitesmoke", "slategray", "slategrey",
    "lightslategray", "lightslategrey", "darkslategray", "darkslategrey",
}


def classify_text_color(raw):
    """返回 black / white / other（other = 灰字、主题色、半透明文字等）。"""
    v = re.sub(r"\s*!important\s*$", "", raw.strip().lower())
    if v in ("#000", "#000000", "black", "inherit", "currentcolor"):
        return "black"
    if v in ("#fff", "#ffffff", "white"):
        return "white"
    if v in GRAY_NAMES:
        return "other"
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
            return "other"
        if r == g == b:
            return "black" if r == 0 else ("white" if r == 255 else "other")
        return "other"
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
                return "other"
            if max(vals[:3]) - min(vals[:3]) < 1:
                if vals[0] <= 0:
                    return "black"
                if vals[0] >= 255:
                    return "white"
            return "other"
    return "other"


def bad_text_colors(html):
    """返回组件块内非纯黑/纯白的文字 color 值计数 {原始值: 次数}。"""
    out = {}
    for m in COLOR_DECL.finditer(html):
        raw = m.group(1).strip()
        if classify_text_color(raw) != "other":
            continue
        key = re.sub(r"\s+", " ", raw)
        out[key] = out.get(key, 0) + 1
    return out


def lint_file(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    name = os.path.basename(path).replace("公众号排版组件库 —— ", "").replace(".md", "")
    found = []  # (level, msg)
    seen = set()

    def add(level, msg):
        if msg not in seen:
            seen.add(msg)
            found.append((level, msg))

    for m in re.finditer(r"```html\s*\n(.*?)```", text, re.S):
        html = m.group(1)
        for rx, level, msg in CHECKS:
            if rx.search(html):
                add(level, msg)
        for val, n in bad_text_colors(html).items():
            add("ERROR", f"非纯黑/纯白的文字颜色 {val}（×{n}）："
                         "浅底改 #000000、深底反白改 #FFFFFF，颜色只能用于底色/边框/装饰")
        # 四周虚线框：正文强调勿用；居中块视为"占位/素材"组件，豁免
        if FOURSIDE_DASHED.search(html) and not CENTERED.search(html):
            add("WARN", "四周虚线框 border:…dashed（正文强调请用左竖条；"
                        "仅居中的素材占位块可用 dashed）")
    return name, found


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    refs = sorted(glob.glob(os.path.join(root, "references", "*.md")))
    if not refs:
        print(f"未找到 {root}/references/*.md")
        sys.exit(1)

    total_err = total_warn = clean = 0
    print(f"📐 组件库源头检查：{len(refs)} 个库\n")
    for path in refs:
        name, found = lint_file(path)
        if not found:
            clean += 1
            continue
        errs = [m for lv, m in found if lv == "ERROR"]
        warns = [m for lv, m in found if lv == "WARN"]
        total_err += len(errs)
        total_warn += len(warns)
        print(f"── {name} ──")
        for m in errs:
            print(f"   ❌ {m}")
        for m in warns:
            print(f"   ⚠️  {m}")

    print(f"\n汇总：{clean}/{len(refs)} 个库干净，ERROR×{total_err}，WARN×{total_warn}")
    if total_err == 0 and total_warn == 0:
        print("✅ 全部组件库源头无反模式")
    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
