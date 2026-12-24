# 高频法规版本台账（Version Log）

用途：**每条命中法规都必须先查本表**（命中即查，不限于出现信号词时），比对生效日与效力状态，再决定是否引用。
本台账记录的是**已通过检索核验的版本信息**，每条附核验来源；未核实的条目标 `[待核实]`，不得当作定论。
最后核验：2026-12-08。发现新版本时在本表更新并标注核验日期。

**覆盖边界**：本台账目前以**越南**高频法规为主；其余东盟九国 + 东帝汶按下方"多国动态台账"机制逐次补录。台账无记录**不表示无该法规**，只表示该国尚未检索过该条——必须按文号做定向检索（优先该国官方法报/官方库，见 `source-directory.md` A 组），核验现行版本后引用，并在结论中标注"需当地律师核验"。

## 多国动态台账（东盟其余九国 + 东帝汶）

对越南以外国家，采用"检索即建档、越用越厚"的动态机制，不预先虚构文号：

1. **命中即查**：检索命中任何该国法规（文号/名称/生效日），先按该国官方库核验现行版本——入口见 `country-profiles.md` 国别表与 `source-directory.md` A 组。
2. **核验后补录**：确认文号、发布机关、生效日、效力状态后，在下方按国别追加一行，附核验来源与 `[核验 YYYY-MM-DD]`。同一法规再命中时直接复用，超 30 天重检。
3. **信号词按本地语言**：各国修法信号词不同（如印尼 `menggantikan`/`berlaku`、泰 `แทนที่`/`มีผลบังคับใช้`、马来 `menggantikan`/`berkuat kuasa`），命中即触发版本核验；越南语/英文信号词表见下文，其余语言见 `country-profiles.md` 各国关键词。
4. **不虚构**：未经官方库核验的文号一律标 `[待核实]`，不得写入动态台账当定论。

| 国家 | 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|---|
| （首次检索后按国别追加） | | | | | | |


**台账使用规则（强制）**：
1. **回查触发**：检索命中任何法规（含文号、法规全称、生效日），或出现「取代/修订/废止/生效/过渡」信号词，必须打开本表逐条对照，确认引用的是现行版本。
2. **台账未收录**：按文号做一次定向检索（优先官方英文译本 en.baochinhphu.vn / english.luatvietnam.vn），确认现行版本后**把新条目补进本表**，附核验来源与核验日期。
3. **核验日期展示**：每条法规的"核验来源"列末尾附 `[核验 YYYY-MM-DD]`；引用时若该日期距当前超过 30 天，须重新检索确认，不得凭旧台账断言"现行有效"。
4. **版本变化留痕**：发现新法取代旧法时，旧条目保留并标注失效日，新条目标注取代关系与生效日，两者并存以便回溯。
5. **后台执行**：上述核对与更新均为内部动作，不写入交付物；交付物只呈现核验后的现行版本结论。

## 🚨 涉人身自由案件 · 强制核对清单（优先于一切其他查询）

用户问题涉及**拘留、逮捕、临时拘押、出境被拦、跨境婚姻、领事探视、刑事调查**时，第 1 步必须先逐条核对下表并写明核对结果；这些法规直接影响当事人的人身自由，不得以"核心结论零待核实"为由剔除。

| 必查项 | 文号/依据 | 核对要点 | 台账位置 |
|---|---|---|---|
| 公民出入境法 | 49/2019/QH14 | 出境条件(33)、拒绝出境书面记录(35)、暂缓出境9类(36)、决定权(37)、通知本人(39) | 本文件"出入境与刑事"节 |
| 刑事诉讼法 | 100/2015/QH13 | 临时拘押(tạm giữ)时限、家属通知、律师介入时限 | 本文件"出入境与刑事"节 |
| 临时拘押法（新） | **128/2025/QH15**（2026-07-01 生效，取代 94/2015） | 2026-07-01 后拘押一律适用新法，旧 94/2015 已失效 | 本文件"出入境与刑事"节 |
| 刑法相关罪名 | 100/2015/QH13 第348条（组织非法出境）、第149/150条（拐卖人口） | 牟利/人数/金额等定罪要件 | 本文件"出入境与刑事"节 |
| 婚姻与家庭法 | 52/2014/QH13 | 越南婚龄男20女18、禁假结婚/强迫/欺诈 | 本文件"婚姻与家事"节 |
| 中越领事条约 | 第38、39条 | 拘留通知、领事探视、安排律师、旁听权（条约权利，非恩惠） | 不在本台账，查 `source-directory.md` D 组 |

