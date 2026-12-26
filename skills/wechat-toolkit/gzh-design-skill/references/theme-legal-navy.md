# 公众号排版组件库 —— 律政深蓝

> **使用说明**：本组件库为「律政深蓝（Legal Navy）」主题，所有组件使用**内联样式**，可直接复制粘贴到微信公众号编辑器。
>
> **用户硬规则优先（2026-12-13 修订）**：必须遵守 SKILL.md 开头「用户排版硬规则」（现行版本，条目数以该节为准）。本库**组件 2 为开篇一句话主线 + 字数阅读时长框**（无 QUOTE 引言卡）、**组件 3 已停用**（不生成"本文看点"）、**组件 7 的加粗写法已停用**（正文不加粗，改用独立成段 + 深墨色 + 浅底竖条块）、**组件 12 表格 14px 起且全文 2–3 个**、**组件 14 图片统一 100% 容器宽**、**组件 15（END）与组件 16（留言关注区）均停用**。**引用来源用通用库第四节紧凑清单（12–13px、行高 1.5、条目间距 ≤6px），其后接免责声明，两块是全文最后的内容。**
>
> **设计风格**：藏青 + 烫金 + 米白 + 1px 细线。沉稳权威的法律气质，克制的金色只在关键锚点出现。适合律所实务、合规解读、案例分析、法条释义、法律评论类文章。
>
> **公众号平台限制须知**：
> - ❌ 不支持 `<style>`/`<script>`、CSS class/id/`<div>`、`position:fixed/absolute/sticky`、`float`、`@media`/`@keyframes`、`display:grid`、`display:flex`/`inline-flex`、`gap`、`text-align:justify`、容器 `max-width:数字px`、`calc()`、`vw/vh`、`transform`、CSS 变量 `var(--x)`
> - ✅ 支持内联 `style`、`display:table`/`table-cell`、`inline-block`、`linear-gradient`、`border-radius`、`<section>/<p>/<span>/<strong>/<img>/<h3>/<table>` 等基础标签
>
> **WeChat 兼容铁律**：
> - **宽度自适应、防溢出**：容器 `width:100%;max-width:100%;margin:0;box-sizing:border-box`；图片 `width:100%;max-width:100%`；表格 `width:100%;table-layout:fixed`。不用固定最大宽、不用 `margin:0 auto`，并排一律用 `display:table`/`inline-block`，避免公众号「存在特殊排版／居中不一致／宽度差异／溢出」提示。
> - 所有装饰性空元素（分割线、END 短线、标签）**必须在内部放 `<span leaf=""><br></span>` 占位**，否则微信会剥掉样式
> - **不要把 `font-size`/`border-bottom` 打在 `<strong>` 上**，同一 `<p>` 里不混多个字号——拆成多个 `<p>`，高亮挂外层 `<span>`
> - 全文禁止下划线强调；结构化区域无内容时整块删掉，不留空 section

---

## 设计变量速查表

```
主色（藏青）：   #1E3A5F（标题 / 标签 / 竖条）
标题色（深墨）： #0F2033（章节标题 / 加粗强调专用）
正文色：         #334155
次要文字色：     #64748B
辅助文字色：     #94A3B8（说明 / 编号小字）
极细线色：       #E2E8F0（分割线 / 边框）
浅蓝底：         #F8FAFC（阅读框 / 引用块 / 提示）
暖金点睛：       #B8860B（全篇 ≤3 处，仅锚点）
米金浅底：       #FBF7EC（要点卡 / 数据卡）
纯白底：         #FFFFFF
正文字号：       16px（不可改）
行高：           1.85
表格字号：       14px（下限，禁止再压小）
宽度策略：       width:100%;max-width:100%（自适应，不设固定最大宽、不用自动居中）
内容区边距：     组件左右 10px 内缩（父级 padding 或自身 margin，二选一，不可叠加 width:100%）
章节间距：       52px（后续章节 margin-top）
```

字体栈：`-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif`

---

## 组件 1 全局容器

```html
<section style="width:100%;max-width:100%;margin:0;padding:0;box-sizing:border-box;background:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#000000;line-height:1.85;">

  <!-- 所有组件放在这里 -->

</section>
```

---

## 组件 2 开篇信息区（一句话主线 + 字数阅读时长框）

