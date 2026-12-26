# 公众号排版组件库 —— 法治朱白

> **使用说明**：本组件库为「法治朱白（Legal Crimson）」主题，所有组件使用**内联样式**，可直接复制粘贴到微信公众号编辑器。
>
> **用户硬规则优先**：必须遵守 SKILL.md 开头「用户排版硬规则」现行版本（条目数以该节为准）。本库**组件 2 为开篇一句话主线 + 字数阅读时长框**（无 QUOTE 引言卡）、**组件 3 已停用**（不生成"本文看点"）、**组件 6/7 只用加粗禁止下划线**、**组件 12 表格须 345px 内可读**、**组件 14 图片统一 100% 容器宽**、**组件 16 为结尾留言关注区**。 **引用来源用通用库第四节紧凑清单（11–12px、行高 1.35–1.45、条目间距 ≤6px），排在留言关注区之后、全文最末尾；严禁把互动区放到引用来源后面。**
> 【2026-12-13 修订生效】以 SKILL.md「用户排版硬规则」为准：正文不加粗、不加下划线；不生成 END；不生成文末留言/关注引导；全文表格 2–3 个、字号 14px 起；结尾顺序为 正文 → 引用来源附录 → 免责声明。本库下方如有与上述冲突的组件描述，按硬规则改写后再用。
>
> **设计风格**：正红 + 纯白 + 深炭 + 大留白。现代、清晰、有力的法治传媒气质，编号章节 + 红块点睛 + 清晰卡片，适合法治时评、维权指南、普法热点、法律科普类文章。
>
> **公众号平台限制须知**：
> - ❌ `<style>`/`<script>`、CSS class/id/`<div>`、`position:fixed/absolute/sticky`、`float`、`@media`/`@keyframes`、`display:grid`、CSS 变量 `var(--x)`
> - ✅ 内联 `style`、`display:flex`（有限）、`linear-gradient`、`border-radius`、`<section>/<p>/<span>/<strong>/<img>/<h3>` 等基础标签
>
> **WeChat 兼容铁律**：
> - 装饰性空元素（分割线、END 短线、标签）**必须放 `<span leaf=""><br></span>` 占位**
> - **不要把 `font-size`/`border-bottom` 打在 `<strong>` 上**，同一 `<p>` 不混多个字号——拆成多个 `<p>`
> - 全文禁止下划线强调；无内容的结构化区域整块删掉

---

## 设计变量速查表

```
主色（正红）：   #C8102E（编号 / 竖条 / 顶部色块 / 红底标签）
标题色（深炭）： #1A1A1A（章节标题 / 加粗强调专用）
正文色：         #374151
次要文字色：     #6B7280
辅助文字色：     #9CA3AF（说明 / 编号小字）
细线色：         #E5E7EB（分割线 / 边框）
浅红底：         #FEF2F4（信息框 / 提示块）
浅灰底：         #F9FAFB（引用块 / 数据卡）
纯白：           #FFFFFF
正文字号：       15px（不可改）
行高：           1.8
最大宽度：       677px
内容区边距：     0 10px
章节间距：       52px
```

字体栈：`-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif`

---

## 组件 1 全局容器

```html
<section style="width:100%;max-width:100%;margin:0;box-sizing:border-box;background:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#000000;line-height:1.8;letter-spacing:0.3px;overflow-x:hidden;">

  <!-- 所有组件放在这里 -->

</section>
```

---

## 组件 2 开篇信息区（一句话主线 + 字数阅读时长框）

> **硬规则**：不出现 QUOTE、不署名、不自拟金句。主线句必须**取自原文**的判断句/结论句。

**2a 一句话主线**：浅红底 + 左侧 4px 正红竖条 + 深炭判断句；关键结论用深炭加粗（禁止下划线）。

```html
<section style="border-left:4px solid #C8102E;background:#FEF2F4;padding:18px 22px;margin:10px 10px 18px;">
  <p style="font-size:16px;font-weight:700;color:#000000;margin:0;line-height:1.7;">
    <span leaf="">{{原文中的一句话主线}}</span>
    <strong style="color:#000000;"><span leaf="">{{需要着重的判断句}}</span></strong>
    <span leaf="">{{主线收尾}}</span>
  </p>
</section>
```

**2b 阅读信息框**：

```html
<section style="background:#F9FAFB;border:1px solid #E5E7EB;padding:12px 16px;margin:0 10px 30px;">
  <p style="font-size:13px;color:#000000;margin:0;line-height:1.7;">
    <span leaf="">全文约 {{字数}} 字，预计阅读时长 {{分钟}} 分钟。</span>
  </p>
</section>
```

