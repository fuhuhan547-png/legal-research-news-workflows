# 公众号排版组件库 —— 石墨极简

> **使用说明**：本组件库为「石墨极简（Graphite Minimal）」主题（经典编辑风的极简变体），所有组件使用**内联样式**，可直接复制粘贴到微信公众号编辑器。
>
> **用户硬规则优先**：必须遵守 SKILL.md 开头「用户排版硬规则」现行版本（条目数以该节为准）。本库中**组件 2 为开篇一句话主线 + 阅读信息框**（不再有 QUOTE 引言卡）、**组件 3 已停用**（不生成"本文看点"）、**组件 6/7 只用加粗禁止下划线**、**组件 12 表格须 345px 内可读**、**组件 14 图片统一 100% 容器宽**、**组件 16 为结尾留言关注区**。 **引用来源用通用库第四节紧凑清单（11–12px、行高 1.35–1.45、条目间距 ≤6px），排在留言关注区之后、全文最末尾；严禁把互动区放到引用来源后面。**
> 【2026-12-13 修订生效】以 SKILL.md「用户排版硬规则」为准：正文不加粗、不加下划线；不生成 END；不生成文末留言/关注引导；全文表格 2–3 个、字号 14px 起；结尾顺序为 正文 → 引用来源附录 → 免责声明。本库下方如有与上述冲突的组件描述，按硬规则改写后再用。
>
> **设计风格**：石墨灰 + 纯白 + 几何细线 + 超大留白。克制的现代极简排版，几乎无色块，以 1px 细线与大间距建立秩序感。正文判断与结论用深炭加粗标记，超大水印编号章节、紧凑阅读信息框、几何互动区的编辑骨架，气质极简克制、留白理性。适合设计、科技评论、专业观点、高端品牌类文章。
>
> **公众号平台限制须知**：
> - ❌ 不支持 `<style>`/`<script>`、CSS class/id/`<div>`、`position:fixed/absolute/sticky`、`float`、`@media`/`@keyframes`、`display:grid`、CSS 变量 `var(--x)`
> - ✅ 支持内联 `style`、`display:flex`（有限）、`linear-gradient`、`border-radius`、`box-shadow`、`position:relative`、`<section>/<p>/<span>/<strong>/<img>` 等基础标签
> - font-size ≤ 24px；正文强调只用深炭加粗 / 左竖条 / 小标签，**不用下划线、不用四周虚线框**（dashed）
>
> **WeChat 兼容铁律**（本主题组件全部已按此写好，改动时必须遵守）：
> - 所有"装饰性空元素"（细线分割线、END 短线、水印编号旁装饰、数据卡分隔、时间线竖线）**必须在内部放 `<span leaf=""><br></span>` 占位**，否则微信会剥掉样式
> - **不要把 `font-size`/`border-bottom` 打在 `<strong>` 上**，也不要在同一个 `<p>` 里混多个不同 `font-size`——微信编辑器会自动"纠正"导致样式被重写。正确做法：拆成多个 `<p>`，每个 `<p>` 只有一个字号；高亮样式统一挂在外层 `<span>` 上
> - 不用 `position:absolute` 做划线/高亮，删除线用 `text-decoration:line-through`
> - 结构化区域（如图片说明、水印编号旁标签）没有内容时**整块删掉**，不留空 section

---

## 设计变量速查表

```
主色（石墨灰）：   #52525B（正文色 / 标签描边）
标题色（深炭）：   #27272A（加粗强调专用色）
深灰强调：         #3F3F46
辅助文字色：       #A1A1AA（署名 / 说明 / 编号小字）
次要文字色：       #71717A
极细线色：         #E4E4E7（分割线 / 边框 / 大号水印编号）
标签底色：         #F4F4F5（关键词标签底）
极浅灰底：         #FAFAFA（引用块 / 目录卡 / 提示块，正文底保持纯白）
纯白底：           #FFFFFF
强调色（暖橙）：   #F97316（全篇 ≤3 处，仅用于锚点点睛）
正文字号：         15px（不可改）
行高：             1.8
字间距：           0.3px
最大宽度：         677px
内容区边距：       0 10px（左右各 10px）
章节间距：         56px（后续章节 margin-top）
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

> **硬规则**：不出现 `QUOTE` 标签、不署名、不自拟金句。主线句必须**取自原文**的判断句/结论句（中长文必填），作用是让读者第一眼知道"这篇要解决什么问题"。
>
> **2a 一句话主线**：纯白底 + 上下 1px 细线 + 深炭判断句；关键结论用深炭加粗（**禁止下划线**），不加引号、不加作者落款。
>
> **2b 阅读信息框**：主线句下方的极浅灰紧凑框，显示实际统计的**全文字数**与**预计阅读时长**（400–500 字/分钟，取整）。

**2a 一句话主线**：

```html
<section style="margin:10px 10px 20px;padding:26px 24px 22px;border-top:1px solid #E4E4E7;border-bottom:1px solid #E4E4E7;background:#FFFFFF;">
  <p style="font-size:18px;font-weight:700;color:#000000;margin:0;line-height:1.7;letter-spacing:0.5px;">
    <span leaf="">{{原文中的一句话主线}}</span>
    <strong style="color:#000000;"><span leaf="">{{需要着重的判断句}}</span></strong>
    <span leaf="">{{主线收尾}}</span>
  </p>