> **硬规则**：不出现 QUOTE 标签、不署名、不自拟金句。主线句必须**取自原文**的判断句/结论句。**正文不加粗**，靠字号（17px）、深墨色与左侧竖条区分层级。

**2a 一句话主线**：白底 + 左侧 3px 藏青竖条 + 深墨判断句，字号加大，**不加粗**。

```html
<section style="border-left:3px solid #1E3A5F;background:#F8FAFC;padding:18px 22px;margin:10px 0 18px;">
  <p style="font-size:17px;font-weight:400;color:#000000;margin:0;line-height:1.75;">
    <span leaf="">{{原文中的一句话主线}}</span>
  </p>
</section>
```

**2b 阅读信息框**：

```html
<section style="background:#F8FAFC;border:1px solid #E2E8F0;padding:12px 16px;margin:0 0 30px;">
  <p style="font-size:13px;color:#000000;margin:0;line-height:1.7;">
    <span leaf="">全文约 {{字数}} 字，预计阅读时长 {{分钟}} 分钟。</span>
  </p>
</section>
```

> 若原文开头本身带「全文约 X 字，预计阅读时长 X 分钟」说明，直接沿用原句。

---

## 组件 3 【已停用】前言导读区域（本文看点）

> **硬规则 4：不生成本组件。** 无论文章多少章，都不输出"本文看点 / 导读 / 目录"卡片。保留编号避免配方表错位，实际排版直接跳过。

---

## 组件 4 章节分割线（1px 细线）

```html
<section style="padding:0;">
  <section style="height:1px;background:#E2E8F0;margin:0;">
    <span leaf=""><br></span>
  </section>
</section>
```

---

## 组件 5 章节标题（藏青编号方块 + 标题 + 细线）

> 藏青实底编号方块 + 深墨标题 + 底部 1px 细线。第一章 `margin-top:16px`，后续 `margin-top:52px`。

```html
<section style="margin-top:52px;margin-bottom:26px;padding:0;box-sizing:border-box;">
  <table style="width:100%;max-width:100%;border-collapse:collapse;table-layout:fixed;border-bottom:1px solid #E2E8F0;box-sizing:border-box;">
    <tr>
      <td style="width:44px;padding:0 0 16px 0;vertical-align:middle;">
        <span style="display:inline-block;background:#1E3A5F;color:#FFFFFF;font-size:13px;font-weight:700;padding:6px 11px;letter-spacing:1px;box-sizing:border-box;"><span leaf="">01</span></span>
      </td>
      <td style="padding:0 0 16px 0;vertical-align:middle;">
        <p style="font-size:10px;color:#000000;font-weight:500;letter-spacing:2px;margin:0 0 4px;"><span leaf="">{{ENGLISH TAG}}</span></p>
        <h3 style="font-size:19px;font-weight:800;color:#000000;margin:0;letter-spacing:0.5px;line-height:1.4;"><span leaf="">{{中文章节标题}}</span></h3>
      </td>
    </tr>
  </table>
</section>
```

**结语章节变体**：编号用 `结语` / `END`，英文标签 `EPILOGUE`。

---

## 组件 6 正文段落

> 单段 ≤95 字（手机约 5 行），超过按语义拆；**正文不加粗、不加下划线**。原文的加粗标记只作为"这里值得单独成段"的信号，处理成独立段落即可。

**基础段落**（默认，全篇绝大多数段落用这个）：

```html
<p style="margin-bottom:20px;font-size:16px;line-height:1.85;text-align:left;color:#000000;">
  <span leaf="">{{正文内容}}</span>
</p>
```

**判断句独立成段**（原文加粗处、结论句、风险提醒用这个；靠深墨色与上下留白形成锚点，不加粗）：

```html
<p style="margin:6px 0 22px;font-size:16px;line-height:1.85;text-align:left;color:#000000;">
  <span leaf="">{{判断句或结论，独段呈现}}</span>
</p>
```

**标记原则**：每篇独立判断段 ≤5 处，只用于结论、关键判断、风险提醒；名词术语、普通叙述一律用基础段落。

---

## 组件 6b 子标题（`###` 小节标题）

```html
<p style="font-size:17px;font-weight:700;color:#000000;margin:26px 0 12px;padding-left:11px;border-left:3px solid #1E3A5F;line-height:1.4;">
  <span leaf="">{{子标题}}</span>
</p>
```

---

## 组件 7 正文强调样式（**已停用加粗，只保留标签与行内代码**）