**核对动作**：打开本文件 → 逐条对照上表 → 内部记录版本变化（结果不写入交付物，也不写入面向用户的诊断表）→ 再进入检索。**未做这一步不得声称完成深度档流程**。

> 注：涉人身自由的法规版本变化极快（如临时拘押法 2026-07-01 刚换法），本表只列文号与核对要点，**不保证文号此刻仍现行**；必须回到官方公报/英文官方译本核实效力状态，并在法规身份证里写明核验来源。

## 越南 · 投资与公司

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 投资法 2020 | 61/2020/QH14 | 2021-01-01 | 被 143/2025/QH15 取代（2026-03-01 起） | 已失效（过渡条款除外） | Law 143/2025/QH14 Art.51：http://en.baochinhphu.vn/viet-nams-law-on-investment-2025-111260731145214387.htm [核验 2026-12-08] |
| 投资法 2025 | 143/2025/QH15 | 2026-03-01（第7条及附录IV 2026-07-01） | 取代 61/2020/QH14 | 现行有效 | 同上 [核验 2026-12-08] |
| 投资法实施细则 | 96/2026/NĐ-CP | 2026-03-31 | 取代 31/2021、19/2025、239/2025 | 现行有效 | https://investvietnam.co/intelligence/investment-law-2025-what-changed [核验 2026-12-08] |
| 企业法 2020 | 59/2020/QH14 | 2021-01-01 | 经 76/2025/QH15 修订（2025-07-01） | 现行有效（修订版） | https://assets.kpmg.com/content/dam/kpmgsites/vn/pdf/2025/07/new-law-on-enterprise-en.pdf [核验 2026-12-08] |
| 企业登记与受益所有人 | 168/2025/NĐ-CP | 2025-07-01 | 配套企业法 2025 修订 | 现行有效 | 同上 [核验 2026-12-08] |

## 越南 · 劳动与外籍用工

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 劳动法典 | 45/2019/QH14 | 2021-01-01 | — | 现行有效（2026 未出新法典，仅配套细化） | https://mp.weixin.qq.com/s?__biz=MzcwMDM5OTAxNg==&mid=2247483852&idx=2&sn=63e34663a3bc7f46d6f95c4262e44bff [核验 2026-12-08] |
| 劳动条件与劳动关系细则 | 145/2020/NĐ-CP | 2021-01-01 | 经 35/2022 部分修订 | 现行有效 | https://www.guantao.com/page3965 [核验 2026-12-08] |
| 地区最低工资 | 293/2025/NĐ-CP | 2026-01-01 | 取代 74/2024/NĐ-CP；一区 5,310,000 VND/月 | 现行有效 | https://premiatncresources.com/zh-CN?p=11921 [核验 2026-12-08] |
| 外籍劳工（旧） | 152/2020/NĐ-CP → 70/2023 → 219/2025/NĐ-CP | 219/2025 自 2025-08-07 | 被 393/2026/NĐ-CP 取代 | 已失效（2026-12-05 起） | https://en.baochinhphu.vn/new-policies-to-take-effect-in-december-2026-111261130151742614.htm [核验 2026-12-08] |
| 外籍劳工（现行） | 393/2026/NĐ-CP | 2026-12-05 | 取代 219/2025/NĐ-CP；12-05 前已发许可继续有效至到期 | 现行有效 | 同上；免许可18类原文 https://en.baochinhphu.vn/cases-in-which-foreign-workers-are-not-subject-to-work-permit-requirements-111261022085318854.htm [核验 2026-12-08] |
| 电子劳动合同 | 337/2025/NĐ-CP + 08/2026/TT-BNV | 2026-01-01 / 2026-07-01 | — | 现行有效 | https://eorvietnam.co/vietnam-employer-compliance-2026-changes [核验 2026-12-08] |
| 劳动行政处罚 | 283/2026/NĐ-CP | 2026-09-10 | 取代 12/2022/NĐ-CP | 现行有效 | https://mp.weixin.qq.com/s?__biz=MzcwMDM5OTAxNg==&mid=2247483852&idx=2&sn=63e34663a3bc7f46d6f95c4262e44bff [核验 2026-12-08] |

