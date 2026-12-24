# 东盟法律检索渠道清单（覆盖东盟十国 + 东帝汶）

检索时按 A → B → C → D 四组渠道执行，按 E 节的优先级顺序推进；**以内置 WebSearch/WebFetch 定点检索为主力**，`scripts/multi_search.py` 仅作可选的广度补充。下列网址均为公开入口；若某入口需登录或改版，改用其公开检索页或同组其他来源。结论中不展示渠道覆盖情况，但检索过程必须覆盖到位。

> 覆盖法域：越南、新加坡、马来西亚、泰国、印度尼西亚、菲律宾、文莱、柬埔寨、老挝、缅甸（东盟十国）及东帝汶；并含跨境所需的中国侧法域与国际/区域协定来源。

## 字段与分级约定

- `source_type`: official（官方）/ firm（律所）/ aggregator（聚合平台）/ paid（付费库）/ wechat（公众号）/ guide（研究指南）
- `access`:
  - `fetch-on-demand`：免费、静态直出，脚本可取标题、文号、日期、链接与单篇正文
  - `browse-only`：有 WAF/Cloudflare/登录/SPA，由浏览器工具按需打开，不写静态抓取规则
  - `account-required`：付费/机构订阅，无账号不取全文，不尝试登录绕过
  - `wechat-search`：仅检索定位 + 单篇读取，不抓历史消息列表
- `auth`: public / waf-challenge / login-walled / subscription
- **统一约束**：律所、聚合、公众号内容排在官方法规源之后；第三方译本与解读须回官方库/公报核验现行有效性；遇 403/CF/验证码/503 立即停止该源，换多引擎链接模式兜底；控频、带正常 UA、不整站镜像、不破解访问控制。

---

## A. 国别官方法规 / 公报库

### A1. fetch-on-demand（可程序化检索）

| 国家 | 名称 | 入口 | 覆盖 | 语言 | 备注 |
|---|---|---|---|---|---|
| 马来西亚 | Federal Legislation Portal（LOM，总检察长公署） | https://lom.agc.gov.my/ | 联邦主体法、修正案、附属立法 P.U.(A)/(B) | 英文/马来文 | 2011 年后立法上线；打印件非法庭认证公报 |
| 印度尼西亚 | JDIHN 国家法律文献与信息网络（BPHN） | https://dev-jdihn.bphn.go.id/ | UU 法律、PP 政府条例、Perpres 总统条例、部长条例 | 印尼文 | 当前为 dev- 预览子域，写入前核验正式域 |
| 菲律宾 | The LawPhil Project | https://www.lawphil.net/statutes/repacts/repacts.html | Republic Acts、IRR、法典、判例索引 | 英文 | 第三方；效力回官方公报核验 |
| 缅甸 | Myanmar Law Library | https://myanmar-law-library.org/law-library/laws-and-regulations/ | 各时期法律、规则、命令、判例、国际文书 | 英文/缅文 | 第三方汇编，交叉核验与历史法补全 |
| 文莱 | Attorney General's Chambers – Laws of Brunei | https://www.agc.gov.bn/ | 成文法（Chapter）、附属立法（S/R）、政府公报 Part II | 英文/马来文 | 法律在 /documents/ 子页，公报按年归档 |
| 东帝汶 | Jornal da República（司法部官报） | https://www.mj.gov.tl/jornal/ | 国会法律（Leis, node/12）、政府法令（Decretos-Leis, node/13） | 葡萄牙文 | 英文译本为 UNMIT 遗留、无官方效力 |
| 东帝汶/葡语区 | Legis-PALOP+TL 法律数据库 | https://legis-palop.org/ | PALOP 六国 + 东帝汶现行规范、判例、学说 | 葡萄牙文 | 跨葡语法系对照 |
| 越南 | 外交部国际条约数据库 | https://treaty.mofa.gov.vn/ | 双边/多边条约，按条约名、缔约方、签署日期检索 | 越南文/英文 | 条约层官方源 |
| 新加坡 | Singapore Law Watch（SLS 维护） | https://www.singaporelawwatch.sg/ | 法规、判例摘要、法律评论与立法动态 | 英文 | 成文法效力以 SSO 为准 |
| 新加坡 | ACRA 会计与企业管理局 | https://www.acra.gov.sg/ | 公司实体、注册信息、监管公开备案 | 英文 | 实体与监管口径，非成文法全文 |
| 印度尼西亚 | BKPM 投资协调委员会 | https://www.bkpm.go.id/ | 外资准入、负面清单、投资许可流程、优惠政策 | 印尼文/英文 | 政策层；法规条文回 JDIHN 核验 |
| 菲律宾 | Chan Robles Virtual Law Library | https://chanrobles.com/ | 菲律宾成文法、法典、规则老牌免费库 | 英文 | 含边缘 CF/login 特征，法条页可解析 |
| 跨境私法 | HCCH 海牙国际私法会议 | https://www.hcch.net/ | 跨境送达、取证、判决承认等公约全文、成员国与生效状态 | 英文/法文 | 多边公约与批准状态表 |
| 比较法 | Foreign Law Guide（NYU） | https://foreignlawguide.com/ | 各国法律体系、法源、在线资源目录 | 英文 | 指南目录，定位一手源 |
| 宪法比较 | Constitute Project | https://www.constituteproject.org/ | 各国宪法文本与比较条款 | 英文 | 宪法层核验 |
| 研究指南 | NYU Law Globalex | https://www.nyulawglobal.org/globalex/ | 各国法律体系与在线资源长篇指南 | 英文 | 背景线索，不直接援引为法规依据 |
| 知识产权 | WIPO Lex | https://www.wipo.int/wipolex/ | 各国 IP 法律、条约、双边协定、判例 | 多语言 | IP 领域定点补全首选 |
| 中文涉外 | 商务部全球法规网 | https://policy.mofcom.gov.cn/law/index.shtml | 国际条约与境外法规查询 | 中文 | robots 仅放行 Baiduspider，禁抓 /template、/css；低频定点读取 |