</section>
```

**2b 阅读信息框**：

```html
<section style="background:#FAFAFA;border:1px solid #E4E4E7;padding:12px 16px;margin:0 10px 32px;">
  <p style="font-size:13px;color:#000000;margin:0;line-height:1.7;">
    <span leaf="">全文约 {{字数}} 字，预计阅读时长 {{分钟}} 分钟。</span>
  </p>
</section>
```

> 若原文开头本身带有「全文约 X 字，预计阅读时长 X 分钟」这类说明，直接沿用原文句子，不必另行改写；没有则按实际统计填写。

---

## 组件 3 【已停用】前言导读区域（本文看点）

> **硬规则 4：不生成本组件。** 无论文章多少章，都不输出"本文看点 / 导读 / 目录"卡片。此处仅保留历史编号，避免与配方表编号错位；实际排版时直接跳过组件 3。
>
> 替代方案：开篇用组件 2a 一句话主线 + 2b 阅读信息框；章节节奏靠组件 5 水印编号标题与组件 4 细线建立。

---

## 组件 4 章节分割线（1px 石墨细线）

> 无渐变、无颜色变化，单纯 1px 横向石墨极细线，两侧超大留白，呼吸感即来自此。

```html
<section style="padding:0 10px;">
  <section style="height:1px;background:#E4E4E7;margin:0;">
    <span leaf=""><br></span>
  </section>
</section>
```

---

## 组件 5 章节标题（超大水印编号 + 标题 + 细线）

> 核心特征：极大号石墨灰水印数字（作为背景层视觉锚）+ 英文小标签 + 深炭标题 + 底部 1px 细线。编号大字非常"现代极简"。第一章 `margin-top:16px`，后续章节 `margin-top:56px`。

```html
<section style="margin-top:56px;margin-bottom:32px;padding:0 10px;">
  <section style="position:relative;padding-bottom:20px;border-bottom:1px solid #E4E4E7;">
    <p style="font-size:48px;font-weight:900;color:#000000;margin:0;line-height:1;letter-spacing:-2px;">
      <span leaf="">01</span>
    </p>
    <section style="margin-top:-8px;">
      <p style="font-size:10px;color:#000000;font-weight:500;letter-spacing:3px;margin:0 0 6px;text-transform:uppercase;">
        <span leaf="">{{ENGLISH TAG}}</span>
      </p>
      <h3 style="font-size:20px;font-weight:800;color:#000000;margin:0;letter-spacing:0.5px;line-height:1.4;">
        <span leaf="">{{中文章节标题}}</span>
      </h3>
    </section>
  </section>

  <!-- 本章节正文内容放在这里 -->

</section>
```

**结语章节变体**（编号用 `∞` 替代数字，契合极简的无限循环意象，英文标签用 `THE END` / `EPILOGUE`）：

```html
<p style="font-size:48px;font-weight:900;color:#000000;margin:0;line-height:1;letter-spacing:-2px;">
  <span leaf="">∞</span>
</p>
```

> **说明**：大号编号字颜色为 `#E4E4E7`（与细线同色），仅作几何形态装饰，不抢正文视觉；深炭标题叠在其下方，层次分明。此处 `position:relative` 在微信公众号被允许（仅 fixed/absolute/sticky 被禁）。

---

## 组件 6 正文段落

> **关键规则**：单段 ≤100 字（手机约 5 行），超过按语义拆成多个 `<p>`，不用空行撑开。强调**只用深炭加粗（组件 7a）**，**禁止任何下划线**；只强调判断句、结论、关键数字、风险提醒，不强调名词解释与术语。

**基础段落**：

