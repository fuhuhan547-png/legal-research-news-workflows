#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""贴图转化：纯文字贴图稿自检。

用法：
    python check_copy.py 贴图稿.txt
    python check_copy.py 贴图稿.txt --article 原文.txt
    python check_copy.py 贴图稿.txt --json

检查：标题字数（平台建议，仅提醒）/ 正文段数与字数（只报告，不设限）/ 空行排版（标题-正文-标签之间是否空行、段间是否空行、连续非空行挤在一起、多余空行、段首缩进、单段偏长；一行全角空格 U+3000 占位的空行按空行识别）/ 读感（一句话成段是否过多、是否有连续一句话段落、短段是否偏多、平均段长是否过碎）/ 结尾 # 关键词标签（必须有、3–5 个、格式）/ 数字与引语是否在原文 / 绝对化用语 / 标题党词 / AI 腔 / 引流话术 / Markdown 残留。
退出码：0 通过（可带警告）；1 有 ❌ 未通过；2 文件或参数错误。
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

TITLE_MAX = 20              # 平台建议值，超过只提醒
TAG_MIN, TAG_MAX = 3, 5     # 建议标签数
TAG_LEN_WARN = 12           # 单个标签字数上限（提醒）

ABSOLUTE_WORDS = ["最好", "最佳", "最强", "最高级", "第一", "唯一", "100%", "顶级",
                  "国家级", "绝对", "必然", "稳赚", "零风险", "保本", "保证收益", "一定能"]
CLICKBAIT_WORDS = ["震惊", "必看", "建议收藏", "速看", "疯传", "不看后悔"]
AI_WORDS = ["首先", "其次", "最后", "综上所述", "值得注意的是", "赋能", "抓手",
            "闭环", "维度", "众所周知", "显而易见", "在当今", "随着"]
TAG_BANNED = ["必看", "干货", "建议收藏", "涨知识", "涨姿势", "速看", "热门", "爆款", "推荐"]
CTA_WORDS = ["关注我", "点赞", "转发", "加微信", "扫码", "收藏", "在看"]
MD_MARKS = ["##", "**", "- ", "1. ", "2. ", "3. "]
TAG_PUNCT = "，。、；：！？,.;:!?"
SENT_END_RE = re.compile(r"[。！？!?…]+")   # 句子结束标记，用于判断「一句话成段」
FRAGMENT_MAX = 50          # 单句成段且不足 50 字，视为碎片段
SHORT_PARA = 30            # 不足 30 字且成句的段落，视为短段
AVG_PARA_MIN = 55          # 3 段以上时，平均段长低于此值提示「偏碎」

LEVEL_OK, LEVEL_WARN, LEVEL_FAIL = "OK", "WARN", "FAIL"
MARK = {LEVEL_OK: "✅", LEVEL_WARN: "⚠️", LEVEL_FAIL: "❌"}


def char_len(text):
    """非空白字符数。"""
    return len(re.sub(r"\s", "", str(text or "")))


def norm(text):
    """去掉空白与逗号，用于原文比对。"""
    return re.sub(r"[\s,，]", "", str(text or ""))