> **硬规则 5、11（2026-12-13）**：正文不加粗、不加下划线。原 7a / 7c / 7d 三个加粗槽位一律停用——需要强调时改用「判断句独立成段（组件 6）」或「藏青底标签 7b」或「浅底左竖条块 9a」。本节只保留 7b 与 7e。

### 7a / 7c / 7d 【已停用】加粗强调

> 不再输出 `<strong>`。原文的加粗标记转为独立成段的判断句（见组件 6）。

### 7b. 藏青底标签（核心概念，每篇 2~4 个）

```html
<span style="background:#1E3A5F;color:#FFFFFF;padding:2px 8px;border-radius:3px;font-weight:700;font-size:14px;"><span leaf="">关键词标签</span></span>
```

### 7e. 行内代码

```html
<span style="background:#F8FAFC;color:#000000;padding:2px 6px;border-radius:4px;font-family:'SF Mono',Consolas,Monaco,monospace;font-size:14px;"><span leaf="">code</span></span>
```

---

## 组件 8 引用高亮块

### 8a. 藏青竖条金句引用

```html
<section style="border-left:3px solid #1E3A5F;background:#F8FAFC;padding:16px 0 16px 22px;margin:0 0 24px;">
  <p style="font-size:16px;font-weight:400;color:#000000;margin:0;line-height:1.85;">
    <span leaf="">「{{核心观点或法条金句}}」</span>
  </p>
</section>
```

### 8b. 浅底内容引用块（法条 / 判决原文 / Prompt）

```html
<section style="background:#F8FAFC;border:1px solid #E2E8F0;padding:18px 20px;margin:0 0 24px;">
  <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:2px;font-weight:500;">
    <span leaf="">REFERENCE</span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.8;text-align:left;">
    <span leaf="">{{引用内容，可含 7a 加粗，禁止下划线}}</span>
  </p>
</section>
```

---

## 组件 9 提示 / 警示条（3 种变体）

### 9a. 藏青竖条提示条（默认，重要结论）

```html
<section style="border-left:3px solid #1E3A5F;padding:14px 0 14px 20px;margin:0 0 22px;">
  <p style="font-size:16px;font-weight:400;color:#000000;margin:0;line-height:1.85;">
    <span leaf="">{{重要提示或核心结论}}</span>
  </p>
</section>
```

### 9b. 金色竖条风险提醒（全篇 ≤3 处配额共享）

```html
<section style="border-left:3px solid #B8860B;background:#FBF7EC;padding:14px 20px;margin:0 0 22px;">
  <p style="font-size:16px;font-weight:400;color:#000000;margin:0;line-height:1.85;">
    <span leaf="">{{风险提醒 / 合规注意}}</span>
  </p>
</section>
```

### 9c. 浅底多行提示（NOTE）

```html
<section style="background:#F8FAFC;border-top:2px solid #1E3A5F;padding:16px 20px;margin:0 0 22px;">
  <p style="font-size:11px;color:#000000;margin:0 0 10px;letter-spacing:2px;font-weight:500;">
    <span leaf="">NOTE</span>
  </p>
  <p style="font-size:15px;color:#000000;margin:0;line-height:1.85;">
    <span leaf="">{{较多的提示内容}}</span>
  </p>
</section>
```

---

## 组件 10 内容标签组（STEP / CASE / CLAUSE）

> 步骤用 STEP、案例用 CASE、条款用 CLAUSE。藏青实底编号标签 + 标题。

```html
<section style="margin-bottom:20px;">
  <p style="margin:0 0 8px;line-height:1.6;">
    <span style="display:inline-block;background:#1E3A5F;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:3px;letter-spacing:0.5px;margin-right:8px;vertical-align:middle;box-sizing:border-box;"><span leaf="">STEP 01</span></span>
    <span style="font-size:15px;font-weight:800;color:#000000;vertical-align:middle;"><span leaf="">{{步骤/案例/条款标题}}</span></span>
  </p>
  <p style="font-size:15px;margin:0 0 14px;color:#000000;line-height:1.8;text-align:left;">
    <span leaf="">{{内容}}</span>
  </p>
</section>
```

`STEP 01` 可替换为 `CASE 01`、`CLAUSE 第三条` 等。

---

## 组件 11 列表组件

### 11a. ordered-list（藏青圆标数字编号列表）