```html
<p style="margin-bottom:22px;font-size:15px;line-height:1.8;text-align:justify;color:#000000;letter-spacing:0.3px;">
  <span leaf="">{{正文内容}}</span>
</p>
```

**带加粗判断句的段落**：

```html
<p style="margin-bottom:22px;font-size:15px;line-height:1.8;text-align:justify;color:#000000;letter-spacing:0.3px;">
  <span leaf="">{{前半句}}</span>
  <strong style="color:#000000;"><span leaf="">{{判断句或结论}}</span></strong>
  <span leaf="">{{后半句}}</span>
</p>
```

**标记原则**：每段 0–2 处加粗，短语 4–15 字；只标结论、判断、关键数字、风险提醒；整段无要点就不标；列表项里的关键判断同样处理。

---

## 组件 6b 子标题（`###` 小节标题）

> `###` 子标题用石墨左竖条 + 深炭标题，**不套用组件 5 的水印编号章节样式**（水印编号只给 `##`）。竖条 3px 石墨灰，贴合极简气质。

```html
<p style="font-size:15px;font-weight:800;color:#000000;margin:28px 0 14px;padding-left:12px;border-left:3px solid #52525B;line-height:1.4;">
  <span leaf="">{{子标题}}</span>
</p>
```

---

## 组件 7 正文强调样式（只用加粗）

> **核心理念**：几乎全灰阶，橙色只在真正关键的锚点出现（全篇 ≤3 处总配额）。**全文禁止下划线**；7d / 7f 槽位已改为加粗变体，保留编号只为与配方表兼容。
>
> **优先级**：① 7a / 7d 深炭加粗（正文默认，只标判断句、结论、关键数字、风险提醒）→ ② 7b 极浅灰底深炭字标签（每篇 2~4 个）→ ③ 7c 极浅灰背景（次要）→ ④ 7e 荧光笔（偶尔长句强调）→ ⑤ 7f 橙色加粗（全篇最强锚点，总计 ≤3 处）

### 7a. 加粗强调

普通/深炭加粗（默认，绝大部分加粗用这个）：

```html
<strong style="color:#000000;"><span leaf="">深炭加粗强调</span></strong>
```

橙色加粗（仅限极少数关键锚点，全篇 ≤3 处总配额）：

```html
<strong style="color:#000000;"><span leaf="">橙色加粗锚点</span></strong>
```

### 7b. 极浅灰底深炭字标签（核心概念，每篇 2~4 个）

```html
<span style="background:#F4F4F5;color:#000000;padding:2px 7px;border-radius:3px;font-weight:700;font-size:14px;"><span leaf="">关键词标签</span></span>
```

### 7c. 极浅灰背景高亮（次要关键词）

```html
<span style="background:#F4F4F5;padding:1px 6px;border-radius:2px;font-weight:600;color:#000000;"><span leaf="">浅灰背景关键词</span></span>
```

### 7d. 深炭加粗（原下划线槽位，已改用加粗）

```html
<strong style="color:#000000;"><span leaf="">判断句或结论</span></strong>
```

> 7d 过去是石墨下划线，**现已停用下划线写法**；遇到映射规则指向 7d 时一律输出上面的深炭加粗。

### 7e. 荧光笔效果（偶尔用于长句强调，底部 40% 极浅灰高亮）

```html
<span style="background:linear-gradient(180deg,transparent 60%,#E4E4E7 60%);font-weight:700;color:#000000;"><span leaf="">荧光笔效果的重要长句</span></span>
```

### 7f. 橙色加粗（点睛锚点，全篇 ≤3 处）

```html
<strong style="color:#000000;"><span leaf="">最关键的结论或风险提醒</span></strong>
```

### 7g. 行内代码

```html
<span style="background:#F4F4F5;color:#000000;padding:2px 6px;border-radius:4px;font-family:'SF Mono',Consolas,Monaco,monospace;font-size:14px;"><span leaf="">code</span></span>
```

---

## 组件 8 引用高亮块（4 种变体）

### 8a. 石墨竖条金句引用（视觉焦点最强，核心金句）

> 左侧 3px 石墨灰竖条 + 大留白 + 深炭字，无底色，靠竖条与缩进建立层级，呼吸感极强。

```html
<section style="border-left:3px solid #52525B;padding:16px 0 16px 24px;margin:0 10px 28px;">
  <p style="font-size:16px;font-weight:700;color:#000000;margin:0;line-height:1.7;letter-spacing:0.5px;">
    <span leaf="">「{{核心观点或关键金句}}」</span>
  </p>
</section>
```

