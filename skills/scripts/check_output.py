#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""东盟法律检索 · 交付物自检（零依赖，Python 3.7+）

用法：
    python scripts/check_output.py <交付物.md>
    python scripts/check_output.py -            # 从标准输入读取
    python scripts/check_output.py --selftest   # 自检脚本本身

只做「存在性 / 禁用词 / 格式」机检，不替代人工通读；结果仅供内部，不写入交付物。
退出码：0 = 无 ERROR；1 = 有 ERROR；2 = 用法错误。
"""
from __future__ import annotations

import re
import sys
from urllib.parse import urlparse

# 交付物不得出现的过程信息（强：ERROR）
STRONG_LEAK = [
    (r"evidence/", "证据落盘路径"),
    (r"evidence\\", "证据落盘路径"),
    (r"INDEX\.md", "证据索引文件名"),
    (r"检索方向表", "内部诊断表"),
    (r"检索指纹", "内部检索信息"),
    (r"轨道一", "公众号检索通道名"),
    (r"轨道二", "公众号检索通道名"),
    (r"multi_search", "脚本名"),
    (r"search_wechat", "脚本名"),
    (r"ima_wechat", "脚本名"),
    (r"engines_", "脚本产物名"),
    (r"档位", "内部分级"),
    (r"落盘", "内部动作"),
]
# 疑似过程用词（弱：WARNING）
WEAK_LEAK = [
    (r"引擎", "引擎/渠道用词"),
    (r"脚本", "脚本用词"),
]

DISCLAIMER_KEY = "仅供检索参考"
CORE_HEADING = re.compile(r"^##\s*.*核心结论")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SOURCE_LINE = re.compile(r"^\s*[-*]?\s*来源[:：]")
URL_RE = re.compile(r"https?://[^\s\)\]）】>\"'，,。；;]+")
CONF_RE = re.compile(r"置信度自评|置信度[:：]")


def read_text(path):
    if path == "-":
        data = sys.stdin.buffer.read()
    else:
        with open(path, "rb") as f:
            data = f.read()
    for enc in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def check(text):
    issues = []  # (line_no, code, message)；line_no=0 表示全文级
    lines = text.splitlines()

    # 1) 过程信息泄漏
    for i, l in enumerate(lines, 1):
        for pat, why in STRONG_LEAK:
            if re.search(pat, l):
                issues.append((i, "E-LEAK", "交付物出现过程信息：%s（命中 %s）" % (why, pat)))
        for pat, why in WEAK_LEAK:
            if re.search(pat, l):
                issues.append((i, "W-LEAK", "交付物出现疑似过程用词：%s" % why))

    # 2) 固定免责声明
    if DISCLAIMER_KEY not in text:
        issues.append((0, "E-DISCLAIMER", "缺少固定免责声明（应含「%s」）" % DISCLAIMER_KEY))

    # 3) 核心结论区块
    core_start = None
    for i, l in enumerate(lines):
        if CORE_HEADING.match(l):
            core_start = i
            break
    core_lines = []
    if core_start is None:
        issues.append((0, "E-CORE", "缺少「## 核心结论」区块"))
    else:
        for j in range(core_start + 1, len(lines)):
            if HEADING.match(lines[j]) and not lines[j].startswith("###"):
                break
            core_lines.append((j + 1, lines[j]))

    # 4) 核心结论不得含 [待核实]
    for no, l in core_lines:
        if "[待核实]" in l:
            issues.append((no, "E-WAIT", "核心结论出现 [待核实]（紧急操作事实请用 [待核实-本地律师优先核验]）"))
        if re.match(r"^\s*\d+[\.、)]", l) and not URL_RE.search(l):
            issues.append((no, "W-CORE-LINK", "核心结论条目未附来源链接"))

    # 5) 来源行必须有链接；疑似首页链接
    for i, l in enumerate(lines, 1):
        if SOURCE_LINE.match(l) and not URL_RE.search(l):
            issues.append((i, "E-LINK", "「来源」行没有可点击链接"))
        for u in URL_RE.findall(l):
            p = urlparse(u)
            if p.path in ("", "/") and not p.query and not p.fragment:
                issues.append((i, "W-HOME", "疑似首页链接，应给到条文/文件页：%s" % u))

    # 6) 置信度自评与草稿级一致
    conf_lines = [(i, l) for i, l in enumerate(lines, 1) if CONF_RE.search(l)]
    if core_start is not None and not conf_lines:
        issues.append((0, "W-CONF", "未见「置信度自评」行（标准/深度档必出；轻量档可省）"))
    if any("低" in l for _, l in conf_lines) and "草稿级" not in text:
        issues.append((conf_lines[0][0], "E-DRAFT", "置信度自评含「低」但文首缺「⚠️ 草稿级」提示"))

    # 7) 仅单源须进「需确认事项」
    if "仅单源" in text and "需确认事项" not in text:
        issues.append((0, "W-SINGLE", "出现 ⚠️仅单源 但未见「需确认事项」小节"))

    issues.sort(key=lambda x: (x[0] == 0, x[0]))
    return issues


def report(path, issues):
    errs = sum(1 for _, c, _ in issues if c.startswith("E-"))
    warns = len(issues) - errs
    for no, code, msg in issues:
        loc = "%s:%d" % (path, no) if no else path
        print("%s: [%s] %s" % (loc, code, msg))
    print("— %d ERROR, %d WARNING" % (errs, warns))
    return 1 if errs else 0


GOOD = """> ⚠️ 草稿级：本报告部分依据未获原文核验，仅供线索，办理前须按「需确认事项」核验