### A1 补充 · 中国侧法域（跨境问题必查，与东道国侧同等覆盖）

**触发条件**：只要问题涉及中国公民/企业跨境（劳务外派、出入境、婚姻、被扣/遣返、领事保护），本组为**必查**，与东道国侧法域并列，不得只查一侧。

| 来源 | 入口 | 适用问题与说明 |
|---|---|---|
| 《出境入境管理法》三非处罚与容留责任 | 国家移民管理局 https://www.nia.gov.cn/ ；全国人大网法律库 | 非法入境/非法居留/非法就业的处罚、容留/介绍非法就业者责任；跨境被扣、遣返案件中国侧依据 |
| 《对外劳务合作管理条例》 | 商务部合作司 https://hzs.mofcom.gov.cn/zcfb/dwlwhz/ | 外派劳务企业资质、出境手续协助办理、居留与工作许可协助、意外险、书面劳务合作合同；个人赴境外务工中国侧核心依据 |
| 商务部《出国务工指南》 | https://hzfimage.mofcom.gov.cn/attach/202510/20251029163602328.doc | 国内手续（护照/务工签证/出境证明/培训证/健康证）、外派企业名录查询、持旅游商务签务工的风险提示 |
| 中国领事服务网（外交部） | https://cs.mfa.gov.cn/ | 领事前提醒、安全等级、涉外案件领事保护与协助；跨境问题必备 |
| 中国驻东道国使馆/总领馆 | 按国别查 https://cs.mfa.gov.cn/ 国别页 | 领事提醒、证件与认证指引、在驻在国公民求助；经商处见 https://vn.mofcom.gov.cn/ 等国别站 |
| 《婚姻登记条例》涉外婚姻登记 | 民政部 https://www.mca.gov.cn/ ；中国领事服务网 | 涉外婚姻的中国侧登记要件，与东道国侧婚姻法律对应 |
| 商务部 · 对外投资合作国别（地区）指南 | https://www.mofcom.gov.cn/ | 各国别指南，投资环境概览。 |
| 中国国际贸易促进委员会 | https://www.ccpit.org/ | 出海合规指引、国别法律风险。 |
| 司法部 / 法通网 | https://www.moj.gov.cn/ ；https://lexcom.12348.gov.cn | 涉外法治政策背景；法通网需交互跳转，尝试一次即可切换 |

