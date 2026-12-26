# 配套脚本使用说明（按需读取）

本目录脚本均为零依赖（仅 Python 标准库）、无 API Key。**检索类脚本（1–3）都不是必跑项**；`check_output.py` 是交付前自检，标准/深度档必跑（见第 4 节）。主力检索始终是内置 WebSearch/WebFetch 的三语定点检索。仅在这些情形启用检索类脚本：①中文资讯/公众号广度扫描；②内置检索疑似漏源需交叉验证；③用户明确要求多引擎；④轨道一命中 ima 分享卡片（此时 ima 解析器为必用）。

换电脑可用：脚本只依赖 Python 3 标准库，所有输出路径用相对当前工作区的 `evidence/`（`<工作区>/evidence/...`），不要写死盘符或作者机器路径。

## 1. multi_search.py · 16 引擎广度扫描（可选）

实测对越南语/英文法律查询召回质量差（易跑偏到无关中文站点），**不得作为条文核验主力，0 命中不代表"无此法规"**。

```bash
EV="<当前工作区>/evidence/YYYYMMDD_<主题>"
python scripts/multi_search.py "<中文关键词>" -e bing-cn,baidu,so360 --fetch --json -o "$EV/engines_zh.json"
python scripts/multi_search.py "<关键词>" -e bing-int --fetch --json -o "$EV/engines_en.json"   # 交叉验证
```

规则：
- 引擎选型、操作符（`site:` `filetype:` `intitle:`）、时间过滤见 `references/multi-search-engines.md` 与 `references/multi-search-operators.md`。
- 遇验证码立即停该引擎并换引擎，不死磕；命中结果按规范化 URL 去重，多源命中者排前。
- 关键事实一律回 A 组（含 A3 协定）官方原文核验。
- **数据陷阱**：链接模式（不带 `--fetch`）返回 `result_count: null`、`results: null`、`engines_ok: []` 表示"未抓取、不适用"，**不是"无结果"**。

## 2. ima_wechat.py · ima 分享卡片解析（公众号唯一实测可用脚本通道）

前提：轨道一 `site:mp.weixin.qq.com` 检索命中 `ima.qq.com/wiki/?shareId=...` 的 wechatarticle 卡片。**硬联动：命中卡片必须立即把卡片 URL 喂给本脚本，不得当普通链接丢给用户。**

```bash
python scripts/ima_wechat.py "<ima卡片URL 或 shareId>" -n 20 --text
python scripts/ima_wechat.py "<ima卡片URL>" -o "$EV/wechat_from_ima.json"
```

调 ima 公开接口 `get_share_info`，还原 mp.weixin.qq.com 原文链接 + 标题 + 公众号名 + 日期 + AI 摘要（一次可拿一个知识库里的多篇）。

## 3. search_wechat.py · 搜狗微信检索（实测常 0 条/验证码）

```bash
python scripts/search_wechat.py "<关键词>" -n 15 -o "$EV/wechat.json"
```

搜狗微信常返回 0 条 + 验证码（诊断输出到 stderr）。0 条属常态，**不代表"没有公众号文章"**，不得写成"未检索到"。优先用 ima_wechat.py。

## 通道实测状态（2026-12）

| 通道 | 状态 | 说明 |
|---|---|---|
| ① ima 卡片解析 | ✅ 可用 | 需真实 ima 卡片 URL，命中即用 |
| ② search_wechat.py | ❌ | 常遇验证码/0 条 |
| ③ weixin 引擎 / Bing `site:` 兜底 | ❌ | 脚本忽略 `site:` 语法，常 0 命中 |

任一补充环失败即换下一条、不死磕；全部失败以轨道一（内置 `site:` 检索）为准，不在交付物中说明脚本运行情况。

## 4. check_output.py · 交付物自检（必跑，标准/深度档）

交付前把成稿写入工作区临时文件（如 `evidence/_draft_check.md`）跑一遍，到 0 ERROR 为止；跑完删临时文件，**自检输出不写入交付物**。

```bash
python scripts/check_output.py "evidence/_draft_check.md"
python scripts/check_output.py --selftest      # 自检脚本本身（应输出 SELFTEST PASS）
```

机检项：过程信息泄漏（`evidence/`、档位、引擎、轨道一/二、`INDEX.md`、脚本名等，E-LEAK）、来源行无链接（E-LINK）、核心结论含 `[待核实]`（E-WAIT）、缺固定免责声明（E-DISCLAIMER）、缺「核心结论」（E-CORE）、置信度含「低」但文首无「草稿级」（E-DRAFT）；以及告警项：缺「置信度自评」行、疑似首页链接、核心结论条目无链接、`⚠️仅单源` 但无「需确认事项」。只做存在性与禁用词机检，不替代人工通读。