```html
<section style="margin-bottom:22px;">
  <table style="width:100%;max-width:100%;border-collapse:collapse;table-layout:fixed;box-sizing:border-box;">
    <tr>
      <td style="width:32px;vertical-align:top;padding:0 0 12px 0;">
        <span style="display:inline-block;width:22px;height:22px;background:#1E3A5F;color:#fff;font-size:12px;font-weight:700;border-radius:50%;text-align:center;line-height:22px;box-sizing:border-box;"><span leaf="">1</span></span>
      </td>
      <td style="vertical-align:top;padding:0 0 12px 0;">
        <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;text-align:left;"><span leaf="">{{列表项内容}}</span></p>
      </td>
    </tr>
    <tr>
      <td style="width:32px;vertical-align:top;padding:0 0 12px 0;">
        <span style="display:inline-block;width:22px;height:22px;background:#1E3A5F;color:#fff;font-size:12px;font-weight:700;border-radius:50%;text-align:center;line-height:22px;box-sizing:border-box;"><span leaf="">2</span></span>
      </td>
      <td style="vertical-align:top;padding:0 0 12px 0;">
        <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;text-align:left;"><span leaf="">{{列表项内容}}</span></p>
      </td>
    </tr>
  </table>
</section>
```

### 11b. pill-list（无序要点）

```html
<section style="margin-bottom:14px;">
  <p style="margin:0 0 6px;">
    <span style="display:inline-block;font-size:14px;font-weight:700;color:#000000;background:#E2E8F0;padding:3px 10px;border-radius:999px;"><span leaf="">{{要点标题}}</span></span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.7;text-align:left;">
    <span leaf="">{{要点说明}}</span>
  </p>
</section>
```

---

## 组件 12 数据 / 要点卡片组（345px 内可读）

### 两列数据卡

```html
<section style="padding:0;margin:0 0 24px;box-sizing:border-box;">
  <table style="width:100%;max-width:100%;border-collapse:separate;border-spacing:8px 0;table-layout:fixed;box-sizing:border-box;">
    <tr>
      <td style="width:50%;border:1px solid #E2E8F0;background:#FBF7EC;padding:18px 14px;text-align:center;vertical-align:top;box-sizing:border-box;">
        <p style="font-size:22px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;"><span leaf="">{{数字}}</span></p>
        <p style="font-size:11px;color:#000000;margin:0;letter-spacing:0.5px;"><span leaf="">{{说明}}</span></p>
      </td>
      <td style="width:50%;border:1px solid #E2E8F0;background:#FBF7EC;padding:18px 14px;text-align:center;vertical-align:top;box-sizing:border-box;">
        <p style="font-size:22px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;"><span leaf="">{{数字}}</span></p>
        <p style="font-size:11px;color:#000000;margin:0;letter-spacing:0.5px;"><span leaf="">{{说明}}</span></p>
      </td>
    </tr>
  </table>
</section>
```

### 表格（14px 起，345px 内可读）

> **硬规则 12、14**：全文表格控制在 **2–3 个**，只留最必要的对照与多列数据；字号 **14px 起**、行高 1.65、padding `8px 10px`；**列数 ≤3**。单元格文字过长就改写内容或转卡片，**禁止把字号压到 12px 硬塞**。不依赖横向滑动，按 345px 容器宽自检。

```html
<section style="margin:0 0 24px;">
  <table style="width:100%;max-width:100%;border-collapse:collapse;table-layout:fixed;font-size:14px;box-sizing:border-box;">
    <thead>
      <tr>
        <th style="background:#1E3A5F;color:#fff;font-weight:700;padding:8px 10px;text-align:left;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;"><span leaf="">{{列标题}}</span></th>
        <th style="background:#1E3A5F;color:#fff;font-weight:700;padding:8px 10px;text-align:left;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;"><span leaf="">{{列标题}}</span></th>
        <th style="background:#1E3A5F;color:#fff;font-weight:700;padding:8px 10px;text-align:left;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;"><span leaf="">{{列标题}}</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
      </tr>
      <tr>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;background:#F8FAFC;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;background:#F8FAFC;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
        <td style="padding:8px 10px;border-bottom:1px solid #E2E8F0;color:#000000;background:#F8FAFC;word-break:break-word;overflow-wrap:anywhere;box-sizing:border-box;line-height:1.65;"><span leaf="">{{内容}}</span></td>
      </tr>
    </tbody>
  </table>
</section>
```