**检索要点**：中国侧来源按"法律（全国人大）> 行政法规（国务院/商务部条例）> 部门规章与规范性文件 > 官方指南/提醒"取用；涉人身自由的紧急操作事实（出境暂缓解除、拘留通知、领事探视）按 `version-log.md` 强制清单核对，不得因"未核实"从正文剔除。

### A2. browse-only（浏览器按需读取，含 SPA / WAF / 待复测）

| 国家/层级 | 名称 | 入口 | 覆盖 | 语言 | 现状与接入方式 |
|---|---|---|---|---|---|
| 新加坡 | Singapore Statutes Online（AGC） | https://sso.agc.gov.sg/Index | 现行法、历史版本、修订版、附属立法 | 英文 | 需带会话/站内专用搜索；浏览器渲染 |
| 东盟区域 | ASEAN Legal Instruments Database | https://asean.org/legal-instruments/search-legal-instruments/ | 成员国间及与外部方协定、议定书、MOU，按三大支柱分类 | 英文 | 307 跳转需跟随 cookie/地区会话 |
| 泰国 | 中央法律数据库 law.go.th | https://www.law.go.th/Laws | 国家级法律聚合与更新记录 | 泰文 | 含验证特征，过会话后取结果 |
| 柬埔寨 | 司法部法律与法规库 | https://www.moj.gov.kh/en/law-regular/ | 法律、sub-decree、决定，高棉/英文 PDF | 高棉文/英文 | SPA，需定位后端 API |
| 柬埔寨 | 宪法委员会电子法律图书馆 | https://ccc.gov.kh/ccc/library.php | 宪法、宪法性法律、宪法委员会裁决 | 高棉文 | SPA，需解析 API |
| 国际环境 | ECOLEX | https://www.ecolex.org/ | 环境法、自然资源、水、食品农业法规 | 英文/法文 | JS 跳转，跟随会话后解析 |
| 中文涉外 | 西政"一带一路"法律库 | https://barlc.swupl.edu.cn/ | 东盟十国法规、判例、条约 | 中文/英文 | Vue SPA，需分析 XHR 数据接口 |
| 多边条约 | UN Treaty Collection | https://treaties.un.org/ | 多边条约原文、签署/批准/保留状态 | 多语言 | JS 会话；有公开数据接口可改造 |
| 统一私法 | UNIDROIT | https://www.unidroit.org/ | 国际商事公约、示范法、PICC 等 | 英文/法文 | 边缘挑战与跳转，浏览器渲染 |
| 区域协定 | 中国自由贸易区服务网 | http://fta.mofcom.gov.cn/ | RCEP、ACFTA 及升级议定书、CPTPP 文本、降税表、原产地规则 | 中文 | 低频定点读取；中文文本以商务部为准 |
| 资源目录 | Cornell LII · World Legal Materials from Asia | https://www.law.cornell.edu/world/asia | 按国别聚合政府、议会、法院、法规库链接 | 英文 | 待复测；先作人工导航源 |
| 泰国 | BOI 投资促进委员会 | https://www.boi.go.th/ | 投资优惠与行业准入政策 | 泰文/英文 | SPA 壳，需解析 API |
| 新加坡 | EDB 经济发展局 | https://www.edb.gov.sg/ | 外资政策与行业导向 | 英文 | 202 需会话 |
| 马来西亚 | 判例 ejudgment | https://ejudgment.kehakiman.gov.my/portal/ | 2007 年以来判决书 | 英文/马来文 | 503 待复测 |
| 泰国 | 国会图书馆 · 东盟法律库 | https://asean-law.senate.go.th/ | 泰国 + 东盟成员国法律汇总 | 泰文/英文 | 000 待复测，可达则为高价值跨国别源 |
| 印度尼西亚 | JDIH 法律与人权部分站 | https://jdih.kemenkumham.go.id/ | 部级法规与立法信息 | 印尼文 | 000 待复测；主库用 JDIHN |
| 越南 | thuvienphapluat.vn | https://thuvienphapluat.vn/ | 越南常用非官方法规检索，更新快 | 越南文/英文 | CF 拦截，浏览器交叉核验；效力回 VBPL |
| 印度尼西亚 | BPK Database Peraturan | https://peraturan.bpk.go.id/ | 中央法规、部委/机构法规，按类型/主题/年份分类 | 印尼文 | 403，浏览器读取 |
| 泰国 | 皇家公报 Ratchakitcha | https://ratchakitcha.soc.go.th/ | 法律生效最终依据，A 立法/判决等四类 | 泰文 | 403 + challenge，浏览器读取 |
| 老挝 | 老挝官方公报 | https://laoofficialgazette.gov.la/ | 国家/省/首都层级现行与原始立法 PDF | 老挝文 | 境外 000 待复测；官方文本仅老挝文 |
| 越南 | VBPL 国家法律库 | https://vbpl.vn/ | 越南法规效力核验首选 | 越南文 | 503 待复测 |
| 越南 | 政府电子门户 | shturl.cc/udyjaLZNU1DtSvh7T | 政府法令（Nghị định）、总理决定 | 越南文 | 403，浏览器读取；直接入口另有 https://vanban.chinhphu.vn/ |
| 缅甸 | MLIS 官方法律信息系统 | https://mlis.gov.mm/ | 联邦法、省/邦法、自治地区法 | 缅文 | 503 + 地区访问限制 |
| 缅甸 | 联邦最高法院 | https://www.unionsupremecourt.gov.mm/ | 判决书、案件公告 | 缅文/英文 | 000 待复测 |
| 菲律宾 | 最高法院 | https://sc.judiciary.gov.ph/ | 判决书、G.R. 编号检索 | 英文 | 503 待复测；判例线索先走 LawPhil |
| 菲律宾 | Official Gazette | https://www.officialgazette.gov.ph/ | 国会法案、行政命令、公告、判决摘要 | 英文 | 域名可达性待核验；效力最终依据 |
| 文莱 | BEDB 投资局 | https://www.bedb.gov.bn/ | 投资环境与行业准入指引 | 英文/马来文 | 含 challenge/blocked，浏览器访问 |
| 中文涉外 | 法通网（司法部） | https://lexcom.12348.gov.cn | 涉外法规、域外法律中文译本、国别指南、典型案例 | 中文 | 加速乐 JS 会话，浏览器读取 |
| 中文涉外 | 中国—东盟法律法规数据库（广西司法厅） | https://falvshujuku.com/ | 东盟十国及东帝汶法律，民商事为主 | 中文 | SafeLine WAF 挑战，浏览器读取 |
| 中文涉外 | 最高法国际商事法庭 · 域外法查明 | https://cicc.court.gov.cn/ | 域外法查明、涉外案例、法律资源 | 中文 | CWAP WAF cookie 挑战，浏览器读取 |
| 中文涉外 | 广州域外法查明通 | https://ywfcmt.gzcourt.gov.cn/gd-fa/index | 域外法查明案例、涉外裁判文书、法规检索 | 中文 | 浏览器读取 |
| 中文涉外 | 前海法治地图 | http://qhsk.sz.gov.cn/qhbr/index | 69 国/地区法治地图与重点领域条文/案例/条约中文整理 | 中文 | 浏览器读取 |
| 中文涉外 | 厦门域外刑事法律查明平台 | https://www.ywxscm.com | 70 国别数据库、150 余部法律，偏刑事 | 中文 | 浏览器读取 |