---

## 组件 3 【已停用】前言导读区域（本文看点）

> **硬规则 4：不生成本组件。** 无论多少章，都不输出"本文看点 / 导读 / 目录"卡片。保留编号避免配方表错位，实际排版直接跳过。

---

## 组件 4 章节分割线（1px 细线）

```html
<section style="padding:0 10px;">
  <section style="height:1px;background:#E5E7EB;margin:0;">
    <span leaf=""><br></span>
  </section>
</section>
```

---

## 组件 5 章节标题（红块编号 + 标题 + 细线）

> 正红实底编号块 + 深炭标题 + 底部 1px 细线，现代法治传媒气质。第一章 `margin-top:16px`，后续 `margin-top:52px`。

```html
<section style="margin-top:52px;margin-bottom:26px;padding:0 10px;">
  <section style="padding-bottom:14px;border-bottom:2px solid #1A1A1A;">
    <section style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
      <span style="display:inline-block;background:#C8102E;color:#FFFFFF;font-size:12px;font-weight:800;padding:3px 10px;letter-spacing:1px;"><span leaf="">01</span></span>
      <span style="font-size:10px;color:#000000;letter-spacing:2px;font-weight:600;"><span leaf="">{{ENGLISH TAG}}</span></span>
    </section>
    <h3 style="font-size:19px;font-weight:800;color:#000000;margin:0;letter-spacing:0.5px;line-height:1.4;"><span leaf="">{{中文章节标题}}</span></h3>
  </section>
</section>
```

**结语章节变体**：编号用 `结语` / `END`，英文标签 `EPILOGUE`。

---

## 组件 6 正文段落

> 单段 ≤100 字（手机约 5 行），超过按语义拆；强调只用深炭加粗（组件 7a），禁止下划线。

**基础段落**：

```html
<p style="margin-bottom:20px;font-size:15px;line-height:1.8;text-align:justify;color:#000000;letter-spacing:0.3px;">
  <span leaf="">{{正文内容}}</span>
</p>
```

**带加粗判断句的段落**：

```html
<p style="margin-bottom:20px;font-size:15px;line-height:1.8;text-align:justify;color:#000000;letter-spacing:0.3px;">
  <span leaf="">{{前半句}}</span>
  <strong style="color:#000000;"><span leaf="">{{判断句或结论}}</span></strong>
  <span leaf="">{{后半句}}</span>
</p>
```

**标记原则**：每段 0–2 处加粗，短语 4–15 字；名词术语不加粗。

---

## 组件 6b 子标题（`###` 小节标题）

```html
<p style="font-size:16px;font-weight:800;color:#000000;margin:26px 0 12px;padding-left:12px;border-left:4px solid #C8102E;line-height:1.4;">
  <span leaf="">{{子标题}}</span>
</p>
```

---

## 组件 7 正文强调样式（只用加粗）

> 全文禁止下划线；红色加粗为最强锚点，全篇 ≤3 处。

### 7a. 深炭加粗（默认）

```html
<strong style="color:#000000;"><span leaf="">判断句或结论</span></strong>
```

### 7b. 红底标签（核心概念，每篇 2~4 个）

```html
<span style="background:#C8102E;color:#FFFFFF;padding:2px 8px;border-radius:3px;font-weight:700;font-size:14px;"><span leaf="">关键词标签</span></span>
```

### 7c. 正红加粗（最强锚点，全篇 ≤3 处）

```html
<strong style="color:#000000;"><span leaf="">最关键的结论或风险提醒</span></strong>
```

### 7d. 加粗（原下划线槽位，已改用加粗）

```html
<strong style="color:#000000;"><span leaf="">判断句或结论</span></strong>
```

> 遇到映射规则指向 7d 时一律输出深炭加粗，禁止下划线。

### 7e. 行内代码

```html
<span style="background:#F9FAFB;color:#000000;padding:2px 6px;border-radius:4px;font-family:'SF Mono',Consolas,Monaco,monospace;font-size:14px;"><span leaf="">code</span></span>
```

---

## 组件 8 引用高亮块

### 8a. 正红竖条金句引用

```html
<section style="border-left:4px solid #C8102E;background:#FEF2F4;padding:16px 0 16px 22px;margin:0 10px 24px;">
  <p style="font-size:15px;font-weight:700;color:#000000;margin:0;line-height:1.7;">
    <span leaf="">「{{核心观点或法条金句}}」</span>
  </p>
</section>
```

### 8b. 浅底内容引用块（法条 / 判决原文 / Prompt）

