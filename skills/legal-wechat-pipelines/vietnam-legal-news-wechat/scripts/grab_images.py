#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抓取原文页面中的正文图片并下载到本地。

用法一（给页面地址，自动解析图片）:
    python grab_images.py --url "https://..." --out "./images"

用法二（已从浏览器/别处拿到图片地址，直接喂）:
    python grab_images.py --urls "https://a.jpg,https://b.jpg" --out "./images"

用法三（页面已存成本地 HTML）:
    python grab_images.py --html-file page.html --out "./images"

说明:
    - 处理 src / data-src / data-original / data-lazy-src（公众号常见懒加载）
    - 过滤图标、头像、二维码、占位图
    - 微信 artikel 直连会返回「环境异常」验证页，脚本会明确报出
    - 输出 manifest.json：原始 URL / 本地文件 / 字节数
"""
import argparse
import hashlib
import html as htmllib
import json
import os
import re
import sys
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/122.0 Safari/537.36")

SKIP_NAME = ("logo", "icon", "avatar", "qrcode", "qr_", "arrow", "btn",
             "button", "emoji", "sprite", "loading", "placeholder", "blank",
             "spacer", "pixel", "1x1", "share", "follow", "advert", "banner")

SKIP_EXT = (".svg", ".ico")


def fetch_page(url, timeout=45, limit=3 * 1024 * 1024):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", UA)
    req.add_header("Accept-Language", "zh-CN,zh;q=0.9,en;q=0.8,vi;q=0.7")
    req.add_header("Accept", "text/html,application/xhtml+xml")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(limit)
        ctype = r.headers.get("Content-Type", "") or ""
        charset = "utf-8"
        m = re.search(r"charset=([\w-]+)", ctype)
        if m:
            charset = m.group(1)
        text = raw.decode(charset, "ignore")
        if "环境异常" in text or "secitptpage/verify" in text:
            raise RuntimeError("WECHAT_VERIFY: 微信返回环境验证页，直连抓不到正文图片。"
                               "请改用浏览器打开后取图片地址，或用 --urls 手动传入。")
        return text


def resolve(base, u):
    u = htmllib.unescape(u).strip()
    if not u or u.startswith("data:"):
        return None
    if u.startswith("//"):
        u = "https:" + u
    return urllib.parse.urljoin(base, u)


CONTAINER_PATTERNS = [
    r"<article\b[^>]*>(.*?)</article>",
    r"<div[^>]+class=\"[^\"]*(?:entry-content|post-content|article-body|article__body|detail-content|content-detail|main-content|article-content)[^\"]*\"[^>]*>(.*?)</div>\s*(?:</div>|<footer|<aside)",
    r"<div[^>]+id=\"(?:article|content|main|post)[^\"]*\"[^>]*>(.*?)</div>",
]


def slice_main(html):
    """尽量只保留正文区域，避免抓到导航、推荐位、侧栏图。"""
    best = ""
    for pat in CONTAINER_PATTERNS:
        for m in re.finditer(pat, html, flags=re.I | re.S):
            seg = m.group(1)
            if len(seg) > len(best):
                best = seg
    return best if len(best) > 800 else html


def find_img_urls(html, base):
    urls = []
    for tag in re.findall(r"<img\b[^>]*>", html, flags=re.I):
        cand = None
        for attr in ("data-src", "data-original", "data-lazy-src", "src"):
            m = re.search(attr + r"\s*=\s*[\"']([^\"']+)[\"']", tag, flags=re.I)
            if m:
                cand = m.group(1)
                break
        if cand:
            full = resolve(base, cand)
            if full:
                urls.append(full)
    seen, out = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def should_skip(url):
    low = url.lower()
    path = urllib.parse.urlparse(low).path
    if any(path.endswith(e) for e in SKIP_EXT):
        return True
    if "wx_fmt=gif" in low or "wx_fmt=svg" in low:
        return True
    name = path.rsplit("/", 1)[-1]
    if any(k in name for k in SKIP_NAME):
        return True
    return False


def ext_of(url, ctype):
    path = urllib.parse.urlparse(url).path
    _, e = os.path.splitext(path)
    if e and 1 < len(e) <= 6:
        return e.lower()
    if "png" in ctype:
        return ".png"
    if "webp" in ctype:
        return ".webp"
    if "gif" in ctype:
        return ".gif"
    return ".jpg"


def download(url, outdir, idx, referer):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", UA)
    req.add_header("Referer", referer or url)
    with urllib.request.urlopen(req, timeout=35) as r:
        data = r.read(6 * 1024 * 1024)
        ctype = r.headers.get("Content-Type", "") or ""
    if len(data) < 6000:
        return None
    ext = ext_of(url, ctype)
    name = "img_%02d%s" % (idx, ext)
    path = os.path.join(outdir, name)
    with open(path, "wb") as f:
        f.write(data)
    return {"file": name, "path": os.path.abspath(path), "url": url,
            "bytes": len(data), "sha1": hashlib.sha1(data).hexdigest()[:12]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=None)
    ap.add_argument("--urls", default=None)
    ap.add_argument("--html-file", default=None)
    ap.add_argument("--out", default="./images")
    ap.add_argument("--max", type=int, default=15)
    ap.add_argument("--referer", default=None)
    ap.add_argument("--all", action="store_true", help="不限定正文区域，抓整页图片")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    base = args.url or ""
    urls = []

    try:
        if args.urls:
            raw = [x.strip() for x in args.urls.split(",") if x.strip()]
            urls = [resolve(base, u) for u in raw]
            urls = [u for u in urls if u]
        elif args.html_file:
            with open(args.html_file, "r", encoding="utf-8", errors="ignore") as f:
                urls = find_img_urls(f.read(), base)
        elif args.url:
            html = fetch_page(args.url)
            region = html if args.all else slice_main(html)
            urls = find_img_urls(region, args.url)
            if not urls:
                urls = find_img_urls(html, args.url)
        else:
            print(json.dumps({"ok": False, "error": "需要 --url / --urls / --html-file 之一"},
                             ensure_ascii=False))
            return 1
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False, indent=2))
        return 1

    urls = [u for u in urls if not should_skip(u)][: args.max]
    if not urls:
        print(json.dumps({"ok": False, "error": "未解析到可用图片",
                          "hint": "改用浏览器打开原文取图片地址，或 --urls 传入"},
                         ensure_ascii=False, indent=2))
        return 1

    manifest, idx = [], 0
    for u in urls:
        try:
            item = download(u, args.out, idx + 1, args.referer)
            if item:
                idx += 1
                item["index"] = idx
                manifest.append(item)
        except Exception as e:
            manifest.append({"index": idx + 1, "url": u, "error": str(e)})

    with open(os.path.join(args.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"source": args.url or args.html_file, "count": idx,
                   "images": manifest}, f, ensure_ascii=False, indent=2)

    print(json.dumps({"ok": idx > 0, "downloaded": idx,
                      "out": os.path.abspath(args.out),
                      "files": [m["file"] for m in manifest if "file" in m]},
                     ensure_ascii=False, indent=2))
    return 0 if idx else 1


if __name__ == "__main__":
    sys.exit(main())