### A3. 区域/多边协定补充（browse-only 为主）

| 名称 | 入口 | 覆盖 | 备注 |
|---|---|---|---|
| RCEP 秘书处 | https://rcepsec.org/ | 协定正文、附件、原产地规则、负面清单 | 中文文本以商务部发布为准 |
| WTO Legal Texts / RTA 数据库 | https://www.wto.org/ | GATT/GATS/TRIPS 及区域贸易协定文本 | 协定核验 |
| 国家税务总局 · 税收协定 | https://www.chinatax.gov.cn/ | 避免双重征税协定、议定书与解读 | DTA 中文官方源 |
| CPTPP 官方文本 | https://www.cptpp.org/ | 全面与进步跨太平洋伙伴关系协定 | 越南为成员 |
| UNCTAD Investment Policy Hub | https://investmentpolicy.unctad.org/ | 外商投资政策、BIT、ISDS 文本 | 403 challenge，浏览器检索 |
| ILO NATLEX | https://natlex.ilo.org/ | 劳动/就业/社保法规 | 403 challenge，浏览器检索 |
| FAOLEX | https://faolex.fao.org/ | 食品农业、自然资源法规 | 403 challenge，浏览器检索 |
| ADB Law and Policy Database | https://lpr.adb.org/law-and-policy-database | 亚太国别成文法、法院规则，带主题标签与摘要 | 验证码挑战，浏览器读取 |
| Global-Regulation.com | https://www.global-regulation.com/ | 多国法规英文译本 | 503 待复测，交叉参考 |
| DLA Piper Data Protection Laws of the World | https://www.dlapiperdataprotection.com/ | 国别数据保护法交互概览地图 | 免费地图 + 订阅引导；数据法速查 |