## 越南 · 出入境与刑事（涉人身自由）

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 公民出入境法 | 49/2019/QH14 | 2020-07-01 | — | 现行有效 | https://english.luatvietnam.vn/aw-no-49-2019-qh14-dated-november-22-2019-of-the-national-assembly-on-the-exit-entry-of-vietnamese-citizens-179056-Doc1.html [核验 2026-12-08] |
| 出境禁令门槛（税务） | 49/2025/NĐ-CP | 2025 | — | 现行有效 | https://vietanlaw.com/?p=11712 [核验 2026-12-08] |
| 刑法典 | 100/2015/QH13（2017修订合并本 135/VBHN-VPQH） | 2016-01-01 | 2017 修订 | 现行有效 | 第348条 https://www.vplsdms.vn/en/the-crime-of-organizing-or-brokering-for-other-persons-to-illegally-exit-vietnam [核验 2026-12-08] |
| 刑事诉讼法 | 100/2015/QH13（经 **99/2025/QH15** 2025-06-27 修订第75条） | 2016-01-01 | 经 99/2025/QH15 修订 | 现行有效（修订版） | https://www.vplsdms.vn/en/selection-of-defense-counsel-in-vietnam ；https://www.dedica-law.com/zh/articles/thu-tuc-dang-ky-bao-chua-cho-nguoi-nha-dang-bi-tam-giu-tai-viet-nam-mat-bao-nhieu-ngay-de-duoc-chap-thuan [核验 2026-12-08] |
| 临时拘押法（旧） | 94/2015/QH13 | 2016-07-01 | 2026-07-01 被 128/2025/QH15 取代 | 已失效 | https://www.vietlawonline.com/en/linked-vbpl73394.html [核验 2026-12-08] |
| **临时拘押/羁押执行法（新）** | **128/2025/QH15**（2025-12-10通过）；配套 213/2026/NĐ-CP、57/2026/TT-BCA、58/2026/TT-BCA | **2026-07-01** | 取代 94/2015；213/2026 取代 120/2017 | 现行有效 | https://www.dedica-law.com/zh/articles/diem-moi-cho-nguoi-nuoc-ngoai-tai-viet-nam-ve-luat-thi-hanh-tam-giu-tam-giam [核验 2026-12-08] |

## 越南 · 道路交通与酒驾（含外国人出入境后果）

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 道路交通秩序与安全法 | 36/2024/QH15 | 2025-01-01（第10条第3款 2026-01-01） | 取代并修订 23/2008/QH12 部分条款 | 现行有效 | 英译官方文本 PDF https://static3.luatvietnam.vn/uploaded/vietlawfile/2024/12/36_2024_qh15_ttx_051224100909.pdf [核验 2026-12-24] |
| 道路交通行政处罚与驾照扣分议定 | 168/2024/NĐ-CP | 2025-01-01（部分条款 2026-01-01） | 取代 100/2019/NĐ-CP 道路交通处罚条款；经 238/2026/NĐ-CP 修订（酒驾三档未改） | 现行有效 | https://english.luatvietnam.vn/an-ninh-trat-tu/decree-168-2024-nd-cp-penalties-for-violations-related-to-road-traffic-order-and-safety-382883-d1.html ；https://news.laodong.vn/thoi-su/bo-cong-an-neu-cac-muc-xu-phat-vi-pham-nong-do-con-1456018.ldo [核验 2026-12-24] |
| 168/2024 修订议定 | 238/2026/NĐ-CP | 2026-08-15 | 修订 168/2024 若干条款（儿童安全装置、车牌、客运等，未改酒驾三档） | 现行有效 | https://congdongdoanhnghiep.vn/zh/van-ban-phap-luat/nghi-dinh-238-2026-nd-cp [核验 2026-12-24] |
| 100/2019 全面废止依据 | 81/2026/NĐ-CP | 2026-05-15 | 全面废止 100/2019/NĐ-CP（铁路处罚法） | 现行有效 | https://en.baochinhphu.vn/evolution-of-traffic-fines-in-viet-nam-111260327164223531.htm [核验 2026-12-24] |
| 外国人行政驱逐/临时拘留议定 | 59/2026/NĐ-CP | 2026-04-01 | 取代 142/2021/NĐ-CP | 现行有效 | https://news.gov.vn/deportation-regulations-applicable-to-foreign-nationals-violating-viet-nams-laws-111260223144947503.htm [核验 2026-12-24] |
| 刑法典（交通犯罪） | 100/2015/QH13（经 12/2017/QH14 修订） | 2018-01-01 | 新刑法 2026-11-20 通过，2027-03-01 生效，届时须重核 | 现行有效（至 2027-02-28） | https://en.mps.gov.vn/article/national-assembly-passes-amended-penal-code-1795660259 ；第260条译本 https://thuvienphapluat.vn/banan/tin-tuc/in-2025-what-are-criminal-responsibilities-for-drinking-beer-and-driving-motorbikes-causing-traffic--12979.html [核验 2026-12-24] |

