#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ima 知识库公众号卡片解析器（零依赖，仅用 Python 标准库）。

背景：搜狗微信引擎、search_wechat.py、Bing site: 兜底在当前环境均失效
（验证码/结构变化/0 命中），公众号检索实际只能靠内置 WebSearch 的
site:mp.weixin.qq.com 召回。内置的 WebSearch 有时会命中腾讯 ima 的
wechatarticle 分享卡片（URL 形如 https://ima.qq.com/wiki/?shareId=...&mediaId=wechatarticle_...），
这类卡片页面是 SPA、HTML 里没有正文，但其后端有公开 JSON 接口：

    POST https://ima.qq.com/cgi-bin/knowledge_share_get/get_share_info
    body: {"shareId": "<32位shareId>", "cursor": "", "limit": 20, "folderId": ""}

接口返回码 code=0 时，knowledge_list 每项含：
    - title          文章标题
    - media_type_info.name  媒体类型（"公众号"）
    - introduction   正文开头（通常含"作者: XXX 发布时间: YYYY年M月D日"）
    - abstract       AI 摘要（可作概述）
    - raw_file_url   mp.weixin.qq.com 公众号原文链接
    - create_time    创建时间戳（毫秒）

本脚本把 "ima 卡片 URL / shareId" 解析成结构化的公众号文章清单，
供技能在轨道一命中卡片后，还原出 mp.weixin.qq.com 原文链接与文章概述。

用法:
    python ima_wechat.py "<ima卡片URL 或 shareId>"
    python ima_wechat.py "<URL>" -n 20
    python ima_wechat.py "<URL>" --only-wechat -o wechat_from_ima.json
    python ima_wechat.py "<URL>" --text      # 输出可读文本而非 JSON

参数:
    input              ima 分享卡片 URL 或裸 shareId（必填）
    -n, --num          最多输出条数，默认 20
    --only-wechat      只保留 media_type_info.name == "公众号" 的条目（默认开启）
    --all              不过滤媒体类型，输出全部条目
    -o, --output       结果写入 JSON 文件（可选）
    --text             以可读文本输出（默认 JSON）