```html
<section style="background:#F9FAFB;border:1px solid #E5E7EB;padding:18px 20px;margin:0 10px 24px;">
  <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:2px;font-weight:500;">
    <span leaf="">REFERENCE</span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.8;text-align:justify;">
    <span leaf="">{{引用内容，可含 7a 加粗，禁止下划线}}</span>
  </p>
</section>
```

---

## 组件 9 提示 / 警示条（3 种变体）

### 9a. 深炭竖条提示条（默认，重要结论）

```html
<section style="border-left:4px solid #1A1A1A;padding:14px 0 14px 20px;margin:0 10px 22px;">
  <p style="font-size:14px;font-weight:700;color:#000000;margin:0;line-height:1.8;">
    <span leaf="">{{重要提示或核心结论}}</span>
  </p>
</section>
```

### 9b. 红色风险提醒（全篇 ≤3 处配额共享）

```html
<section style="background:#FEF2F4;border-top:3px solid #C8102E;padding:14px 20px;margin:0 10px 22px;">
  <p style="font-size:11px;color:#000000;font-weight:700;letter-spacing:2px;margin:0 0 6px;"><span leaf="">风险提示 · ALERT</span></p>
  <p style="font-size:14px;font-weight:700;color:#000000;margin:0;line-height:1.8;">
    <span leaf="">{{风险提醒 / 合规注意}}</span>
  </p>
</section>
```

### 9c. 浅底多行提示（NOTE）

```html
<section style="background:#F9FAFB;border-top:2px solid #1A1A1A;padding:16px 20px;margin:0 10px 22px;">
  <p style="font-size:11px;color:#000000;margin:0 0 10px;letter-spacing:2px;font-weight:500;"><span leaf="">NOTE</span></p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.8;"><span leaf="">{{较多的提示内容}}</span></p>
</section>
```

---

## 组件 10 内容标签组（STEP / CASE / 维权）

> 步骤用 STEP、案例用 CASE、要点用 NUMBER。正红实底编号标签 + 标题。

```html
<section style="margin-bottom:20px;">
  <section style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
    <span style="display:inline-block;background:#C8102E;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:3px;letter-spacing:0.5px;"><span leaf="">STEP 01</span></span>
    <span style="font-size:15px;font-weight:800;color:#000000;"><span leaf="">{{步骤/案例/要点标题}}</span></span>
  </section>
  <p style="font-size:15px;margin:0 0 14px;color:#000000;line-height:1.8;text-align:justify;"><span leaf="">{{内容}}</span></p>
</section>
```

---

## 组件 11 列表组件

### 11a. ordered-list（正红圆标数字编号列表）

```html
<section style="margin-bottom:22px;">
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#C8102E;color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">1</span></span>
    <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;flex:1;"><span leaf="">{{列表项内容}}</span></p>
  </section>
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#C8102E;color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">2</span></span>
    <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;flex:1;"><span leaf="">{{列表项内容}}</span></p>
  </section>
</section>
```

### 11b. pill-list（无序要点）

```html
<section style="margin-bottom:14px;">
  <p style="margin:0 0 6px;">
    <span style="display:inline-block;font-size:14px;font-weight:700;color:#000000;background:#FEF2F4;padding:3px 10px;border-radius:999px;"><span leaf="">{{要点标题}}</span></span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.75;text-align:justify;"><span leaf="">{{要点说明}}</span></p>
</section>
```

---

## 组件 12 数据 / 要点卡片组（345px 内可读）

### 两列数据卡

```html
<section style="display:flex;margin:0 10px 24px;">
  <section style="flex:1;border:1px solid #E5E7EB;background:#F9FAFB;padding:18px 14px;margin-right:8px;text-align:center;">
    <p style="font-size:22px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;"><span leaf="">{{数字}}</span></p>
    <p style="font-size:11px;color:#000000;margin:0;letter-spacing:0.5px;"><span leaf="">{{说明}}</span></p>
  </section>
  <section style="flex:1;border:1px solid #E5E7EB;background:#F9FAFB;padding:18px 14px;text-align:center;">
    <p style="font-size:22px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;"><span leaf="">{{数字}}</span></p>
    <p style="font-size:11px;color:#000000;margin:0;letter-spacing:0.5px;"><span leaf="">{{说明}}</span></p>
  </section>
</section>
```

### 表格（345px 内可读）

> **硬规则 14**：不靠横向滑动。列多或文字长时字号降到 12px、padding 收 `5px 6px`、允许换行；仍放不下转卡片 / 清单。

