#!/usr/bin/env python3
"""原文 ↔ 排版产物 内容完整性校验（防止漏段、漏句、擅自增写）。

硬规则第 1 条「尊重原文、不删改」从口头声明变成确定性检查：
  1. 正向：把原文（Markdown / 纯文本）拆成子句，逐条在产物可见文本里找；
     找不到 = 漏排（ERROR，退出码 1）。
  2. 反向：把产物可见文本与原文做 4 字滑窗比对，找出原文里没有的连续中文
     （排除版式自动生成的字数/阅读时长等模板词）= 疑似新增（WARN）。
  3. 辅助：图片数、表格数是否少于原文（少了提示核对，可能是改成了卡片）。

用法:
    verify_completeness.py <原文.md> <产物.html> [--json] [--strict-extra]
        [--min-clause 4] [--max-extra-ratio 0.03]

退出码: 0 通过 / 1 有缺失（或 strict 模式下新增超阈值） / 2 参数或读文件错误。
"""

import argparse
import html as html_lib
import json
import os
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
# 归一化时忽略的字符：空白与各类中英文标点 / Markdown 装饰符
IGNORED = re.compile(
    r"[\s\u3000，。、；：！？\u201c\u201d\u2018\u2019（）()《》〈〉【】\[\]{}…—\-–·~`!?,.:;\"'<>|/\\_*=+#@$%^&]")
# 版式自动生成、允许出现的模板词（检测「新增文本」时剔除）
ALLOWED_ADDED = re.compile(
    r"全文字数|预计阅读|阅读时长|阅读时间|全文|字数|阅读|分钟|约|字|本期|共|"
    r"本文|导语|引言|如下|略|完|END")
TAG_STRIP = re.compile(r"(?s)<[^>]+>")
FENCE = re.compile(r"(?m)^\s*(```|~~~)")


def norm(s):
    return IGNORED.sub("", s.lower())


def norm_with_map(s):
    chars, idx = [], []
    for i, ch in enumerate(s):
        low = ch.lower()
        if not IGNORED.match(ch):
            chars.append(low)
            idx.append(i)
    return "".join(chars), idx


# ---------------- 原文处理 ----------------

def strip_markdown(md):
    """Markdown → 近似纯文本（只去标记，不改文字内容）。"""
    md = md.replace("\r\n", "\n").replace("\r", "\n")
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            md = md[end + 5:]
    md = re.sub(r"(?s)<!--.*?-->", "", md)
    md = re.sub(r"\{\{[^{}]*\}\}", "", md)  # 模板占位符不算正文

    lines, in_code = [], False
    for line in md.split("\n"):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            lines.append(line)
            continue
        if not line.strip():
            lines.append("")
            continue
        if re.match(r"^\s*([-*_])\s*(?:\1\s*){2,}$", line):
            lines.append("")  # 分割线
            continue
        if re.match(r"^\s*\[\d+\]:\s*\S+", line):
            lines.append("")  # 链接定义行
            continue
        if re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", line):
            lines.append("")  # 表格分隔行
            continue
        if "|" in line and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            lines.append("\n".join(c for c in cells if c))
            continue
        # 原稿自报的字数/阅读时长行：排版时会按实际统计重写，不参与子句核对
        if re.search(r"(?:约|共|全文)?\s*\d+\s*字", line) and re.search(r"阅读|分钟", line):
            lines.append("")
            continue
        m_head = re.match(r"^\s{0,3}#{1,6}\s+(.*)$", line)
        if m_head:
            body = m_head.group(1)
            # 去掉标题开头的章节序号（01　/ 1. / 一、）：排版会把它做成编号徽标，
            # 序号本身不进正文文字，留在原文里会让核对误报「漏排 01 四个词」
            body = re.sub(r"^(?:\d{1,2}|[一二三四五六七八九十]{1,3})[、.．:：]?[\s\u3000]+", "", body)
            lines.append(body)
            continue
        line = re.sub(r"^\s{0,3}#{1,6}\s+", "", line)
        line = re.sub(r"^\s*>\s?", "", line)
        line = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", line)
        line = re.sub(r"^\s*\[[ xX]\]\s+", "", line)
        lines.append(line)
    text = "\n".join(lines)

    # 行内标记
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)   # 图片保留 alt
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)    # 链接保留文字
    text = re.sub(r"<(br|BR)\s*/?>", "\n", text)
    text = TAG_STRIP.sub("", text)
    for mark in ("**", "__", "==", "~~", "++"):
        text = text.replace(mark, "")
    text = text.replace("`", "")
    return html_lib.unescape(text)


def split_clauses(text, min_len):
    parts = re.split(r"[。！？；：\n，、]", text)
    out = []
    for p in parts:
        n = norm(p)
        if len(n) < min_len:
            continue
        out.append((p.strip(), n))
    return out


# ---------------- 产物处理 ----------------

def html_visible_text(doc):
    doc = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", doc)
    doc = re.sub(r"(?s)<!--.*?-->", " ", doc)
    doc = re.sub(r"(?i)<br\s*/?>", "\n", doc)
    doc = re.sub(r"(?i)</(p|section|h[1-6]|li|tr|table|td|th|figure|figcaption|blockquote)>", "\n", doc)
    text = TAG_STRIP.sub("", doc)
    return html_lib.unescape(text)