说明：本脚本只解析"已知 shareId 的单个 ima 知识库分享"，
不负责按关键词搜索 ima 知识库（ima 分享页未提供公开搜索接口）。
关键词检索仍由内置 WebSearch 的 site:mp.weixin.qq.com 完成。
"""
import argparse
import datetime as _dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://ima.qq.com/cgi-bin/knowledge_share_get/get_share_info"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
CN_TZ = _dt.timezone(_dt.timedelta(hours=8))


def extract_share_id(raw):
    """从 ima 卡片 URL 或裸字符串中提取 shareId。"""
    raw = raw.strip()
    parsed = urllib.parse.urlparse(raw)
    if parsed.scheme and parsed.netloc:
        qs = urllib.parse.parse_qs(parsed.query)
        sid = qs.get("shareId", [""])[0]
        if sid:
            return sid
        # 兼容 #/ 路由形式
        m = re.search(r"shareId[=/]([0-9a-f]{16,64})", raw)
        return m.group(1) if m else ""
    # 裸 shareId 或含 shareId= 的字符串
    m = re.search(r"shareId[=/]?([0-9a-f]{16,64})", raw, re.I)
    return m.group(1) if m else (raw if re.fullmatch(r"[0-9a-f]{16,64}", raw, re.I) else "")


def fetch_share_info(share_id, cursor="", limit=20, folder_id=""):
    """调用 ima get_share_info 接口，返回原始 JSON dict。"""
    payload = json.dumps({
        "shareId": share_id,
        "cursor": cursor,
        "limit": limit,
        "folderId": folder_id,
    }).encode("utf-8")
    req = urllib.request.Request(API, data=payload, headers={
        "Content-Type": "application/json",
        "Referer": "https://ima.qq.com/wiki/",
        "Origin": "https://ima.qq.com",
        "User-Agent": UA,
    })
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return json.loads(resp.read().decode("utf-8", "ignore"))
    except urllib.error.HTTPError as e:
        return {"code": -1, "msg": "HTTP %s" % e.code}
    except Exception as e:
        return {"code": -1, "msg": "%s: %s" % (type(e).__name__, e)}


def _parse_date(intro, create_ms):
    """从 introduction 里提取"发布时间: YYYY年M月D日"，失败则用 create_time。"""
    m = re.search(r"发布时间[:：]\s*(\d{4}年\d{1,2}月\d{1,2}日)", intro or "")
    if m:
        return m.group(1)
    if create_ms:
        try:
            return _dt.datetime.fromtimestamp(int(create_ms) / 1000, CN_TZ).strftime("%Y年%m月%d日")
        except Exception:
            pass
    return ""


def _parse_account(intro):
    m = re.search(r"作者[:：]\s*([^\n\r发布]{2,40})", intro or "")
    return m.group(1).strip() if m else ""


def normalize(data, only_wechat=True, max_n=20):
    """把 ima 原始响应规范化为公众号文章清单。"""
    if data.get("code") != 0:
        return {"total": 0, "articles": [],
                "diagnostic": {"reason": "ima API 返回 code=%s msg=%s" %
                                         (data.get("code"), data.get("msg", "")),
                               "next_step": "确认 shareId 是否有效/是否过期，或用内置 WebSearch 重新找 ima 卡片"}}
    kb = data.get("knowledge_base_info") or {}
    kb_name = (kb.get("basic_info") or {}).get("name", "")
    out = []
    for item in (data.get("knowledge_list") or []):
        mtype = ((item.get("media_type_info") or {}).get("name")) or ""
        if only_wechat and mtype != "公众号":
            continue
        intro = item.get("introduction") or ""
        abstract = item.get("abstract") or ""
        # 概述：优先 AI 摘要，去掉开头的 "AI摘要:" 前缀；否则用正文开头截取
        summary = re.sub(r"^AI摘要[:：]\s*", "", abstract).strip()
        if not summary:
            summary = re.sub(r"^#.*?\n", "", intro).strip()[:300]
        out.append({
            "title": item.get("title", ""),
            "account": _parse_account(intro) or kb_name,
            "date": _parse_date(intro, item.get("create_time")),
            "summary": summary[:500],
            "url": item.get("raw_file_url", ""),
            "media_type": mtype,
            "knowledge_base": kb_name,
            "share_id": data.get("_share_id", ""),
        })
        if len(out) >= max_n:
            break
    return {"total": len(out), "knowledge_base": kb_name, "articles": out}


def render_text(res):
    lines = []
    if res.get("diagnostic"):
        lines.append("诊断：%s" % res["diagnostic"].get("reason", ""))
        lines.append("建议：%s" % res["diagnostic"].get("next_step", ""))
        return "\n".join(lines)
    lines.append("知识库：%s ｜ 命中公众号文章 %d 篇" % (res.get("knowledge_base", ""), res["total"]))
    for i, a in enumerate(res["articles"], 1):
        lines.append("\n%d. 《%s》— %s，%s [公众号评论]" %
                     (i, a["title"], a["account"], a["date"]))
        lines.append("   概述：%s" % a["summary"][:200])
        lines.append("   来源：%s" % a["url"])
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="解析 ima 知识库分享卡片中的公众号文章")
    ap.add_argument("input", help="ima 分享卡片 URL 或裸 shareId")
    ap.add_argument("-n", "--num", type=int, default=20, help="最多输出条数（默认 20）")
    ap.add_argument("--only-wechat", action="store_true", default=True,
                    help="只保留公众号文章（默认）")
    ap.add_argument("--all", action="store_true", help="不过滤媒体类型")
    ap.add_argument("-o", "--output", help="写入 JSON 文件")
    ap.add_argument("--text", action="store_true", help="以可读文本输出")
    args = ap.parse_args()

    if args.all:
        args.only_wechat = False

    share_id = extract_share_id(args.input)
    if not share_id:
        print(json.dumps({"total": 0, "articles": [],
                          "diagnostic": {"reason": "未能从输入中提取 shareId",
                                         "next_step": "传入完整 ima 卡片 URL（含 shareId=...）或裸 32 位 shareId"}},
                         ensure_ascii=False, indent=2))
        return 2

    data = fetch_share_info(share_id, limit=max(args.num, 20))
    data["_share_id"] = share_id
    res = normalize(data, only_wechat=args.only_wechat, max_n=args.num)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
        print("结果已保存到: %s" % args.output, file=sys.stderr)
    if args.text:
        print(render_text(res))
    elif not args.output:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