```html
<section style="margin:0 0 22px;">
  <table style="width:100%;border-collapse:collapse;table-layout:fixed;font-size:12px;">
    <thead>
      <tr>
        <th style="background:#1A1A1A;color:#fff;font-weight:700;padding:6px 7px;text-align:left;word-break:break-all;"><span leaf="">{{列标题}}</span></th>
        <th style="background:#1A1A1A;color:#fff;font-weight:700;padding:6px 7px;text-align:left;word-break:break-all;"><span leaf="">{{列标题}}</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:6px 7px;border-bottom:1px solid #E5E7EB;color:#000000;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
        <td style="padding:6px 7px;border-bottom:1px solid #E5E7EB;color:#000000;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
      </tr>
      <tr>
        <td style="padding:6px 7px;border-bottom:1px solid #E5E7EB;color:#000000;background:#F9FAFB;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
        <td style="padding:6px 7px;border-bottom:1px solid #E5E7EB;color:#000000;background:#F9FAFB;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
      </tr>
    </tbody>
  </table>
</section>
```

---

## 组件 13 标签胶囊

深炭描边（默认）：

```html
<span style="display:inline-block;border:1px solid #9CA3AF;color:#000000;font-size:11px;font-weight:500;padding:2px 10px;border-radius:2px;margin-right:6px;"><span leaf="">标签名</span></span>
```

红色实底（点睛，全篇 ≤3 处）：

```html
<span style="display:inline-block;background:#C8102E;color:#FFFFFF;font-size:11px;font-weight:600;padding:2px 10px;border-radius:2px;margin-right:6px;"><span leaf="">核心标签</span></span>
```

---

## 组件 14 图片容器（统一 100% 容器宽）

> **硬规则 9 / 13**：全文图片只有 `width:100%` 一种宽度；每张图必须有信息功能，纯装饰图不排。

```html
<section style="border:1px solid #E5E7EB;padding:4px;margin:0 10px 8px;">
  <section style="margin:0;overflow:hidden;">
    <span leaf=""><img src="{{图片URL}}" style="width:100%;height:auto;display:block;margin:0;"></span>
  </section>
</section>
```

带说明文字时其后加：

```html
<p style="font-size:12px;color:#000000;text-align:center;margin:0 10px 24px;">
  <span leaf="">— {{图片说明}}</span>
</p>
```

多行代码块用通用增量库 1a/1b（左竖条换 `#C8102E`），禁 `white-space:pre`。

---

## 组件 15 END 结尾分割线

```html
<section style="padding:0 10px;">
  <section style="text-align:center;margin:0 0 32px;">
    <section style="display:flex;align-items:center;justify-content:center;">
      <span style="height:1px;width:48px;background:#E5E7EB;margin-right:16px;"><span leaf=""><br></span></span>
      <span style="font-size:10px;color:#000000;letter-spacing:4px;font-weight:600;"><span leaf="">END</span></span>
      <span style="height:1px;width:48px;background:#E5E7EB;margin-left:16px;"><span leaf=""><br></span></span>
    </section>
  </section>
</section>
```

---

## 组件 16 尾部留言关注区（唯一一处）

```html
<section style="padding:0 10px 24px;">
  <section style="border-top:3px solid #C8102E;padding-top:26px;">
    <p style="margin-bottom:0;font-size:15px;line-height:1.8;color:#000000;text-align:justify;">
      <span leaf="">如果这篇对你有帮助，欢迎在评论区聊聊你的看法；关注我们，后续继续分享更多</span>
      <strong style="color:#000000;"><span leaf="">{{ Series/主题关键词 }}</span></strong>
      <span leaf="">。</span>
    </p>
  </section>
</section>
```

---

## 完整文章模板骨架

```html
<section style="width:100%;max-width:100%;margin:0;box-sizing:border-box;background:#FFFFFF;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#000000;line-height:1.8;letter-spacing:0.3px;overflow-x:hidden;">

  <!-- 1. 开篇一句话主线（组件 2a，原文判断句，无 QUOTE、无署名） -->
  <!-- 2. 阅读信息框（组件 2b，全文字数 + 预计阅读时长） -->
  <!-- 3. 前言正文（组件6 段落 × N，每段 ≤100 字）—— 组件 3 已停用 -->
  <!-- 4. 第一章（组件5 红块编号标题，margin-top:16px） -->
  <!--    章内：组件6 正文 + 6b 小标题 + 7 加粗 + 8 引用 + 9 结论/风险框 + 10 标签组 + 11 清单 + 12 卡片/表格 + 14 图片 -->
  <!-- 5. 章节分割线（组件4）+ 第二章…第N章（组件5，margin-top:52px） -->
  <!-- 6. 结语章（组件5 变体：编号"结语"，英文 EPILOGUE） -->
  <!-- 7. END 分割线（组件15） -->
  <!-- 8. 尾部留言关注区（组件16，唯一一处） -->

</section>
```