### 8b. 极浅灰底内容引用块（Prompt / 引用内容）

> 极浅灰底 + 1px 细线边框，用于展示 Prompt、引用内容、示例等较长内容。

```html
<section style="background:#FAFAFA;border:1px solid #E4E4E7;padding:20px 22px;margin:0 10px 28px;">
  <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:2px;font-weight:500;">
    <span leaf="">REFERENCE</span>
  </p>
  <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;text-align:justify;">
    {{引用内容，可含 7a 深炭加粗等内联样式，禁止下划线}}
  </p>
</section>
```

### 8c. 辅助色竖条轻量旁注（个人吐槽 / 补充说明）

> 极细辅助灰竖条 + 小号文字，用于轻量旁注、作者旁白，不抢主文视觉。

```html
<section style="border-left:2px solid #E4E4E7;padding:12px 0 12px 20px;margin:0 10px 24px;">
  <p style="font-size:13px;color:#000000;margin:0;line-height:1.8;text-align:justify;">
    <span leaf="">{{轻量旁注内容}}</span>
  </p>
</section>
```

### 8d. 居中金句分隔（章节间的过渡金句）

> 上下 1px 细线 + 居中深炭字，用于章节之间的过渡金句。

```html
<p style="font-size:15px;margin:0 10px 24px;text-align:center;color:#000000;font-weight:700;letter-spacing:1px;border-top:1px solid #E4E4E7;border-bottom:1px solid #E4E4E7;padding:14px 10px;">
  <span leaf="">{{居中金句}}</span>
</p>
```

---

## 组件 9 提示 / 警示条（3 种变体）

### 9a. 石墨竖条提示条（默认，重要提醒 / 核心结论）

> 石墨竖条 + 深炭文字，无背景色，极简提醒。

```html
<section style="border-left:3px solid #27272A;padding:14px 0 14px 22px;margin:0 10px 24px;">
  <p style="font-size:14px;font-weight:700;color:#000000;margin:0;line-height:1.8;">
    <span leaf="">{{重要提示或核心结论}}</span>
  </p>
</section>
```

### 9b. 橙色竖条提示条（强调，全篇 ≤3 处配额共享）

> 橙色竖条 + 深炭文字，无背景色，是橙色在正文中最自然的出现方式。

```html
<section style="border-left:3px solid #F97316;padding:14px 0 14px 22px;margin:0 10px 24px;">
  <p style="font-size:14px;font-weight:700;color:#000000;margin:0;line-height:1.8;">
    <span leaf="">{{最需要引起注意的内容}}</span>
  </p>
</section>
```

### 9c. 踩坑提示（极浅灰底，风险 / 注意事项，内容量大时）

> 极浅灰底 + 顶部深炭细线 + 多行内容，适合提示内容较多时。

```html
<section style="background:#FAFAFA;border-top:2px solid #27272A;padding:18px 22px;margin:0 10px 24px;">
  <p style="font-size:11px;color:#000000;margin:0 0 10px;letter-spacing:2px;font-weight:500;">
    <span leaf="">NOTE</span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.8;">
    <span leaf="">{{较多的提示内容}}</span>
  </p>
</section>
```

---

## 组件 10 内容标签组（STEP / SKILL / TOOL / CASE）

> 教程用 STEP、盘点用 SKILL/TOOL、案例用 CASE。深炭实底编号标签 + 标题，极简克制。

### 10a. step-label（教程步骤）

```html
<section style="margin-bottom:22px;">
  <section style="display:flex;align-items:center;gap:8px;margin-bottom:10px;">
    <span style="display:inline-block;background:#27272A;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:3px;letter-spacing:0.5px;"><span leaf="">STEP 01</span></span>
    <span style="font-size:15px;font-weight:800;color:#000000;"><span leaf="">{{步骤标题}}</span></span>
  </section>
  <p style="font-size:15px;margin:0 0 16px;color:#000000;line-height:1.8;text-align:justify;">
    {{步骤内容}}
  </p>
</section>
```

`STEP 01` 可替换为 `SKILL 1`、`TOOL 摄像机`、`CASE 01`（盘点/案例场景）；盘点次级层次可把编号标签底色改极浅灰 `#F4F4F5` + 字 `#27272A`。

### 10b. skill/tool-label（盘点编号标签）

