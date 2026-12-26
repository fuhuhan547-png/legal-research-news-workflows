# legal-research-news-workflows

法律检索与公众号内容工作流 Agent Skills 合集，用于技能版本管理、作品展示及向 WorkBuddy 等平台发布。

## 目录结构

```
skills/
├── legal-research/                      # 一、法律检索
│   └── asean-legal-research/            # 东盟十国 + 东帝汶法律检索（v2.5.0）
├── wechat-toolkit/                      # 二、公众号通用工具（写作 / 排版 / 贴图）
│   ├── gzh-article-writer/              # 公众号文章撰写（v1.2.0）
│   ├── gzh-design-skill/                # 公众号排版引擎（v1.8.4，AGPL-3.0）
│   └── tietu-converter/                 # 文章转贴图纯文字稿（v2.4.0）
└── legal-wechat-pipelines/              # 三、法律领域公众号全流程（组合上面的通用工具）
    ├── cn-legal-hotspot-wechat/         # 国内法律热点全流程（v1.1.0）
    └── vietnam-legal-news-wechat/       # 越南法律热点全流程（v1.6.0）
```

## 技能总览

| 分类 | 技能 | 版本 | 一句话功能 |
|---|---|---|---|
| 法律检索 | [`asean-legal-research`](skills/legal-research/asean-legal-research/) | v2.5.0 | 东盟十国 + 东帝汶法律法规、政策、公告及 RCEP 等协定穷尽检索 |
| 公众号通用工具 | [`gzh-article-writer`](skills/wechat-toolkit/gzh-article-writer/) | v1.2.0 | 从想法到可发布成稿：选题角度、标题打分、大纲、正文、去 AI 味、审稿自检 |
| 公众号通用工具 | [`gzh-design-skill`](skills/wechat-toolkit/gzh-design-skill/) | v1.8.4 | 把 Markdown / Word / PDF / 纯文本排成可直接粘贴进公众号编辑器的 HTML |
| 公众号通用工具 | [`tietu-converter`](skills/wechat-toolkit/tietu-converter/) | v2.4.0 | 把已写好的公众号文章改写成一条贴图（图片消息）纯文字稿 |
| 法律公众号流水线 | [`cn-legal-hotspot-wechat`](skills/legal-wechat-pipelines/cn-legal-hotspot-wechat/) | v1.1.0 | 国内法律热点：检索选题 → 分类撰写（转载 / 解读 / 案例点评）→ 法律主题排版 → 可选推草稿箱 |
| 法律公众号流水线 | [`vietnam-legal-news-wechat`](skills/legal-wechat-pipelines/vietnam-legal-news-wechat/) | v1.6.0 | 越南法律热点：检索选题 → 撰写（双向影响 + 合规动作）→ 律政深蓝排版 → 可选推草稿箱 |

> 三类的关系：`wechat-toolkit` 里的三个技能可单独使用，也是 `legal-wechat-pipelines` 两条流水线在撰写、排版、贴图三个环节调用的通用能力；`legal-research` 负责法条与官方来源的穷尽检索，流水线遇到需要深挖条文时转给它。

## 一、法律检索：asean-legal-research

输入自然语言法律问题，输出一份可复核的检索结论：

- 覆盖东盟十国及东帝汶，按国别定位官方法规库、公报和部委公告；
- 同步纳入 RCEP、ACFTA、CPTPP、WTO、BIT、DTA 等区域与双边协定；
- 中、英、目标国官方语言三语并行检索，官方来源优先；
- 结果按“相关强度 → 文件效力”两级排序，逐条给出相关内容概述与来源链接；
- 结论先行，区分“基于法规的结论”与“实务观点”，并附不确定性说明。

适用场景：东盟投资准入、外资持股、公司设立；跨境用工、工作许可、社保与劳动合规；进出口原产地规则、关税与区域协定适用；数据跨境、知识产权、税务安排等域外法查明。

使用示例：

- 在越南设厂，外籍员工工作许可和社保有什么要求？把相关法条和公告都找出来，按相关度排好，附链接
- 泰国 BOI 投资优惠政策 2026 年有哪些变化？
- 新加坡公司注册与雇佣外国人的工作准证要求在哪里查？

目录内附 `README.md`（详细说明）、`references/`（渠道清单、排序规则、检索策略等）、`scripts/`（可选检索脚本）、`evidence/INDEX.md`（证据索引模板）。

## 二、公众号通用工具：wechat-toolkit

### gzh-article-writer — 公众号文章撰写

面向任意领域公众号作者的写作技能：选题与角度评估 → 标题候选与打分 → 结构化大纲 → 正文撰写 → 去 AI 味 → 交付前自检。支持 L1 / L2 / L3 三档执行、推断纪律与五项评分审稿，不依赖任何付费接口。只输出文字，不产出 HTML。

触发词：写公众号、公众号文章、公众号文案、帮我写一篇、起标题、搭大纲、爆款文章、去 AI 味。

### gzh-design-skill — 公主号排版