## 核心结论
1. 越南外籍员工须同时取得工作许可与暂住卡，依据《劳动法典》第 151 条 — https://vbpl.vn/van-ban/chi-tiet/45-2019-qh14

## 一、检索结论（按 相关强度 → 效力 排序）
1. [强相关·法律] 《劳动法典》（45/2019/QH14，2021-01-01 生效）[法规原文]
   - 相关内容：规定外籍员工工作许可的适用条件。
   - 要点：须由雇主申请，并与暂住卡配套使用。
   - 来源：https://vbpl.vn/van-ban/chi-tiet/45-2019-qh14

## 三、综合结论
1. **直接回答**：外籍员工在越南工作须持工作许可。
6. **需确认事项**：社保细则以 2026 年新法令为准，建议向主管机关复核。

**置信度自评**：法条 高｜事实 中｜程序 中｜金额 低

---
以上内容基于公开信息整理，仅供检索参考。法律法规与执行口径可能随官方解释调整，具体事项请以主管机关发布文本为准，必要时应咨询律师。
"""

BAD = """## 核心结论
1. 越南外籍员工须取得工作许可 [待核实] — 详见检索结论

## 一、检索结论
1. [强相关·法律] 《劳动法典》[待核实]
   - 来源：官网首页
   - 官网：https://vbpl.vn/

置信度自评：法条 低｜事实 低｜程序 低｜金额 低
（检索过程见 evidence/20261224_越南用工/，已落盘，档位：标准）
"""


def selftest():
    gi = check(GOOD)
    bi = check(BAD)
    ge = [c for _, c, _ in gi if c.startswith("E-")]
    be = {c for _, c, _ in bi if c.startswith("E-")}
    need = {"E-DISCLAIMER", "E-WAIT", "E-LINK", "E-LEAK", "E-DRAFT"}
    ok = (not ge) and need.issubset(be)
    print("selftest GOOD errors:", ge or "none")
    print("selftest BAD errors:", sorted(be))
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 2
    if argv[1] == "--selftest":
        return selftest()
    try:
        text = read_text(argv[1])
    except OSError as e:
        print("读取失败：%s" % e)
        return 2
    return report(argv[1], check(text))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