```html
<section style="margin-bottom:22px;">
  <section style="display:flex;align-items:center;gap:8px;margin-bottom:10px;">
    <span style="display:inline-block;background:#27272A;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:3px;letter-spacing:0.5px;"><span leaf="">SKILL 1</span></span>
    <span style="font-size:15px;font-weight:800;color:#000000;"><span leaf="">{{名称}}</span></span>
  </section>
</section>
```

`SKILL 1` 可替换为 `TOOL 摄像机` 等。

### 10c. tool-card（工具 / 条目说明卡，极简线框版）

```html
<section style="border:1px solid #E4E4E7;padding:16px 20px;margin:0 10px 24px;">
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.8;">
    {{条目说明内容}}
  </p>
</section>
```

---

## 组件 11 列表组件

### 11a. ordered-list（石墨圆标数字编号列表）

```html
<section style="margin-bottom:24px;">
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#27272A;color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">1</span></span>
    <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;flex:1;"><span leaf="">{{列表项内容}}</span></p>
  </section>
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#27272A;color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">2</span></span>
    <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;flex:1;"><span leaf="">{{列表项内容}}</span></p>
  </section>
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:12px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;background:#27272A;color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">3</span></span>
    <p style="font-size:15px;color:#000000;margin:0;line-height:1.8;flex:1;"><span leaf="">{{列表项内容}}</span></p>
  </section>
</section>
```

### 11b. pill-list（无序要点，石墨圆点前缀 + 说明）

```html
<section style="margin-bottom:14px;">
  <p style="margin:0 0 6px;">
    <span style="display:inline-block;font-size:14px;font-weight:700;color:#000000;background:#F4F4F5;padding:3px 10px;border-radius:999px;"><span style="display:inline-block;width:6px;height:6px;background:#52525B;border-radius:50%;margin-right:5px;vertical-align:middle;"><span leaf=""><br></span></span><span leaf="">{{要点标题}}</span></span>
  </p>
  <p style="font-size:14px;color:#000000;margin:0;line-height:1.7;text-align:justify;">
    <span leaf="">{{要点说明}}</span>
  </p>
</section>
```

### 11c. timeline（时间线 / 递进脉络，访谈经历、案例演进）

```html
<section style="display:flex;margin-bottom:24px;">
  <section style="display:flex;flex-direction:column;align-items:center;margin-right:16px;flex-shrink:0;">
    <section style="width:14px;height:14px;border-radius:50%;border:3px solid #52525B;background:#fff;margin-top:4px;"><span leaf=""><br></span></section>
    <section style="width:2px;background:#E4E4E7;flex:1;margin-top:4px;min-height:44px;"><span leaf=""><br></span></section>
  </section>
  <section style="flex:1;padding-bottom:12px;">
    <p style="margin:0 0 6px;font-size:15px;font-weight:800;color:#000000;"><span leaf="">{{节点标题}}</span></p>
    <p style="font-size:15px;margin:0;color:#000000;line-height:1.8;text-align:justify;">{{节点内容}}</p>
  </section>
</section>
```

最后一个节点去掉竖线段（删掉内层 `width:2px` 的 section）。

---

## 组件 12 数据 / 要点卡片组

### 两列数据卡（极简线框版）

```html
<section style="display:flex;margin:0 10px 28px;">
  <section style="flex:1;border:1px solid #E4E4E7;padding:22px 16px;margin-right:8px;text-align:center;">
    <p style="font-size:24px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;letter-spacing:-1px;"><span leaf="">{{数字}}</span></p>
    <p style="font-size:11px;color:#000000;margin:0;letter-spacing:1px;"><span leaf="">{{说明}}</span></p>
  </section>
  <section style="flex:1;border:1px solid #E4E4E7;padding:22px 16px;text-align:center;">
    <p style="font-size:24px;font-weight:900;color:#000000;margin:0 0 6px;line-height:1.2;letter-spacing:-1px;"><span leaf="">{{数字}}</span></p>
    <p style="font-size:11px;color:#000000;margin:0;letter-spacing:1px;"><span leaf="">{{说明}}</span></p>
  </section>
</section>
```

### 三列要点卡（顶部细线版）