---

## B. 法律法规集成 / 聚合平台

### B1. fetch-on-demand（已并入 A1：LawPhil、Chan Robles、WIPO Lex、Foreign Law Guide、Constitute Project、Globalex）

上述平台在 A1 中按国别/专题列出，检索时直接在 A1 取用，不重复计入 B 组。

### B2. browse-only（免费阅读，CF/登录/边缘拦截）

| 平台 | 入口 | 覆盖 | 接入方式 |
|---|---|---|---|
| AsianLII | http://www.asianlii.org/ | 东盟多国（除缅甸）法规、判例、法学期刊、改革报告 | 403 Cloudflare；浏览器人工检索，线索回官方源 |
| CommonLII | https://www.commonlii.org/ | 新、马、文莱等普通法辖区判例与法规 | 403 CF；browse-only |
| Lexology | shturl.cc/5zBpJIHHIWLhMpk | 全球律所 client alert 聚合，可按国家/主题 | 403 CF；alert 线索回律所官网取全文；直接入口另有 https://www.lexology.com/ |
| Mondaq | https://www.mondaq.com/ | 跨境法律/税务/劳动合规文章聚合 | 待复测 |
| JD Supra | https://www.jdsupra.com/ | 律所洞察文章聚合 | 403；browse-only |
| ICLG | https://iclg.com/ | 180+ 辖区、59 领域国别比较指南 | 登录看全文；指南框架作检索目录 |
| Chambers Practice Guides | https://practiceguides.chambers.com/ | 按国别/主题执业指南 | 边缘拦截 + 登录；浏览器读取 |
| Legal500 Country Guides | https://www.legal500.com/ | 国别法律指南与律所排名 | 路径改版待复测 |
| Lex Mundi | https://www.lexmundi.com/ | 独立律所联盟国别成员目录 | 登录/跳转；定位当地所 |
| Asian Legal Business (ALB) | https://www.asianlegalbusiness.com/ | 亚洲律所排名与法律新闻 | 000 待复测 |
| LawBusinessAsia | https://www.lawbusinessasia.com/ | 亚洲法律商业新闻与排名 | 000 待复测 |

### B3. account-required（付费/机构订阅，仅记录入口，不取全文）

| 平台 | 入口 | 覆盖 |
|---|---|---|
| 北大法宝 | https://www.pkulaw.com/ | 中国法为主，部分涉外/域外法译本 |
| 威科先行 | https://law.wkinfo.com.cn/ | 中外法规、案例、合规库 |
| Lexis+（LexisNexis） | https://www.lexisnexis.com/ | 跨国判例、法规、二级文献 |
| Westlaw（Thomson Reuters） | https://www.westlaw.com/ | 跨国判例与法规 |
| Kluwer Arbitration | https://www.kluwerarbitration.com/ | 仲裁裁决、规则、著作 |
| IBFD | https://www.ibfd.org/ | 跨境税收协定与各国税制 |
| HeinOnline | 机构入口检索 | 判例、条约、历史法律文献 |
| Kluwer Law Online | 机构入口检索 | 国际法/比较法著作与条约 |
| Oxford Constitutional Law | 机构入口检索 | 宪法比较与文献 |
| LawNet（新加坡） | 机构入口检索 | 新加坡法规、判例、二级文献 |
| Sweet & Maxwell / CLJ（马来西亚） | 机构入口检索 | 马来西亚判例与法规 |

---

## C. 律所网站（source_type: firm；官网洞察/新闻页低频取标题、摘要、链接，全文回官网或浏览器读取）

### C0. 实战有效来源（优先，2026-12 实测）

> 越南劳动/税务/外籍用工的**细节**问题，Chambers/ICLG 等综合指南覆盖较薄、更新偏慢；优先用四大会计师事务所 Tax Alert 与本地所文章，它们对法令条号、生效日、材料清单的覆盖最快最细。

