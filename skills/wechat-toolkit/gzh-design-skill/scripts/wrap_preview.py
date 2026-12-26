#!/usr/bin/env python3
"""把已校验的公众号正文片段（纯 <section>）包成带「复制」按钮的浏览器预览页。

单篇模式：
    wrap_preview.py <section.html> [out.html] [--width 345|390|677] [--title 标题]
    默认输出 <section去扩展名>_预览.html

主题对比（画廊）模式：
    wrap_preview.py --gallery [标签::]a.html [标签::]b.html [...] [-o out.html] [--width ...]
    同一篇文章的 2–4 套候选主题排进一个页面，顶部标签切换、可选宽度、复制当前主题。
    标签省略时取文件名括号里的主题名（如 `文章_排版_律政深蓝(legal-navy).html` → 律政深蓝）。
    默认输出 <第一个文件去扩展名>_主题对比预览.html

预览外壳的按钮、标签、宽度切换与 JS 只存在于预览页里，**不在被复制的 section 内**，
所以粘进公众号的仍是干净合规的正文。校验请对原始 section 文件跑 validate_gzh_html.py。
"""

import argparse
import html
import os
import re
import sys


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def guess_label(path):
    stem = os.path.splitext(os.path.basename(path))[0]
    # 产物命名规范：{原文件名}_排版_{主题中文名}({英文标识}).html
    m = re.search(r"_排版_([^_()]+)\([^()]*\)$", stem)
    if m:
        return m.group(1).strip()
    m = re.search(r"[（(]([^（）()]+)[）)]\s*$", stem)
    if m and not re.fullmatch(r"[a-z0-9\-]+", m.group(1).strip()):
        return m.group(1).strip()
    return stem


def template_path(name):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", name)


def build_single(src, out, width, title):
    content = read(src)
    tpl = read(template_path("preview-template.html"))
    if "<!--GZH_CONTENT-->" not in tpl:
        raise RuntimeError("preview-template.html 缺少 <!--GZH_CONTENT--> 占位")
    page = (tpl.replace("{{TITLE}}", html.escape(title))
               .replace("{{WIDTH}}", str(width))
               .replace("<!--GZH_CONTENT-->", content))
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"✓ 已生成带「复制」按钮的预览页: {out}")
    print(f"  宽度 {width}px，工具栏可切 345 / 390 / 677；点「复制到公众号」后到编辑器 Ctrl/⌘+V 粘贴。")


def split_label(entry):
    if "::" in entry:
        label, path = entry.split("::", 1)
        return label.strip() or guess_label(path), path
    return guess_label(entry), entry


def build_gallery(entries, out, width, title):
    tpl = read(template_path("preview-gallery-template.html"))
    tabs, panes = [], []
    for i, entry in enumerate(entries):
        label, path = split_label(entry)
        if not os.path.isfile(path):
            print(f"✗ 找不到文件: {path}")
            sys.exit(1)
        content = read(path)
        pid = f"pane-{i}"
        active_tab = " active" if i == 0 else ""
        active_pane = " active" if i == 0 else ""
        tabs.append(
            f'<button class="gzh-tab{active_tab}" data-target="{pid}" '
            f'onclick="gzhSwitch(\'{pid}\')">{html.escape(label)}</button>')
        panes.append(
            f'<div class="gzh-pane{active_pane}" id="{pid}" data-theme="{html.escape(label)}">\n'
            f'{content}\n</div>')
    page = (tpl.replace("{{TITLE}}", html.escape(title))
               .replace("{{WIDTH}}", str(width))
               .replace("{{COUNT}}", str(len(entries)))
               .replace("{{TABS}}", "\n".join(tabs))
               .replace("{{PANES}}", "\n".join(panes)))
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"✓ 已生成主题对比预览页（{len(entries)} 套）: {out}")
    print("  顶部标签切换主题，宽度可切 345 / 390 / 677，选定后点「复制当前主题」。")


def main():
    ap = argparse.ArgumentParser(description="公众号正文预览页 / 主题对比画廊")
    ap.add_argument("src", nargs="?", help="单篇模式：正文 section.html")
    ap.add_argument("out_pos", nargs="?", help="单篇模式：输出路径（可选）")
    ap.add_argument("--gallery", nargs="+", metavar="[标签::]FILE",
                    help="主题对比模式：2–4 套候选主题的 section.html")
    ap.add_argument("-o", "--out", help="输出 HTML 路径")
    ap.add_argument("--width", type=int, default=390, choices=[345, 390, 677],
                    help="预览默认宽度（默认 390，对应手机主档）")
    ap.add_argument("--title", help="预览页标题（默认取文件名）")
    args = ap.parse_args()

    if args.gallery:
        if len(args.gallery) < 2:
            ap.error("--gallery 至少给 2 个主题文件")
        first = split_label(args.gallery[0])[1]
        out = args.out or os.path.splitext(first)[0] + "_主题对比预览.html"
        title = args.title or os.path.splitext(os.path.basename(first))[0]
        build_gallery(args.gallery, out, args.width, title)
        return

    if not args.src:
        ap.error("需要正文 section.html，或用 --gallery 进入主题对比模式")
    if not os.path.isfile(args.src):
        print(f"✗ 找不到文件: {args.src}")
        sys.exit(1)
    out = args.out or args.out_pos or os.path.splitext(args.src)[0] + "_预览.html"
    title = args.title or os.path.splitext(os.path.basename(args.src))[0]
    build_single(args.src, out, args.width, title)


if __name__ == "__main__":
    main()