def find_extras(src_norm, out_text):
    """在产物可见文本里找原文没有的连续中文片段。"""
    if not out_text.strip():
        return [], 0, 0
    out_norm, idx = norm_with_map(out_text)
    grams = {src_norm[i:i + 4] for i in range(len(src_norm) - 3)}
    covered = [False] * len(out_norm)
    for i in range(len(out_norm) - 3):
        if out_norm[i:i + 4] in grams:
            for k in range(i, i + 4):
                covered[k] = True
    runs, start = [], None
    for i, c in enumerate(covered + [True]):
        if i < len(covered) and not c and start is None:
            start = i
        elif (i == len(covered) or c) and start is not None:
            rs, re_ = idx[start], idx[i - 1] + 1
            runs.append(out_text[rs:re_])
            start = None
    samples, extra_chars = [], 0
    for run in runs:
        cleaned = ALLOWED_ADDED.sub("", run)
        cjk = "".join(CJK.findall(cleaned))
        if len(cjk) >= 3:
            extra_chars += len(cjk)
            if len(samples) < 12:
                samples.append(ALLOWED_ADDED.sub("", run).strip(" ，。、；：!?\n")[:40])
    out_cjk = len(CJK.findall(out_text))
    return samples, extra_chars, out_cjk


def count_md_tables(md):
    return len(re.findall(r"(?m)^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", md))


def main():
    ap = argparse.ArgumentParser(description="原文 ↔ 排版产物内容完整性校验")
    ap.add_argument("source", help="原文 Markdown / 纯文本路径")
    ap.add_argument("html", help="排版产物 HTML 路径")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--strict-extra", action="store_true", help="新增文本比例超阈值也判失败")
    ap.add_argument("--min-clause", type=int, default=4, help="参与核对的最短子句字数（默认 4）")
    ap.add_argument("--max-extra-ratio", type=float, default=0.03, help="允许的新增文本占比（默认 3%%）")
    args = ap.parse_args()

    try:
        md = open(args.source, encoding="utf-8", errors="replace").read()
        doc = open(args.html, encoding="utf-8", errors="replace").read()
    except OSError as e:
        print(f"✗ 读取失败: {e}", file=sys.stderr)
        sys.exit(2)

    plain = strip_markdown(md)
    src_norm = norm(plain)
    clauses = split_clauses(plain, args.min_clause)
    out_text = html_visible_text(doc)
    out_norm = norm(out_text)

    missing = []
    for raw, n in clauses:
        if n not in out_norm:
            missing.append(raw[:60])
    samples, extra_chars, out_cjk = find_extras(src_norm, out_text)
    extra_ratio = extra_chars / out_cjk if out_cjk else 0.0

    md_imgs = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", md))
    html_imgs = len(re.findall(r"<img\b", doc, re.I))
    md_tables = count_md_tables(md)
    html_tables = len(re.findall(r"<table\b", doc, re.I))

    status = "PASS"
    if missing:
        status = "BLOCK"
    elif extra_ratio > args.max_extra_ratio or md_imgs > html_imgs or md_tables > html_tables:
        status = "CHECK"
    if args.strict_extra and extra_ratio > args.max_extra_ratio:
        status = "BLOCK"

    result = {
        "source": args.source,
        "html": args.html,
        "status": status,
        "clauses_total": len(clauses),
        "clauses_hit": len(clauses) - len(missing),
        "missing": missing,
        "extra": {
            "chars": extra_chars,
            "ratio": round(extra_ratio, 4),
            "samples": samples,
            "threshold": args.max_extra_ratio,
        },
        "output_cjk_chars": out_cjk,
        "images": {"source": md_imgs, "output": html_imgs},
        "tables": {"source": md_tables, "output": html_tables},
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"📄 内容完整性校验: {os.path.basename(args.source)} ↔ {os.path.basename(args.html)}")
        print(f"   原文子句 {len(clauses)} 条：命中 {len(clauses) - len(missing)}，缺失 {len(missing)}")
        print(f"   产物可见文本 {out_cjk} 字：疑似新增 {extra_chars} 字（{extra_ratio * 100:.2f}%）")
        print(f"   图片 原文 {md_imgs} / 产物 {html_imgs}   表格 原文 {md_tables} / 产物 {html_tables}")
        if missing:
            print(f"\n❌ 漏排/改写 {len(missing)} 处（原文有、产物找不到）：")
            for m in missing[:20]:
                print(f"   • 「{m}」")
            if len(missing) > 20:
                print(f"   … 其余 {len(missing) - 20} 处见 --json")
        if samples:
            print(f"\n⚠️  疑似新增文本（原文没有的连续中文，{extra_chars} 字，阈值 {args.max_extra_ratio * 100:.1f}%）：")
            for s in samples:
                print(f"   • 「{s}」")
        elif not missing:
            print("\n✅ 内容完整：未发现漏排，也未发现擅自增写")
        if md_imgs > html_imgs:
            print(f"\n⚠️  图片少了 {md_imgs - html_imgs} 张：确认是被删还是漏排")
        if md_tables > html_tables:
            print(f"\n⚠️  表格少了 {md_tables - html_tables} 个：若为刻意转卡片可忽略，否则补回")

    sys.exit(1 if status == "BLOCK" else 0)


if __name__ == "__main__":
    main()