```html
<section style="display:flex;margin:0 10px 28px;">
  <section style="flex:1;border-top:2px solid #27272A;padding:18px 12px 16px;margin-right:8px;">
    <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:1px;font-weight:500;"><span leaf="">01</span></p>
    <p style="font-size:13px;font-weight:700;color:#000000;margin:0 0 6px;line-height:1.4;"><span leaf="">{{要点标题}}</span></p>
    <p style="font-size:12px;color:#000000;margin:0;line-height:1.6;"><span leaf="">{{要点说明}}</span></p>
  </section>
  <section style="flex:1;border-top:2px solid #27272A;padding:18px 12px 16px;margin-right:8px;">
    <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:1px;font-weight:500;"><span leaf="">02</span></p>
    <p style="font-size:13px;font-weight:700;color:#000000;margin:0 0 6px;line-height:1.4;"><span leaf="">{{要点标题}}</span></p>
    <p style="font-size:12px;color:#000000;margin:0;line-height:1.6;"><span leaf="">{{要点说明}}</span></p>
  </section>
  <section style="flex:1;border-top:2px solid #27272A;padding:18px 12px 16px;">
    <p style="font-size:11px;color:#000000;margin:0 0 8px;letter-spacing:1px;font-weight:500;"><span leaf="">03</span></p>
    <p style="font-size:13px;font-weight:700;color:#000000;margin:0 0 6px;line-height:1.4;"><span leaf="">{{要点标题}}</span></p>
    <p style="font-size:12px;color:#000000;margin:0;line-height:1.6;"><span leaf="">{{要点说明}}</span></p>
  </section>
</section>
```

### 表格（真实数据表用，345px 内可读）

> **硬规则 14**：表格不得靠横向滑动才能读完。列多或单元格文字长时：字号降到 12px、padding 收到 `5px 6px`、允许单元格内换行（`word-break:break-all`）；仍放不下就**转成卡片 / 清单 / 对比块**表达，而不是留 `overflow-x:auto`。排完按 345px 容器宽自检。

```html
<section style="margin:0 0 24px;">
  <table style="width:100%;border-collapse:collapse;table-layout:fixed;font-size:12px;">
    <thead>
      <tr>
        <th style="background:#27272A;color:#fff;font-weight:700;padding:6px 7px;text-align:left;word-break:break-all;"><span leaf="">{{列标题}}</span></th>
        <th style="background:#27272A;color:#fff;font-weight:700;padding:6px 7px;text-align:left;word-break:break-all;"><span leaf="">{{列标题}}</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:6px 7px;border-bottom:1px solid #E4E4E7;color:#000000;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
        <td style="padding:6px 7px;border-bottom:1px solid #E4E4E7;color:#000000;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
      </tr>
      <tr>
        <td style="padding:6px 7px;border-bottom:1px solid #E4E4E7;color:#000000;background:#FAFAFA;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
        <td style="padding:6px 7px;border-bottom:1px solid #E4E4E7;color:#000000;background:#FAFAFA;word-break:break-all;line-height:1.6;"><span leaf="">{{内容}}</span></td>
      </tr>
    </tbody>
  </table>
</section>
```

---

## 组件 13 标签胶囊

石墨描边（默认）：

```html
<span style="display:inline-block;border:1px solid #A1A1AA;color:#000000;font-size:11px;font-weight:500;padding:2px 10px;border-radius:2px;margin-right:6px;letter-spacing:0.5px;"><span leaf="">标签名</span></span>
```

深炭实底（强调标签）：

```html
<span style="display:inline-block;background:#27272A;color:#FFFFFF;font-size:11px;font-weight:600;padding:2px 10px;border-radius:2px;margin-right:6px;letter-spacing:0.5px;"><span leaf="">标签名</span></span>
```

橙色描边（点睛标签，全篇 ≤3 处配额共享）：

```html
<span style="display:inline-block;border:1px solid #F97316;color:#000000;font-size:11px;font-weight:600;padding:2px 10px;border-radius:2px;margin-right:6px;letter-spacing:0.5px;"><span leaf="">核心标签</span></span>
```

---

## 组件 14 图片容器（统一 100% 容器宽）

> **硬规则 9 / 13**：全文图片只有一种宽度——`width:100%`，铺满容器，不留两侧白边；不得用 `max-width` 让小图保持原尺寸。每张图必须有功能（解释机制 / 呈现数据 / 承接结构 / 强化场景），纯装饰图删掉不排。

```html
<section style="border:1px solid #E4E4E7;padding:4px;margin:0 10px 8px;">
  <section style="margin:0;overflow:hidden;">
    <span leaf=""><img src="{{图片URL}}" style="width:100%;height:auto;display:block;margin:0;"></span>
  </section>
</section>
```

带说明文字时，图片容器 `margin-bottom` 保持 `8px`，其后加：

