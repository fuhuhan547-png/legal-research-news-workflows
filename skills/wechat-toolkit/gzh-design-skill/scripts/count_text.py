#!/usr/bin/env python3
"""排版前统计原文：全文字数 / 预计阅读时长 / 需预拆的超长段落。

目的：生成 HTML **之前** 就把阅读信息框要填的数字、以及哪些源段落要拆
（硬规则 7：单段 ≤95 字）一次算清，避免写完 HTML 再跑校验、再返工重写。

用法:
    count_text.py <原文.md | 原文.txt> [--limit 95] [--json]

说明:
  · 输入是 Markdown / 纯文本（docx 先用 extract_docx.py 转出 md，不要回头再解析 docx）；
  · 字数按「去掉 Markdown 标记后的汉字数」估算，最终交付字数以
    validate_gzh_html.py 的 metrics.chars 为准（两者通常只差信息框里的十来个字）；
  · 预计阅读时长与 validate 同口径：汉字数 / 450，四舍五入取整、最少 1 分钟。
"""

import argparse
import json
import os
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")


def strip_md_markup(text):
    """去掉 Markdown 结构标记，保留正文文字（代码块内容保留）。"""
    out_lines = []
    in_code = False
    for line in text.splitlines():
        s = line.rstrip()
        if s.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            out_lines.append(s)
            continue
        if not s.strip():
            out_lines.append("")
            continue
        if re.match(r"^\s*\|?[\s:\-|]+\|?\s*$", s):  # 表格分隔行
            continue
        if s.lstrip().startswith("|"):  # 表格行：保留单元格文字
            s = re.sub(r"^\s*\|", "", s)
            s = re.sub(r"\|\s*$", "", s)
            s = s.replace("|", " ")
        s = re.sub(r"^\s{0,3}#{1,6}\s*", "", s)          # 标题
        s = re.sub(r"^\s{0,3}>\s?", "", s)               # 引用
        s = re.sub(r"^\s*[-*+]\s+", "", s)               # 无序列表
        s = re.sub(r"^\s*\d+[.)]\s+", "", s)             # 有序列表
        s = re.sub(r"^\s*(---|\*\*\*|___)\s*$", "", s)   # 分隔线
        s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)  # 图片 → alt
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)   # 链接 → 文字
        s = re.sub(r"(\*\*|__|==|~~|`)", "", s)          # 行内强调/代码
        out_lines.append(s)
    return "\n".join(out_lines)


def analyze(text, limit=95):
    clean = strip_md_markup(text)
    cjk = len(CJK.findall(clean))
    nonspace = len(re.sub(r"\s+", "", clean))
    minutes = max(1, round(cjk / 450)) if cjk else 0

    # 参与拆段检查的正文块：过滤标题行、引用行、纯英文标签行，按空行分块
    blocks = []
    for raw in text.splitlines():
        raw = raw.rstrip()
        if not raw.strip():
            blocks.append("")
            continue
        stripped = raw.strip()
        if re.match(r"^#{1,6}\s", stripped):      # 标题不进 <p>
            blocks.append("")
            continue
        if stripped.startswith("|"):              # 表格不走段落规则
            blocks.append("")
            continue
        blocks.append(raw)

    paras = []
    for chunk in "\n".join(blocks).split("\n\n"):
        p = strip_md_markup(chunk).strip()
        p = re.sub(r"\s+", "", p)
        if not p:
            continue
        paras.append(p)

    lens = [len(p) for p in paras]
    over = [(i + 1, len(p), p[:36]) for i, p in enumerate(paras) if len(p) > limit]
    return {
        "cjk": cjk,
        "nonspace": nonspace,
        "reading_minutes": minutes,
        "body_paragraphs": len(paras),
        "para_avg": round(sum(lens) / len(lens), 1) if lens else 0,
        "para_max": max(lens) if lens else 0,
        "limit": limit,
        "over_limit": [
            {"paragraph": i, "chars": n, "preview": prev} for i, n, prev in over
        ],
    }


def main():
    ap = argparse.ArgumentParser(description="排版前统计原文：字数 / 阅读时长 / 超长段落")
    ap.add_argument("source", help="原文 Markdown 或纯文本路径")
    ap.add_argument("--limit", type=int, default=95, help="单段字数上限（默认 95）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    if not os.path.isfile(args.source):
        print(f"✗ 找不到文件: {args.source}", file=sys.stderr)
        sys.exit(2)
    text = open(args.source, encoding="utf-8", errors="replace").read()
    r = analyze(text, args.limit)

    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print(f"原文: {args.source}")
    print(f"  估算汉字 {r['cjk']} 字（非空白 {r['nonspace']} 字符）· 预计阅读 {r['reading_minutes']} 分钟"
          f"（{r['cjk']} / 450，最终字数以 validate 的 chars 为准）")
    print(f"  正文段落 {r['body_paragraphs']} 个（均 {r['para_avg']} 字 / 最长 {r['para_max']} 字）"
          f"，超过 {r['limit']} 字需预拆 {len(r['over_limit'])} 段")
    for o in r["over_limit"]:
        print(f"    · 源第 {o['paragraph']} 段 {o['chars']} 字：{o['preview']}…")
    if r["over_limit"]:
        print("  → 写 HTML 前先按语义拆成多个 <p>，别等校验报 >95 字再返工。")


if __name__ == "__main__":
    main()