| 来源 | 入口 | 说明 |
|---|---|---|
| EY Vietnam Tax Alert | https://www.ey.com/en_vn/technical/tax | **实战首选**。外籍用工/税务新法令快速解读 PDF，含条号与生效日；实测 393/2026/NĐ-CP 解读质量最高。 |
| PwC Vietnam / Deloitte Vietnam | https://www.pwc.com/vn/en/publications.html ；https://www2.deloitte.com/vn/en.html | 税务/劳动法更新快，Tax & Legal Alert 常含材料清单与过渡安排。 |
| Viet An Law | https://vietanlaw.com/ | 越南本地所，出入境、税务、外籍用工解读细，更新及时。 |
| Dedica Law | https://www.dedica-law.com/zh/ | 越南本地所中文站，刑事/临时拘押/婚姻家事实务（涉人身自由问题首选二手源）。 |
| Vietnam Briefing | https://www.vietnam-briefing.com/news/ | 越英双语实务资讯，政策变动跟踪快。 |
| LuatVietnam 英文版法律动态 | https://english.luatvietnam.vn/legal-news/ | 法令逐条变化解读（如 393/2026 六大变化），条文级、时效强。 |

### C1. 东盟本地与区域法律网络

| 律所/网络 | 覆盖法域 | 官网 |
|---|---|---|
| Rajah & Tann Asia | 新、马（Christopher & Lee Ong）、印尼（Assegaf Hamzah & Partners）、泰、越（LCT Lawyers）、老、菲（C&G Law） | https://www.rajahtannasia.com/ |
| DFDL | 柬、老、泰、越、缅等湄公河域，法律 + 税务 | https://www.dfdl.com/ |
| Tilleke & Gibbins | 泰、老、柬、越、缅，IP/并购/劳动 | https://www.tilleke.com/ |

### C2. 各国头部本地所（按国别定位规则与本地口径）

| 国家 | 代表律所 | 官网/定位方式 |
|---|---|---|
| 新加坡 | WongPartnership | https://www.wongpartnership.com/ |
| 新加坡 | Allen & Gledhill | https://www.allen-gledhill.com/（000 待复测） |
| 印度尼西亚 | HHP Law Firm | https://www.hhp.co.id/en（503 临时） |
| 印度尼西亚 | ASCO Law、Assegaf Hamzah & Partners、Ginting & Reksodiputro (A&O) | 经 Rajah/A&O/Lex Mundi 目录定位 |
| 马来西亚 | Christopher & Lee Ong（Rajah 成员）、Skrine、Zaid Ibrahim | 经 Lex Mundi/Chambers 目录定位 |
| 菲律宾 | C&G Law（Gatmaytan Yap）、SyCip Salazar、RGV Law、DFNN | 经 Legal500/Lex Mundi 目录定位 |
| 越南 | VILAF | https://www.vilaf.com/（403 CF，浏览器读取） |
| 越南 | Rajah & Tann LCT、Indochine Counsel、YKVN、Frasers Law Company | 经网络目录定位 |
| 泰国 | Rajah & Tann (Thailand)、Baker McKenzie Bangkok、Tilleke | 官网/区域网络定位 |
| 柬埔寨/老挝/缅甸 | DFDL、Tilleke 及本地所 | 经上述区域网络定位 |

### C3. 国际所东盟办公室（跨境交易与合规洞察）

Baker McKenzie https://www.bakermckenzie.com/ ；A&O Shearman；Clifford Chance；Linklaters；Herbert Smith Freehills；Norton Rose Fulbright；Ashurst；DLA Piper；CMS；Allen & Overy；White & Case；Morrison Foerster。
（官网 Newsroom/Insights 按国家与主题过滤；取 alert 标题与链接后回官网读全文。）

### C4. 中国出海所（中文实务口径，贴合中资企业问题）

金杜、中伦、汉盛、德恒、高朋、锦天城、大成、盈科（东盟九国网络）https://www.yingkelawyer.com/ 、环球 https://www.glo.com.cn/ 、观韬中茂、国浩、万慧达、钦实（东盟跨境并购贸易）https://johnnycui.com/ 、广西维冠。
（官网文章多为静态 HTML，可低频检索；同题内容常同步发公众号，两轨互证。）