> 两列表（指标对照）用同样的 14px 规格，只保留两个 `<th>` / `<td>`，不要为了凑三列硬加一列。

---

## 组件 13 标签胶囊

藏青描边（默认）：

```html
<span style="display:inline-block;border:1px solid #1E3A5F;color:#000000;font-size:11px;font-weight:500;padding:2px 10px;border-radius:2px;margin-right:6px;"><span leaf="">标签名</span></span>
```

藏青实底（强调）：

```html
<span style="display:inline-block;background:#1E3A5F;color:#FFFFFF;font-size:11px;font-weight:600;padding:2px 10px;border-radius:2px;margin-right:6px;"><span leaf="">标签名</span></span>
```

---

## 组件 14 图片容器（统一 100% 容器宽）

> **硬规则 9 / 13**：全文图片只有 `width:100%` 一种宽度；每张图必须解释机制 / 呈现数据 / 承接结构 / 强化场景，纯装饰图不排。

```html
<section style="border:1px solid #E2E8F0;padding:4px;margin:0 0 8px;box-sizing:border-box;">
  <section style="margin:0;overflow:hidden;">
    <span leaf=""><img src="{{图片URL}}" style="width:100%;max-width:100%;height:auto;display:block;margin:0;"></span>
  </section>
</section>
```

带说明文字时其后加：

```html
<p style="font-size:12px;color:#000000;text-align:center;margin:0 0 24px;">
  <span leaf="">— {{图片说明}}</span>
</p>
```

多行代码块用通用增量库 `common-components.md` 的 1a/1b（左竖条换 `#1E3A5F`），禁 `white-space:pre`。

---

## 组件 15 【已停用】END 结尾分割线

> **硬规则 17、18（2026-12-13）**：不再生成 END / 结束线。正文结束后直接进入引用来源附录与免责声明。保留编号避免配方表错位，实际排版一律跳过。

---

## 组件 16 【已停用】尾部留言关注区

> **硬规则 15、17（2026-12-13）**：不再生成"欢迎留言 / 关注公众号 / 点赞在看转发"引导区。原文自带的作者签名可原样保留，但不新增引导。保留编号避免配方表错位，实际排版一律跳过。

---

## 完整文章模板骨架

```html
<section style="width:100%;max-width:100%;margin:0;padding:0;box-sizing:border-box;background:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#000000;line-height:1.85;">

  <!-- 1. 开篇一句话主线（组件 2a，原文判断句，无 QUOTE、无署名、不加粗） -->
  <!-- 2. 阅读信息框（组件 2b，全文字数 + 预计阅读时长） -->
  <!-- 3. 前言正文（组件6 段落 × N，每段 ≤95 字）—— 组件 3 已停用，不生成目录 -->
  <!-- 4. 第一章（组件5 章节标题，margin-top:16px） -->
  <!--    章内：组件6 正文 + 6b 小标题 + 8 引用 + 9 结论/风险框 + 10 标签组 + 11 清单 + 12 表格（全文 2–3 个） + 14 图片 -->
  <!--    不输出 <strong>；判断句用组件 6 的"独立成段"写法 -->
  <!-- 5. 章节分割线（组件4）+ 第二章…第N章（组件5，margin-top:52px） -->
  <!-- 6. 结语（原文末段可直接用组件 8a 金句块收尾，不另加"结语"标题） -->
  <!-- 7. 引用来源附录（通用库 4c，紧凑清单） -->
  <!-- 8. 免责声明（原文有则保留，全文最后） -->

</section>
```

**骨架铁律**：开篇只有一句话主线 + 阅读信息框，无 QUOTE、无"本文看点"；章节间用组件 4 细线分隔；每 300–400 字一个视觉断点；**全文不出现 END、不出现留言关注区、正文不出现加粗**；文末顺序固定：`正文 → 引用来源附录 → 免责声明`。全文表格 2–3 个，14px 起。**宽度自适应：全局容器 `width:100%;padding:0 10px;box-sizing:border-box`，不设固定最大宽、不用 `margin:0 auto`；并排一律 `display:table`/`inline-block`，禁 flex/gap/justify；图片与表格 `max-width:100%`，表格 `table-layout:fixed`，长词 `overflow-wrap:anywhere`。**

---