```html
<p style="font-size:12px;color:#000000;text-align:center;margin:0 10px 28px;letter-spacing:0.5px;">
  <span leaf="">— {{图片说明}}</span>
</p>
```

GIF 动图角标改极简描边胶囊：边框与字色用石墨主色 `#52525B`、背景透明。多行代码块用通用增量库 `common-components.md` 的 1a 深色 / 1b 浅色（左竖条换 `#52525B`），禁 `white-space:pre`。

---

## 组件 15 END 结尾分割线

> 纯几何，1px 细线 + 居中 "END" 字样，石墨灰，简洁收尾。

```html
<section style="padding:0 10px;">
  <section style="text-align:center;margin:0 0 36px;">
    <section style="display:flex;align-items:center;justify-content:center;">
      <span style="height:1px;width:48px;background:#E4E4E7;margin-right:16px;"><span leaf=""><br></span></span>
      <span style="font-size:10px;color:#000000;letter-spacing:4px;font-weight:500;"><span leaf="">END</span></span>
      <span style="height:1px;width:48px;background:#E4E4E7;margin-left:16px;"><span leaf=""><br></span></span>
    </section>
  </section>
</section>
```

---

## 组件 16 尾部留言关注区（唯一一处）

> **硬规则 15**：结尾邀请读者留言、关注，不写"点赞在看转发三连"、不写死人名、不放名片图占位。原文末尾已有互动段就沿用原文措辞。

```html
<section style="padding:0 10px 24px;">
  <section style="border-top:1px solid #E4E4E7;padding-top:28px;">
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

  <!-- 3. 前言正文（组件6 段落 × N，每段 ≤100 字，第一章之前的开场白） -->
  <!--    组件 3「本文看点」已停用：此处不生成任何目录/导读卡 -->

  <!-- 4. 第一章（组件5 章节标题，margin-top:16px） -->
  <!--    章内：组件6 正文（≤100 字/段）+ 6b 小标题 + 7 加粗 + 8 引用 + 9 结论框 + 11 清单 + 12 卡片/表格 + 14 图片 -->

  <!-- 5. 章节分割线（组件4）+ 第二章…第N章（组件5，margin-top:56px） -->

  <!-- 6. 结语章（组件5 变体：编号 ∞，英文 THE END） -->

  <!-- 7. END 分割线（组件15） -->

  <!-- 8. 尾部留言关注区（组件16，唯一一处） -->

</section>
```

**骨架铁律**：开篇只有一句话主线 + 阅读信息框，**没有 QUOTE 引言卡、没有"本文看点"导读**；章节之间用组件 4 石墨细线分隔；每 300–400 字一个视觉断点（小标题 / 图片 / 结论框 / 分隔线四选一）；一篇只有一个 END + 一个留言关注区；文末顺序固定：`正文 → END → 留言关注区 → 引用来源（紧凑附录，全文最后）`

---

## 视觉层级（3 层递进）

| 层级 | 样式 | 用途 | 频率 |
|------|------|------|------|
| **锚点层** | 橙色加粗 7f / 橙色竖条 9b / 深炭加粗 7a | 结论、判断、关键数字、风险提醒 | 全篇 ≤3 处橙色 |
| **标记层** | 深炭加粗 7a/7d（唯一强调手段）/ 极浅灰底标签 7b | 正文判断与结论，**禁止下划线** | 每段 0~2 处，名词术语不标 |
| **容器层** | 清单 11 / 卡片 12 / 对比块 / 结论框 9 / 石墨竖条 8x | 结构化信息与节奏断点 | 每 300–400 字一处 |

**克制原则**：
- 橙色（`#F97316`）全篇 ≤3 处，所有橙色使用共享此配额
- **全文不用下划线**：过去的石墨下划线 7d 已改为深炭加粗；原文的下划线标记也转加粗
- 极浅灰底（`#FAFAFA`）仅用于阅读信息框、引用块、提示块，正文底色保持纯白；目录卡已停用
- 数据卡片用线框而非色块，表格按 345px 内可读设计
- 章节编号是超大水印灰字，装饰性而非功能性；引用/提示统一用左竖条 + 大留白，**不用四周虚线框**（dashed）

---

## 文章类型 → 组件组合配方