把 Markdown 转换成可直接粘贴进公众号编辑器、粘贴后样式不丢失的 HTML。核心是 `references/` 下的主题组件库（单一来源 `references/theme-index.md`），含 9 套主题，其中 3 套为法律题材：律政深蓝 `legal-navy`、法治朱白 `legal-crimson`、法典米白 `legal-parchment`。支持 Markdown / Word / PDF / 纯文本输入、一键自动排版、按描述或参考图生成新主题；内置合规校验、原文完整性校验、双端溢出审计与多主题对比预览。

触发场景：公众号排版、文章转公众号 HTML、自动排版、生成新主题 / 自定义风格。

> 许可说明：本目录基于开源项目 [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（作者：甲木 × 摸鱼小李）修改，依 **GNU AGPL-3.0** 发布，详见该目录 `LICENSE` 与 `NOTICE`。它不适用仓库内其他技能的专有许可。

### tietu-converter — 贴图转化

把已经写好的公众号文章，改写成一条可直接发布的公众号贴图（图片消息 / 贴图号）纯文字稿：先读懂原文，只挑 1 个钩子 + 1–2 个核心点来转化（不做全文摘要），只做轻微的口语化、精练化调整，事实、数字、文号、立场与原文一致；正文空行分段，结尾附 `#关键词` 话题标签。只输出纯文字，不出图、不做复杂排版、不新增内容。

触发词：贴图转化、文章转贴图、贴图文案、贴图文字稿。

## 三、法律公众号流水线：legal-wechat-pipelines

两个技能都是「检索与选题 → 撰写 → 排版（→ 可选推草稿箱）→ 手动触发的贴图转化」的多阶段流水线，每个阶段结束都停下等待用户确认，不自动进入下一步；写作、排版、贴图的规则分别与 `gzh-article-writer`、`gzh-design-skill`、`tietu-converter` 当前版同步，单独使用通用工具与走流水线效果一致。

### cn-legal-hotspot-wechat — 国内法律热点全流程

面向国内法律热点公众号（新法新规、司法解释、政策文件、热点案例）：

- 分层检索国内新法新规、司法解释、政策文件与热点案例，按双轨打分卡排出可选题清单；
- 分类撰写：新法 / 政策原文零改动转载（编者按另置）、政策与新规解读、热点案例先梳理再给 3–5 个点评角度卡供选定后写评论；
- 确认后的定稿逐字锁定；排版从律政深蓝、法典米白、法治朱白三套法律主题中给出选项，校验后可推公众号草稿箱；
- 定稿后可手动触发贴图转化。

### vietnam-legal-news-wechat — 越南法律热点全流程

面向「中国企业出海越南」主题的律师公众号：

- 分层检索越南合规、跨境、法律热点，按打分卡排出可选题清单；
- 区分纯新闻与可评论两类撰写，可评论类须给出双向影响与合规动作；
- 固定用律政深蓝主题排版，校验后可推公众号草稿箱；可抓取配图；
- 定稿后可手动触发贴图转化。

## 安装与使用

1. 按上方目录进入要用的技能文件夹（每个含 `SKILL.md` 的文件夹为一个独立技能）；
2. 下载该文件夹，放入所用 Agent 的技能目录，或通过 WorkBuddy 技能市场安装；
3. 按各技能 `SKILL.md` 的触发词或场景说明直接使用。

公众号流水线中的「推送公众号草稿箱」需要自备公众号 AppID / AppSecret（通过环境变量配置，仓库不含任何凭证）；不推送时，把生成的 HTML 粘贴进公众号编辑器即可。

## 合规与免责声明

- 本仓库仅提供法律信息检索、核验、聚合方法以及内容写作、排版方法，**不构成法律意见**，不替代执业律师；
- 检索结果的法律法规与执行口径可能随官方解释调整，请以主管机关发布文本为准；
- 技能本身不包含、也不分发任何付费数据库内容或受版权保护的作品全文；
- 检索到的第三方网页、公众号文章等内容的权利归原作者所有；
- 使用时请勿将客户信息、案件材料等敏感数据提交至公开渠道。

## 许可证

- 仓库根目录的 [Apache-2.0](LICENSE) 许可证仅适用于本 README 等仓库级说明文档；
- `skills/` 下每个技能以其目录内的 `LICENSE` 为准，按技能分层：

| 技能 | 许可 | 要点 |
|---|---|---|
| `asean-legal-research` | 作者保留部分权利的公开作品许可（见目录内 `LICENSE`） | 允许公开访问、下载及个人学习研究使用，禁止商业使用与公开再分发；第三方组件见目录内 `NOTICE` |
| `gzh-article-writer`、`tietu-converter`、`cn-legal-hotspot-wechat`、`vietnam-legal-news-wechat` | `LicenseRef-HanJiahao-Proprietary-1.0`（专有 · 保留所有权利） | 允许个人学习、研究与非商业目的安装运行；禁止商业使用、公开再分发及发布修改版本 |
| `gzh-design-skill` | **GNU AGPL-3.0** | 基于 [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（甲木 × 摸鱼小李）修改，修改版同样以 AGPL-3.0 发布；须保留署名、附协议原文、衍生版本同样开源。**不适用**上述专有许可 |

## 版本记录

各技能版本号见其 `SKILL.md` 头部，变更记录见 `SKILL.md` 末尾的版本记录。