#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""微信公众号文章检索（零依赖，仅用 Python 标准库）。

通过搜狗微信搜索抓取文章列表，返回标题、概要、发布时间、来源公众号、
可访问链接。用于补足通用 WebSearch 对微信公众号覆盖不足的场景。

用法:
    python search_wechat.py "越南 外商投资 法" -n 15
    python search_wechat.py "越南劳动法" -n 20 -o result.json
    python search_wechat.py "东盟 数据合规" -n 10 --resolve-url

参数:
    query              检索关键词（必填）
    -n, --num          返回条数，默认 10，最大 50
    -o, --output       将结果写入 JSON 文件（可选）
    --resolve-url      尝试把搜狗中间链接解析为 mp.weixin.qq.com 真实链接
                       （反爬严格，失败时保留中间链接并标记 url_resolved=false）

0 条结果时：stderr 输出诊断（验证码/HTTP 错误/页面片段），JSON 中附 diagnostic 字段，
并建议改用 Bing site: 兜底：multi_search.py "site:mp.weixin.qq.com <词>" -e bing-int --fetch
发布时间统一按北京时间（UTC+8）格式化。
"""
import argparse
import datetime as _dt
import gzip
import http.cookiejar
import json
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

# 公众号文章发布时间按北京时间（UTC+8）呈现，避免跨时区服务器解析偏移一天
CN_TZ = _dt.timezone(_dt.timedelta(hours=8))


def _fmt_cn_time(epoch):
    """把 unix 时间戳格式化为东八区的 datetime 与日期文本。"""
    dt = _dt.datetime.fromtimestamp(epoch, CN_TZ)
    return dt.strftime("%Y-%m-%d %H:%M:%S"), dt.strftime("%Y年%m月%d日")

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edg/124.0.0.0 Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
]

BASE_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Referer": "https://weixin.sogou.com/",
}

_cookiejar = http.cookiejar.CookieJar()
_opener = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(_cookiejar),
    urllib.request.HTTPSHandler(),
)


def _ua():
    return random.choice(USER_AGENTS)


def _decode(raw, encoding):
    if not encoding:
        return raw
    enc = encoding.lower()
    try:
        if "gzip" in enc:
            return gzip.decompress(raw)
        if "deflate" in enc:
            return zlib.decompress(raw, -zlib.MAX_WBITS)
    except Exception:
        return raw
    return raw


def fetch(url, timeout=20, referer=None):
    headers = dict(BASE_HEADERS)
    headers["User-Agent"] = _ua()
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, headers=headers)
    resp = _opener.open(req, timeout=timeout)
    raw = _decode(resp.read(), resp.headers.get("Content-Encoding"))
    return raw.decode("utf-8", errors="replace"), resp.geturl()


def warm_cookie():
    """访问搜狗门户获取 SNUID 等 cookie，降低被拦概率。"""
    try:
        fetch("https://v.sogou.com/v?ie=utf8&query=&p=40030600", timeout=10)
    except Exception:
        pass
    try:
        fetch("https://weixin.sogou.com/", timeout=10)
    except Exception:
        pass


def _strip_tags(html):
    text = re.sub(r"<script[\s\S]*?</script>", "", html)
    text = re.sub(r"<style[\s\S]*?</style>", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_articles(html, max_results):
    articles = []
    # 搜狗微信结果块：<li id="sogou_vr_11002601_box_N" ...>
    blocks = re.findall(r"<li[^>]*id=[\"']sogou_vr_[\w]+_box_\d+[\"'][\s\S]*?</li>", html)
    if not blocks:
        blocks = re.findall(r"<li[^>]*class=[\"'][^\"']*news-box[^\"']*[\"'][\s\S]*?</li>", html)

    for block in blocks:
        if len(articles) >= max_results:
            break
        m_title = re.search(r"<h3>\s*<a[^>]*href=[\"']([^\"']+)[\"'][^>]*>([\s\S]*?)</a>", block)
        if not m_title:
            continue
        url, title_html = m_title.group(1), m_title.group(2)
        if url.startswith("/"):
            url = "https://weixin.sogou.com" + url
        title = _strip_tags(title_html)

        m_summary = re.search(r"<p[^>]*class=[\"']txt-info[\"'][^>]*>([\s\S]*?)</p>", block)
        summary = _strip_tags(m_summary.group(1)) if m_summary else ""

        source = ""
        m_source = re.search(r"<a[^>]*class=[\"']account[\"'][^>]*>([\s\S]*?)</a>", block)
        if m_source:
            source = _strip_tags(m_source.group(1))
        if not source:
            m_source = re.search(r"class=[\"']all-time-y2[\"'][^>]*>([\s\S]*?)</", block)
            if m_source:
                source = _strip_tags(m_source.group(1))

        datetime_str, date_text = "", ""
        ts = re.search(r"(\d{10})", block)
        if ts:
            datetime_str, date_text = _fmt_cn_time(int(ts.group(1)))
        else:
            m_dt = re.search(r"timeConvert\([\"'](\d{10})[\"']\)", block)
            if m_dt:
                datetime_str, date_text = _fmt_cn_time(int(m_dt.group(1)))

        articles.append({
            "title": title,
            "url": url,
            "summary": summary,
            "datetime": datetime_str,
            "date_text": date_text,
            "source": source,
        })
    return articles


def resolve_real_url(url):
    """尝试解析搜狗中间链接为 mp.weixin.qq.com 真实链接。"""
    if "weixin.sogou.com" not in url:
        return url, True
    try:
        html, _ = fetch(url, timeout=8, referer="https://weixin.sogou.com/")
        parts = re.findall(r"url\s*\+=\s*['\"]([^'\"]*)['\"]", html)
        joined = "".join(parts)
        if "mp.weixin.qq.com" in joined:
            return joined, True
        m = re.search(r"location\.href\s*=\s*[\"']([^\"']+)", html)
        if m and "mp.weixin.qq.com" in m.group(1):
            return m.group(1), True
    except Exception:
        pass
    return url, False


def search(query, num=10, resolve=False):
    num = min(int(num), 50)
    warm_cookie()
    articles = []
    page = 1
    pages_needed = max(1, (num + 9) // 10)
    diag = {"pages_fetched": 0, "captcha": False, "errors": [], "last_html_head": ""}
    while len(articles) < num and page <= pages_needed:
        qs = urllib.parse.urlencode({
            "query": query, "s_from": "input", "_sug_": "n",
            "type": "2", "page": str(page), "ie": "utf8",
        })
        url = "https://weixin.sogou.com/weixin?" + qs
        try:
            html, _ = fetch(url, timeout=25)
            diag["pages_fetched"] += 1
            low = html.lower()
            if any(k in low for k in ("验证码", "captcha", "人机校验", "antispider")):
                diag["captcha"] = True
            if not diag["last_html_head"]:
                diag["last_html_head"] = re.sub(r"\s+", " ", html[:200])
        except Exception as exc:
            diag["errors"].append("第%d页: %s" % (page, exc))
            print("请求第%d页失败: %s" % (page, exc), file=sys.stderr)
            break
        parsed = parse_articles(html, num - len(articles))
        if not parsed:
            break
        articles.extend(parsed)
        page += 1
        if page <= pages_needed:
            time.sleep(0.6 + random.random())

    articles = articles[:num]
    if resolve:
        for a in articles:
            a["url"], a["url_resolved"] = resolve_real_url(a["url"])
            time.sleep(0.4 + random.random() * 0.6)
    result = {"query": query, "total": len(articles), "articles": articles}
    # 0 条时必须输出可行动的诊断，便于按 SKILL.md 切到 Bing site: 兜底
    if not articles:
        reason = ("检测到验证码/人机校验" if diag["captcha"] else
                  "页面结构变化或检索词无命中" if diag["pages_fetched"] else
                  "请求失败：" + "; ".join(diag["errors"]))
        result["diagnostic"] = {
            "reason": reason,
            "pages_fetched": diag["pages_fetched"],
            "captcha": diag["captcha"],
            "html_head": diag["last_html_head"],
            "next_step": "改用 multi_search.py 'site:mp.weixin.qq.com <关键词>' -e bing-int --fetch 兜底",
        }
        print("[search_wechat] 0 条结果，诊断：%s；已抓取页面 %d；验证码=%s；建议：%s"
              % (reason, diag["pages_fetched"], diag["captcha"], result["diagnostic"]["next_step"]),
              file=sys.stderr)
    return result


def main():
    ap = argparse.ArgumentParser(description="微信公众号文章检索（零依赖）")
    ap.add_argument("query", help="检索关键词")
    ap.add_argument("-n", "--num", type=int, default=10, help="返回条数（默认10，最大50）")
    ap.add_argument("-o", "--output", help="输出 JSON 文件路径")
    ap.add_argument("--resolve-url", action="store_true", help="解析真实微信文章链接")
    args = ap.parse_args()

    result = search(args.query, args.num, args.resolve_url)
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(payload)
        print("结果已保存到: %s" % args.output, file=sys.stderr)
    print(payload)


if __name__ == "__main__":
    main()