## 越南 · 婚姻与家事

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 婚姻与家庭法 | 52/2014/QH13 | 2015-01-01 | — | 现行有效 | https://hoptacquocte.moj.gov.vn/portal-en/tin-tuc/chi-tiet/some-regulations-on-marriage-tdb5z2d1cf.html [核验 2026-12-08] |
| 民事登记法实施细则 | 123/2015/NĐ-CP | — | — | 现行有效 | https://duyichlaw.com/Fa-lu-zhuan-lan/ket-hon-voi-nguoi-nuoc-ngoai-dieu-kien-ho-so-va-thu-tuc-dang-ky-n360.html [核验 2026-12-08] |
| 涉外婚姻登记权限下放 | 120/2025/NĐ-CP + 1833/QĐ-BTP | 2025-07-01 | 由县级下放至乡级 | 现行有效 | https://www.dedica-law.com/zh/articles/hon-nhan-giua-cong-dan-viet-nam-va-nguoi-nuoc-ngoai-quyen-nghia-vu-va-rui-ro [核验 2026-12-08] |

## 越南 · 税务与数据

| 法规 | 文号 | 生效 | 被取代/修订 | 效力状态 | 核验来源 |
|---|---|---|---|---|---|
| 企业所得税法 | 67/2025/QH15 | 2025-10-01（适用2025纳税年度） | — | 现行有效 | https://vn.mofcom.gov.cn/jmxw/art/2026/art_0bf527b87b654f36bb8969a652b5e880.html [核验 2026-12-08] |
| 增值税法 | 48/2024/QH15 | 2025-07-01 | — | 现行有效 | https://www.guantao.com/page3965 [核验 2026-12-08] |
| 个人所得税法 | 109/2025/QH15 | 2026 纳税年度 | 七档改五档 | 现行有效 | https://eorvietnam.co/vietnam-employer-compliance-2026-changes [核验 2026-12-08] |
| 个人数据保护法 | 91/2025/QH15 | 2025 | 配套 356/2025/NĐ-CP（2026-01-01） | 现行有效 | https://mp.weixin.qq.com/s?__biz=MzcwMDM5OTAxNg==&mid=2247483852&idx=2&sn=63e34663a3bc7f46d6f95c4262e44bff [核验 2026-12-08] |

## 修法信号词速查

| 越南语 | 英文 | 中文 | 处理动作 |
|---|---|---|---|
| thay thế | replaces / replacing | 取代、替代 | 查本表确认新旧版本，两者都列 |
| có hiệu lực từ | effective from | 自…起施行 | 标注生效日 |
| hết hiệu lực | ceased to have effect | 废止、失效 | 旧法标注失效日 |
| sửa đổi, bổ sung | amended and supplemented | 修订、修正 | 查修订版文号 |
| chuyển tiếp | transitional | 过渡条款 | 列明过渡适用情形 |

> 本台账为线索表，不替代官方公报。引用前仍须回到官方原文核验，并在「法规身份证」中写明核验来源。