**骨架铁律**：开篇只有一句话主线 + 阅读信息框，无 QUOTE、无"本文看点"；章节间用组件 4 细线分隔；每 300–400 字一个视觉断点；一篇只有一个 END + 一个留言关注区；文末顺序固定：`正文 → END → 留言关注区 → 引用来源（紧凑附录，全文最后）`

---

## 视觉层级（3 层递进）

| 层级 | 样式 | 用途 | 频率 |
|------|------|------|------|
| **锚点层** | 正红加粗 7c / 红色风险提醒 9b | 最关键结论、风险提醒 | 全篇 ≤3 处红色强调 |
| **标记层** | 深炭加粗 7a/7d / 红底标签 7b | 判断、结论、关键数字 | 每段 0~2 处，名词术语不标 |
| **容器层** | 清单 11 / 卡片 12 / 引用 8 / 提示 9 | 结构化信息与节奏断点 | 每 300–400 字一处 |

**克制原则**：红色强调全篇 ≤3 处共享配额；全文不用下划线；浅红/浅灰底仅用于信息框 / 引用 / 提示，正文纯白；表格按 345px 设计；不用四周虚线框。

---

## 文章类型 → 组件组合配方

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| 法治时评 / 热点解读 | 正文6 + 正红竖条金句8a + 红色风险提醒9b | 深炭加粗、红底标签7b |
| 维权指南 / 操作步骤 | STEP 标签组10 + ordered-list 11a | 深炭提示9a、NOTE 9c |
| 普法科普 / 法律常识 | pill-list 11b + 数据卡12 + 浅底引用8b | 红底标签7b |
| 案例分析 | CASE 标签组10 + 浅底引用8b（判决原文）+ 正文6 | 数据卡12、红色警示9b |
| 数据复盘 / 报告 | 数据卡12 + 表格12 + ordered-list 11a | 深炭提示9a |

所有类型共用：一句话主线 2a + 阅读信息框 2b + 红块编号章节 5 + END 15 + 留言关注区 16。**组件 3 一律不用。**

---

## Markdown → 法治朱白排版 映射规则

| Markdown 元素 | 对应组件 | 说明 |
|---|---|---|
| `# 标题` | 不使用 | 公众号标题在平台设置 |
| 开头 `> 引言` / 首段判断句 | 组件 2a + 2b | 不生成 QUOTE 卡、不署名 |
| `## 章节标题` | 组件 5 红块编号 + 深炭标题 | 01/02…，末章"结语" |
| `### 子标题` | 组件 6b 正红左竖条小标题 | |
| 普通段落 | 组件 6 | 每段 ≤100 字；只加粗判断/结论/数字/风险 |
| `**加粗**` / `==高亮==` | 组件 7a 深炭加粗 | 禁止下划线 |
| `<u>下划线</u>` / `++文字++` | 组件 7d 深炭加粗 | 一律转加粗 |
| `~~删除线~~` | `text-decoration:line-through` + 辅助灰字 | |
| 行内 `` `code` `` | 组件 7e 行内代码 | |
| `> 引用段落` | 组件 8a / 8b | 法条、判决原文用 8b |
| 核心金句 | 组件 8a 正红竖条 | 每 300–400 字一个断点 |
| 操作步骤 / 案例 / 要点 | 组件 10 STEP/CASE/NUMBER | |
| ` ``` 代码块 ``` ` | 通用库 1a/1b（左竖条换 #C8102E） | 每行一个 `<p style="margin:0">` |
| 并列要点 | 组件 11b pill-list | |
| `1. 2. 3.` 编号列表 | 组件 11a ordered-list | |
| 数据展示 | 组件 12 数据卡 | |
| Markdown 表格 | 组件 12 表格（345px） | 12px + 紧 padding；放不下转卡片 |
| 注意 / 风险 | 组件 9a/9b/9c | 风险提醒用正红加粗 ≤3 处 |
| 行内标签 | 组件 13 标签胶囊 | 深炭描边默认 |
| `---` | 组件 4 分割线 | |
| `![](图片)` | 组件 14 图片容器（100% 宽） | 纯装饰图不排 |
| 文末 | 组件 15 END + 16 留言关注区 | 不写三连/人名 引用来源用通用库 4c 紧凑清单排最后 |
</content>
</invoke>