def parse(text):
    """把贴图稿拆成 (标题, [正文段落], 结尾标签行)。

    最后一行（或末尾连续几行）以 # 开头，视为标签行；其余非空行为正文。
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    idx = [i for i, l in enumerate(lines) if l.strip()]
    if not idx:
        return "", [], ""
    first = idx[0]
    title = re.sub(r"^(标题[:：]\s*|#+\s*)", "", lines[first].strip()).strip()

    # 从末尾往前收集连续的 # 行
    tag_start = None
    for i in reversed(idx):
        if i == first:
            break
        if lines[i].strip().startswith("#"):
            tag_start = i
        else:
            break

    if tag_start is not None:
        tag_line = " ".join(lines[i].strip() for i in idx if i >= tag_start)
        body_end = tag_start
    else:
        tag_line = ""
        body_end = idx[-1] + 1

    paras, cur = [], []
    for i in range(first + 1, body_end):
        line = lines[i]
        if line.strip():
            cur.append(line.strip())
        elif cur:
            paras.append("".join(cur))
            cur = []
    if cur:
        paras.append("".join(cur))
    return title, paras, tag_line


def check(text, article_text=None):
    results = []

    def add(level, msg):
        results.append((level, msg))

    title, paras, tag_line = parse(text)
    if not title:
        add(LEVEL_FAIL, "没有读到标题：第一行应为标题（可写「标题：…」）")
        return results

    # ---------- 标题 ----------
    tl = char_len(title)
    if tl > TITLE_MAX:
        add(LEVEL_WARN, "标题 %d 字，超过平台建议的 %d 字（可接受，能短则短）：%s" % (tl, TITLE_MAX, title))
    else:
        add(LEVEL_OK, "标题 %d 字（平台建议 ≤%d）：%s" % (tl, TITLE_MAX, title))
    if "！" in title or "!" in title:
        add(LEVEL_WARN, "标题含感叹号：%s" % title)

    # ---------- 排版：空行分段 ----------
    raw_lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    nzi = [i for i, l in enumerate(raw_lines) if l.strip()]
    first_i = nzi[0]
    tag_i = None
    for i in reversed(nzi):
        if i == first_i:
            break
        if raw_lines[i].strip().startswith("#"):
            tag_i = i
        else:
            break
    body_end_i = tag_i if tag_i is not None else len(raw_lines)

    # 1) 标题与正文之间要有空行
    has_body_lines = any(raw_lines[j].strip() for j in range(first_i + 1, body_end_i))
    if has_body_lines and raw_lines[first_i + 1].strip():
        add(LEVEL_FAIL, "标题与正文之间缺一个空行：标题下面先空一行，再写正文")

    # 2) 正文内连续非空行（段与段挤在一起）
    runs, run_start = [], None
    for i in range(first_i + 1, body_end_i):
        if raw_lines[i].strip():
            if run_start is None:
                run_start = i
        else:
            if run_start is not None:
                runs.append((run_start, i - 1))
                run_start = None
    if run_start is not None:
        runs.append((run_start, body_end_i - 1))
    crowded = [(a, b) for a, b in runs if b > a]
    if crowded:
        desc = "；".join("第%d–%d行" % (a + 1, b + 1) for a, b in crowded[:6])
        add(LEVEL_FAIL, "正文有 %d 处连续多行未空行分段（%s）：段与段之间必须空一行，不能挤在一起" % (len(crowded), desc))
    elif runs:
        add(LEVEL_OK, "空行分段：正文 %d 段之间均已空行" % len(runs))

    # 3) 正文与标签行之间要有空行
    if tag_i is not None and has_body_lines and raw_lines[tag_i - 1].strip():
        add(LEVEL_FAIL, "正文与结尾标签行之间缺一个空行：标签行前空一行")

    # 4) 多余空行（连续空行 > 1）
    multi_blank, blank_run = 0, 0
    for i in range(first_i + 1, body_end_i):
        if raw_lines[i].strip():
            blank_run = 0
        else:
            blank_run += 1
            if blank_run == 2:
                multi_blank += 1
    if multi_blank:
        add(LEVEL_WARN, "有 %d 处连续空行超过 1 行：段间保留一个空行即可" % multi_blank)

    # 5) 分隔空行是否用全角空格占位（防公众号粘贴吞行）
    pure_blank = [i + 1 for i in range(first_i + 1, body_end_i) if raw_lines[i] == ""]
    if pure_blank:
        add(LEVEL_WARN, "有 %d 行分隔空行是纯空白行（第 %s 行）：粘贴到公众号后台可能被吞掉，建议改成一行全角空格（　）占位"
            % (len(pure_blank), "、".join(map(str, pure_blank[:8]))))

    # 6) 段首缩进 / 空格对齐
    indented = [i + 1 for i in range(first_i + 1, body_end_i)
                if raw_lines[i].strip() and raw_lines[i] != raw_lines[i].lstrip()]
    if indented:
        add(LEVEL_WARN, "正文第 %s 行有缩进/前导空格：贴图正文不首行缩进、不空格对齐" % "、".join(map(str, indented[:8])))

    # ---------- 正文：只报告，不设限 ----------
    n = len(paras)
    body = "\n".join(paras)
    total = char_len(body)
    if n == 0:
        add(LEVEL_FAIL, "没有读到正文：标题与标签行之间应为正文")
    else:
        avg = total // n
        add(LEVEL_OK, "正文 %d 段、%d 字，平均每段约 %d 字（结构与篇幅不设限，以做文章引子为准）" % (n, total, avg))
        for i, p in enumerate(paras):
            pl = char_len(p)
            if pl > 160:
                add(LEVEL_WARN, "第%d段约 %d 字，偏长：看看能否按意思再切一段（不强制）" % (i + 1, pl))

        # ---------- 读感：一句话成段 / 碎段 ----------
        # 碎片段 = 只有一句话（一个句末标点）且不足 FRAGMENT_MAX 字的段落；
        # 长句成段（≥FRAGMENT_MAX 字，如带分号的长规则句）不算碎片段。
        sent_counts = [len(SENT_END_RE.findall(p)) or 1 for p in paras]
        fragments = [i + 1 for i, p in enumerate(paras)
                     if sent_counts[i] <= 1 and char_len(p) < FRAGMENT_MAX]
        frag_set = set(fragments)
        consec = [i for i in range(1, n) if (i + 1) in frag_set and i in frag_set]
        short_idx = [i + 1 for i, p in enumerate(paras) if char_len(p) < SHORT_PARA]

        if len(fragments) > 1:
            add(LEVEL_WARN, "一句话/短句成段的段落有 %d 段（第 %s 段）：全篇最多 1 段（只用于开头钩子或结尾收束），其余请按原文意思并回相邻段"
                % (len(fragments), "、".join(map(str, fragments[:8]))))
        if consec:
            add(LEVEL_WARN, "第 %s 段连续两段都是一句话段落：读感发碎，请合并成一段或把同一层意思写完整"
                % "、".join("%d/%d" % (i, i + 1) for i in consec[:6]))
        if len(short_idx) >= 3 or (n >= 4 and len(short_idx) * 2 >= n):
            add(LEVEL_WARN, "短段偏多（第 %s 段不足 %d 字）：分段过碎，建议按原文意思合并，让每段 2–5 句把一层意思说完整"
                % ("、".join(map(str, short_idx[:8])), SHORT_PARA))
        if n >= 3 and avg < AVG_PARA_MIN:
            add(LEVEL_WARN, "段落偏碎：平均每段约 %d 字（低于 %d 字）：建议把同一层意思合并，每段 2–5 句读感更顺"
                % (avg, AVG_PARA_MIN))
        if len(fragments) <= 1 and not consec and len(short_idx) < 3 and not (n >= 3 and avg < AVG_PARA_MIN):
            add(LEVEL_OK, "段落节奏：平均每段约 %d 字，一句话/短句成段 %d 段，读感正常" % (avg, len(fragments)))

    # ---------- 结尾 # 标签 ----------
    tags = re.findall(r"#([^\s#]+)", tag_line) if tag_line else []
    residual = re.sub(r"#[^\s#]+", "", tag_line).strip() if tag_line else ""
    if not tag_line:
        add(LEVEL_FAIL, "最后一行应为 # 关键词标签行（3–5 个，空格分隔），例如： #越南酒驾 #出海合规 #越南法律")
    else:
        if residual:
            add(LEVEL_WARN, "标签行里混入了非标签文字（%s）：标签行只放 #关键词，空格分隔" % residual[:30])
        if not tags:
            add(LEVEL_FAIL, "标签行没有解析到 # 关键词：%s" % tag_line[:40])
        elif not (TAG_MIN <= len(tags) <= TAG_MAX):
            add(LEVEL_WARN, "标签 %d 个，建议 %d–%d 个：%s" % (len(tags), TAG_MIN, TAG_MAX, tag_line[:60]))
        else:
            add(LEVEL_OK, "结尾标签 %d 个：%s" % (len(tags), " ".join("#" + t for t in tags)))
        for t in tags:
            if char_len(t) > TAG_LEN_WARN:
                add(LEVEL_WARN, "标签「#%s」%d 字，偏长（建议 ≤%d 字）" % (t, char_len(t), TAG_LEN_WARN))
            if any(p in t for p in TAG_PUNCT):
                add(LEVEL_WARN, "标签「#%s」含标点：标签之间用空格分隔，不加标点" % t)
            if t in TAG_BANNED:
                add(LEVEL_WARN, "标签「#%s」属泛流量词：不加必看/干货/建议收藏一类" % t)

    if "原文在" in text:
        add(LEVEL_WARN, "检测到「原文在…」：当前版本结尾不写原文引导行，直接用 # 标签收尾")
    if tag_line and "《" in tag_line:
        add(LEVEL_WARN, "标签行含书名号：标签行只放 # 关键词")

    # ---------- Markdown 残留 ----------
    md_hits = [m for m in MD_MARKS if m in body]
    if md_hits:
        add(LEVEL_WARN, "正文含 Markdown / 列表标记（%s）：贴图正文应为纯文字" % "、".join(md_hits))

    # ---------- 禁词 / 引流话术 ----------
    all_text = [("标题", title)] + [("第%d段" % (i + 1), p) for i, p in enumerate(paras)]
    if tag_line:
        all_text.append(("标签", tag_line))
    abs_hits, ai_hits, click_hits, cta_hits = [], [], [], []
    for loc, t in all_text:
        for w in ABSOLUTE_WORDS:
            if w in t:
                abs_hits.append("%s「%s」" % (loc, w))
        for w in AI_WORDS:
            if w in t:
                ai_hits.append("%s「%s」" % (loc, w))
        for w in CLICKBAIT_WORDS:
            if w in t:
                click_hits.append("%s「%s」" % (loc, w))
        for w in CTA_WORDS:
            if w in t:
                cta_hits.append("%s「%s」" % (loc, w))
    if abs_hits:
        add(LEVEL_WARN, "绝对化用语（%d 处）：%s" % (len(abs_hits), "；".join(abs_hits[:8])))
    else:
        add(LEVEL_OK, "未发现绝对化用语")
    if click_hits:
        add(LEVEL_WARN, "标题党词（%d 处）：%s" % (len(click_hits), "；".join(click_hits[:8])))
    if ai_hits:
        add(LEVEL_WARN, "AI 腔 / 套话（%d 处）：%s" % (len(ai_hits), "；".join(ai_hits[:8])))
    if cta_hits:
        add(LEVEL_WARN, "引流 / 互动话术（%d 处）：%s" % (len(cta_hits), "；".join(cta_hits[:8])))

    # ---------- 对照原文 ----------
    if article_text is not None:
        art = norm(article_text)
        if not art:
            add(LEVEL_WARN, "原文为空，跳过数字与引语核对")
        else:
            num_re = re.compile(r"\d+(?:\.\d+)?%?")
            missing, seen = [], set()
            for loc, t in all_text:
                for m in num_re.findall(t):
                    if m in seen:
                        continue
                    seen.add(m)
                    if m not in art:
                        missing.append("%s「%s」" % (loc, m))
            if missing:
                add(LEVEL_WARN, "数字未在原文找到（%d 个，人工确认是否原文用中文数字或换算）：%s"
                    % (len(missing), "；".join(missing[:10])))
            else:
                add(LEVEL_OK, "数字核对：%d 个数字均能在原文找到" % len(seen))

            quote_re = re.compile(r"[“「『\"]([^”」』\"]{2,})[”」』\"]")
            miss_q = []
            for loc, t in all_text:
                for q in quote_re.findall(t):
                    if norm(q) and norm(q) not in art:
                        miss_q.append("%s「%s」" % (loc, q[:20]))
            if miss_q:
                add(LEVEL_WARN, "引语未在原文找到（%d 处）：%s" % (len(miss_q), "；".join(miss_q[:8])))
            else:
                add(LEVEL_OK, "引语核对：未发现原文中不存在的引语")

            # 标签原文依据：直接出现 / 概括词（人工确认）
            if tags:
                hit = [t for t in tags if norm(t) in art]
                miss = [t for t in tags if norm(t) not in art]
                if miss:
                    add(LEVEL_OK, "标签原文依据：%d 个直接出现在原文；%d 个为概括词（%s），人工确认有原文依据即可"
                        % (len(hit), len(miss), " ".join("#" + t for t in miss)))
                else:
                    add(LEVEL_OK, "标签原文依据：%d 个标签均直接出现在原文" % len(hit))
    else:
        add(LEVEL_WARN, "未提供 --article 原文，跳过数字与引语核对（强烈建议传）")

    return results


def main():
    parser = argparse.ArgumentParser(description="贴图转化：纯文字贴图稿自检")
    parser.add_argument("draft", help="贴图稿 txt/md 路径")
    parser.add_argument("--article", help="原文 txt/md 路径（用于数字与引语反查）")
    parser.add_argument("--json", action="store_true", help="输出 JSON 结果")
    args = parser.parse_args()

    try:
        text = Path(args.draft).read_text(encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        print("读取贴图稿失败：%s" % exc, file=sys.stderr)
        sys.exit(2)

    article_text = None
    if args.article:
        try:
            article_text = Path(args.article).read_text(encoding="utf-8")
        except Exception as exc:  # noqa: BLE001
            print("读取原文失败：%s" % exc, file=sys.stderr)
            sys.exit(2)

    results = check(text, article_text)
    n_ok = sum(1 for lv, _ in results if lv == LEVEL_OK)
    n_warn = sum(1 for lv, _ in results if lv == LEVEL_WARN)
    n_fail = sum(1 for lv, _ in results if lv == LEVEL_FAIL)

    if args.json:
        print(json.dumps({
            "ok": n_ok, "warn": n_warn, "fail": n_fail,
            "items": [{"level": lv, "message": msg} for lv, msg in results],
            "passed": n_fail == 0,
        }, ensure_ascii=False, indent=2))
    else:
        print("贴图转化自检｜%s" % args.draft)
        print("-" * 56)
        for lv, msg in results:
            print("%s %s" % (MARK[lv], msg))
        print("-" * 56)
        verdict = "通过" if n_fail == 0 else "未通过，先改文案再交付"
        print("结果：%s（✅%d / ⚠️%d / ❌%d）" % (verdict, n_ok, n_warn, n_fail))

    sys.exit(0 if n_fail == 0 else 1)


if __name__ == "__main__":
    main()