---

## D. 微信公众号渠道（source_type: wechat；access: wechat-search）

### 落地方式

1. 主轨：内置检索拼 `site:mp.weixin.qq.com` + 国别/领域关键词，取标题、公众号名、日期、摘要链接。
2. 补充轨：多引擎 weixin 脚本 / 搜狗微信；遇验证码、403、0 条立即停，回主轨。
3. 全文兜底：同题文章常在律所/机构官网发布，拿到标题后回官网取全文。
4. 公众号内容统一标 [公众号评论]，只作实务口径与最新动态，不作为强相关法规依据；不抓取历史消息列表。

**主轨道 + 三条补充通道**：`site:mp.weixin.qq.com` 内置检索（轨道一，实测最稳定）为必用主轨道。补充通道按可用性排序：

1. **ima 卡片解析（✅ 可用，优先）**：轨道一命中 `ima.qq.com/wiki/?shareId=...` 的 wechatarticle 卡片时，用 `python scripts/ima_wechat.py "<卡片URL>" --text` 调 ima 公开接口 `get_share_info`，直接还原 mp.weixin.qq.com 原文链接 + 标题 + 公众号名 + 日期 + AI 摘要（一次可拿一个知识库里的多篇）。
2. `search_wechat.py`（❌ 常遇验证码/0 条，stderr 输出诊断）。
3. `weixin` 引擎 / Bing `site:` 兜底（❌ 脚本引擎忽略 `site:` 语法，Bing 兜底常 `engines_ok: []`）。

后两条失败属常态，**不代表"没有公众号文章"**，不得写成"未检索到"。任一补充环失败即换下一条。

### 账号类型与检索方向（不固化历史消息抓取）

| 类型 | 代表账号/方向 | 检索词模板（site:mp.weixin.qq.com） |
|---|---|---|
| 涉外律所号 | 金杜研究院、中伦视界、汉盛、德恒、高朋、锦天城、大成、盈科、环球、观韬中茂、海问、方达、国浩、万慧达、植德、德和衡、钦实、广西维冠 | `site:mp.weixin.qq.com 越南 投资准入 合规` |
| 跨境投资/合规智库 | 走出去智库（CGGT）、中国贸促会 CCPIT、出海观察类、白鲸出海、36氪出海、亿邦动力、合规网 | `site:mp.weixin.qq.com 东盟 数据合规 个人信息保护` |
| 商会/官方背景 | 越南中国商会、泰国中国企业总商会、马来西亚中国总商会、印尼中国商会总会、中国—东盟博览会、各地商务局/司法厅普法号、驻东道国使馆经商处 | `site:mp.weixin.qq.com 泰国 BOI 优惠政策 2026` |
| 国别垂直民间号 | 按"国别 + 法律/投资/财税/用工"在微信内动态检索补充，账号易更替，不固化进配置 | `site:mp.weixin.qq.com 印尼 负面清单 外资` |

每条结果必须写 1–3 句内容概述 + 公众号名 + 发布日期 + 链接。

---

## E. 检索执行优先级（写入工作流参考）

1. A1 官方静态库 → 定点核验条文、文号、生效日期与现行状态。
2. A2 浏览器可访问官方/SPA/WAF 源 → 补全实施细则、部委通知、公报版本。
3. A3 协定库 → 原产地、关税、投资准入、国民待遇、税收协定维度。
4. B 集成/聚合平台 → 比较法视角、指南框架与线索定位。
5. C 律所网站 → 实务口径、最新政策点评与案例解读。
6. D 公众号 → 最新动态与实务观点，仅作补充，结论中与官方法规分开表述。
7. B3 付费库 → 仅在具备机构账号时使用；无账号记录需求，不绕过订阅墙。

## 检索执行提示

- 每组先用法言法语/当地语言关键词，再用英文、中文各补一轮；默认每组 2–4 轮，以结果质量达标为停止条件。
- 0 命中时按序放宽：去掉最窄限定词 → 换法定/裁判表述 → 放宽地域/时间 → 换检索角度。
- 从权威来源得到文号/法规全称后，回到 A 组数据库取原文核验。
- 检索结果随手记录（标题、来源类型、链接、日期、要点），避免只留在上下文里导致来源丢失。
