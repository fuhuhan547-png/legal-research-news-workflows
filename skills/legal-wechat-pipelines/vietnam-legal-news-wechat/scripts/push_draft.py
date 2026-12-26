#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把排版好的 HTML 推送为微信公众号草稿。

要点:
    - 正文图片必须是 mmbiz.qpic.cn 域名，本脚本会先上传本地图片并替换 src
    - 需要环境变量 WECHAT_APPID / WECHAT_SECRET
    - 扫码登录只对网页后台有效，不能用于接口推送

用法:
    python push_draft.py --html out.html --title "标题" --digest "摘要" \
        --cover cover.jpg --images-dir ./images
    python push_draft.py ... --dry-run   # 只上传图片、打印替换结果，不建草稿
"""
import argparse
import json
import mimetypes
import os
import sys
import urllib.parse
import urllib.request
import uuid

API = "https://api.weixin.qq.com/cgi-bin"


def post_json(url, payload):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json; charset=utf-8")
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def get_json(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def multipart(field, filename, blob, ctype):
    boundary = "----WX" + uuid.uuid4().hex
    body = b""
    body += ("--%s\r\n" % boundary).encode()
    body += ('Content-Disposition: form-data; name="%s"; filename="%s"\r\n'
             % (field, filename)).encode("utf-8")
    body += ("Content-Type: %s\r\n\r\n" % ctype).encode()
    body += blob + b"\r\n"
    body += ("--%s--\r\n" % boundary).encode()
    return body, "multipart/form-data; boundary=%s" % boundary


def upload(url, filepath):
    with open(filepath, "rb") as f:
        blob = f.read()
    if len(blob) > 1024 * 1024:
        raise ValueError("图片超过 1MB 上限: %s" % filepath)
    ctype = mimetypes.guess_type(filepath)[0] or "image/jpeg"
    body, ct = multipart("media", os.path.basename(filepath), blob, ctype)
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", ct)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def get_token(appid, secret):
    q = urllib.parse.urlencode({
        "grant_type": "client_credential", "appid": appid, "secret": secret})
    res = get_json("%s/token?%s" % (API, q))
    if res.get("errcode"):
        raise RuntimeError("取 token 失败: %s" % res)
    return res["access_token"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--digest", required=True)
    ap.add_argument("--cover", default=None)
    ap.add_argument("--images-dir", default="./images")
    ap.add_argument("--author", default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    title_bytes = len(args.title.encode("utf-8"))
    if title_bytes > 64:
        print(json.dumps({"ok": False, "error": "标题超 64 字节（当前 %d），请改短到约 21 个汉字"
                          % title_bytes}, ensure_ascii=False))
        return 1

    appid = os.environ.get("WECHAT_APPID")
    secret = os.environ.get("WECHAT_SECRET")
    if not appid or not secret:
        print(json.dumps({
            "ok": False,
            "error": "未配置 WECHAT_APPID / WECHAT_SECRET",
            "hint": "在公众号后台 设置与开发-基本配置 获取；扫码登录不能用于接口推送。",
            "fallback": "改用预览页一键复制，手动粘贴到公众号编辑器。"
        }, ensure_ascii=False, indent=2))
        return 2

    with open(args.html, "r", encoding="utf-8") as f:
        content = f.read()

    token = get_token(appid, secret)
    replaced, failed_uploads = 0, []

    manifest_path = os.path.join(args.images_dir, "manifest.json")
    if os.path.exists(manifest_path):
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)
        for item in manifest.get("images", []):
            if "file" not in item:
                continue
            path = item.get("path") or os.path.join(args.images_dir, item["file"])
            try:
                res = upload("%s/media/uploadimg?access_token=%s" % (API, token), path)
                if res.get("url"):
                    new_url = res["url"]
                    old = item["url"]
                    for variant in (old, old.replace("&", "&amp;")):
                        if variant in content:
                            content = content.replace(variant, new_url)
                            replaced += 1
                else:
                    failed_uploads.append({"file": item["file"], "resp": res})
            except Exception as e:
                failed_uploads.append({"file": item["file"], "error": str(e)})

    if args.dry_run:
        print(json.dumps({"ok": True, "dry_run": True, "replaced": replaced,
                          "failed": failed_uploads}, ensure_ascii=False, indent=2))
        return 0

    thumb = ""
    if args.cover:
        res = upload("%s/material/add_material?access_token=%s&type=image" % (API, token),
                     args.cover)
        if res.get("media_id"):
            thumb = res["media_id"]
        else:
            failed_uploads.append({"cover": res})

    payload = {"articles": [{
        "title": args.title,
        "author": args.author or "",
        "digest": args.digest,
        "content": content,
        "thumb_media_id": thumb,
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
    }]}
    res = post_json("%s/draft/add?access_token=%s" % (API, token), payload)
    if res.get("errcode"):
        print(json.dumps({"ok": False, "error": res}, ensure_ascii=False, indent=2))
        return 1

    print(json.dumps({
        "ok": True,
        "draft_media_id": res.get("media_id"),
        "images_replaced": replaced,
        "image_issues": failed_uploads,
        "next": "前往 https://mp.weixin.qq.com 「内容管理-草稿箱」检查图片与排版后再发布"
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