按 SKILL.md 第 3 步判定的文章类型选配方；核心组件构成本篇排版主旋律，点缀组件按内容出现处使用，一篇文章点缀组件种类 ≤3，避免花哨。

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| 观点/深度分析 | 正文6 + 石墨竖条金句8a + 居中金句8d | 极浅灰引用8b、辅助竖条旁注8c |
| 教程/操作指南 | step-label 10a + 代码块（通用库1a）+ ordered-list 11a | 石墨提示9a、tool-card 10c |
| 盘点/工具清单 | skill/tool-label 10b + tool-card 10c + pill-list 11b | 数据卡12、标签胶囊13 |
| 访谈/人物特稿 | 正文6 + 石墨竖条金句8a（引语）+ timeline 11c（经历脉络） | 居中金句8d、辅助竖条旁注8c |
| 数据复盘/报告 | 数据卡12（两列/三列）+ 表格12 + ordered-list 11a | 石墨提示9a、荧光笔7e |
| 生活/情感随笔 | 正文6 + 居中金句8d + 辅助竖条旁注8c | 石墨竖条金句8a（少量） |
| 案例实战 | case-label 10a / timeline 11c + step-label 10a | 极浅灰引用8b、踩坑提示9c |

所有类型共用固定结构：一句话主线 2a + 阅读信息框 2b + 水印编号章节 5 + END 15 + 留言关注区 16。**组件 3（本文看点）一律不使用。**

---

## Markdown → 石墨极简排版 映射规则

| Markdown 元素 | 对应组件 | 说明 |
|---|---|---|
| `# 标题` | 不使用 | 公众号文章标题在平台设置 |
| 文章开头 `> 引言金句` / 首段判断句 | 组件 2a 一句话主线 + 2b 阅读信息框 | **不生成 QUOTE 引言卡、不署名**；主线句取自原文 |
| `## 章节标题` | 组件 5 超大水印编号 + 标题 | 自动编号 01/02…，末章 ∞ + THE END |
| `### 子标题` | 组件 6b 石墨左竖条小标题 | 不套水印编号章节样式 |
| 普通段落 | 组件 6 正文段落 | 每段 ≤100 字；只加粗判断/结论/关键数字/风险 |
| `**加粗文字**` | 组件 7a 深炭加粗（默认）/ 橙色加粗（锚点 ≤3） | 深炭加粗为主 |
| `==高亮文字==` | 组件 7b 极浅灰底深炭字标签 | 核心概念 |
| `<u>下划线</u>` / `++文字++` | 组件 7d 深炭加粗 | **禁止下划线**，一律转加粗 |
| `~~删除线~~` | `text-decoration:line-through` + 辅助灰字 | 被淘汰概念 |
| 行内 `` `code` `` | 组件 7g 行内代码 | |
| `> 引用段落`（金句） | 组件 8a 石墨竖条金句 | 核心金句，无底色 |
| `> 引用段落`（内容块） | 组件 8b 极浅灰底引用块 | 有 REFERENCE 标签行 |
| `> 引用段落`（旁注） | 组件 8c 辅助色竖条轻量旁注 | 极细辅助灰竖条 |
| 核心金句 | 组件 8a / 8d 居中金句 | 视觉焦点，每 300–400 字一个断点 |
| 操作步骤 | 组件 10a step-label | STEP 01/02… |
| 技能/工具清单 | 组件 10b skill/tool-label + 10c tool-card | |
| 案例/经历脉络 | 组件 10a case-label / 11c timeline | |
| Prompt 提示词 | 组件 8b 极浅灰引用块 / 通用库 1a（长多行） | |
| ` ``` 多行代码块 ``` ` | 通用库 1a 深色 / 1b 浅色（左竖条换 #52525B） | 每行一个 `<p style="margin:0">` |
| 并列要点 | 组件 11b pill-list | 优先清单表达 |
| `1. 2. 3.` 编号列表 | 组件 11a ordered-list | 石墨圆标 |
| 数据展示 | 组件 12 数据/要点卡片组 | 线框版，深炭大号数字 |
| Markdown 表格 | 组件 12 表格（345px 内可读） | 12px + 紧 padding + 换行；放不下转卡片 |
| 注意/警告 | 组件 9a 石墨提示 / 9b 橙色提示 / 9c 踩坑提示 | 风险提醒用加粗 |
| 行内标签 | 组件 13 标签胶囊 | 石墨描边默认 |
| `---` | 组件 4 章节分割线 | 1px 石墨极细线，作视觉断点 |
| `![](图片)` | 组件 14 图片容器（100% 宽） | 全篇统一宽度，纯装饰图不排 |
| 文末 | 组件 15 END + 16 留言关注区 | **不写三连/人名**，邀请留言关注 引用来源用通用库 4c 紧凑清单排最后 |
</content>
</invoke>