## 视觉层级（3 层递进）

| 层级 | 样式 | 用途 | 频率 |
|------|------|------|------|
| **锚点层** | 金色竖条 9b / 藏青竖条 9a / 判断句独立成段（组件 6 变体） | 最关键结论、风险提醒 | 全篇 ≤5 处，金色 ≤3 处 |
| **标记层** | 藏青底标签 7b / 主色文字 | 关键词、核心概念 | 每篇 2~4 处；**不加粗、不加下划线** |
| **容器层** | 清单 11 / 卡片 12 / 引用 8 / 提示 9 | 结构化信息与节奏断点 | 每 300–400 字一处 |

**克制原则**：全文不用加粗、不用下划线；金色全篇 ≤3 处共享配额；浅底仅用于信息框 / 引用 / 提示，正文纯白；全文表格 2–3 个、14px 起；不用四周虚线框。

---

## 文章类型 → 组件组合配方

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| 观点/深度法律评论 | 正文6 + 藏青竖条金句8a + 浅底引用8b | 金色风险提示9b、居中过渡 |
| 教程/操作指南（如维权步骤） | step-label 10 + ordered-list 11a | 藏青提示9a、NOTE 9c |
| 案例分析/判例解读 | CASE 标签组10 + 浅底引用8b（判决原文）+ 正文6 | 数据卡12、金色警示9b |
| 法条释义/合规解读 | CLAUSE 标签组10 + 藏青竖条8a + pill-list 11b | 藏青底标签7b、NOTE 9c |
| 数据复盘/报告 | 数据卡12 + 表格12 + ordered-list 11a | 藏青提示9a |
| 法律人随笔 | 正文6 + 藏青竖条金句8a | 辅助竖条旁注 |

所有类型共用：一句话主线 2a + 阅读信息框 2b + 藏青编号章节 5 + 引用来源附录 4c。**组件 3（本文看点）、组件 15（END）、组件 16（留言关注区）一律不用；正文不出现加粗。**

---

## Markdown → 律政深蓝排版 映射规则

| Markdown 元素 | 对应组件 | 说明 |
|---|---|---|
| `# 标题` | 不使用 | 公众号标题在平台设置 |
| 开头 `> 引言` / 首段判断句 | 组件 2a + 2b | 不生成 QUOTE 卡、不署名 |
| `## 章节标题` | 组件 5 藏青编号方块 + 标题 | 01/02…，末章"结语" |
| `### 子标题` | 组件 6b 藏青左竖条小标题 | |
| 普通段落 | 组件 6 基础段落 | 每段 ≤95 字；**不加粗**，判断句另起独立段 |
| `**加粗**` / `==高亮==` | 组件 6「判断句独立成段」 | 原文加粗只作"值得单独成段"的信号，**不保留字重** |
| `<u>下划线</u>` / `++文字++` | 组件 6 基础段落 | **禁止下划线**，直接转普通正文 |
| `~~删除线~~` | `text-decoration:line-through` + 辅助灰字 | |
| 行内 `` `code` `` | 组件 7e 行内代码 | |
| `> 引用段落` | 组件 8a / 8b | 法条、判决原文用 8b |
| 核心金句 | 组件 8a 藏青竖条 | 每 300–400 字一个断点 |
| 操作步骤 / 案例 / 条款 | 组件 10 STEP/CASE/CLAUSE | |
| ` ``` 代码块 ``` ` | 通用库 1a/1b（左竖条换 #1E3A5F） | 每行一个 `<p style="margin:0">` |
| 并列要点 | 组件 11b pill-list | |
| `1. 2. 3.` 编号列表 | 组件 11a ordered-list | |
| 数据展示 | 组件 12 数据卡 | |
| Markdown 表格 | 组件 12 表格（14px 起） | 全文 2–3 个；列数 ≤3；放不下转卡片 |
| 注意/警告/合规风险 | 组件 9a/9b/9c | 风险提醒用金色竖条 9b，全篇 ≤3 处，不加粗 |
| 行内标签 | 组件 13 标签胶囊 | 藏青描边默认 |
| `---` | 组件 4 分割线 | |
| `![](图片)` | 组件 14 图片容器（100% 宽） | 纯装饰图不排 |
| 文末 | 引用来源附录（通用库 4c）+ 免责声明 | 不加 END、不加留言关注区 |
</content>
</invoke>
