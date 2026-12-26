#!/usr/bin/env python3
"""390px 手机宽整页长图（headless Chrome/Edge 截图）＋ 双端溢出审计（--audit）。

两种用途：
  · 默认推荐 --audit：不截图、不出图片，在 345 / 390 / 677 固定宽容器下量横向溢出与超宽元素，
    输出纯文字 PASS/FAIL 报告 —— 用于硬规则 20 的双端自检，省掉截图与逐张看图；
  · 截图（不带 --audit）：按需生成 390px 整页长图（用户要长图、留档、或目视排查时）。
    对应硬规则第 6/20 条，公众号主流手机宽度。

用法:
    render_longshot.py <section.html | 预览页.html> [-o out.png]
        [--width 390] [--scale 2] [--theme 主题名] [--chrome 路径] [--json]
    render_longshot.py <section.html | 预览页.html> --audit [--widths 345,390,677] [--json]
        ↑ 只做双端溢出审计：不截图、不出图片，纯文字报告（省 token 的默认自检方式）

说明:
  · --audit 模式：headless 浏览器在 345 / 390 / 677 三个 CSS 宽度下分别量
    「文档是否横向滚动（scrollWidth > 视口）」「有没有元素右/左边界超出容器」，
    输出 PASS/FAIL 与超宽元素清单（标签 + 文字片段 + 超出像素）。退出码 0=全过、1=有溢出。
  · 输入是纯 section 片段：自动包一层 390px 宽的白底页面；
  · 输入是 wrap_preview.py 生成的预览页：自动抽取被标记的正文（单篇取
    <!--GZH_CONTENT_START-->…<!--GZH_CONTENT_END-->；画廊页配 --theme 取对应主题面板，
    不给 --theme 时取第一个主题），不把工具栏/标签/脚本截进去；
  · 找不到 Chrome/Edge 时退出码 2，并提示 --chrome 或环境变量 GZH_CHROME。
"""

import argparse
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CANDIDATE_NAMES = [
    "chrome", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "msedge", "microsoft-edge",
]


def find_chrome(explicit=None):
    if explicit:
        if os.path.isfile(explicit):
            return explicit
        return None
    for env in ("GZH_CHROME", "CHROME_PATH"):
        v = os.environ.get(env)
        if v and os.path.isfile(v):
            return v
    win_roots = [os.environ.get(k) for k in
                 ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    rels = [
        r"Google\Chrome\Application\chrome.exe",
        r"Microsoft\Edge\Application\msedge.exe",
    ]
    for root in win_roots:
        if not root:
            continue
        for rel in rels:
            p = os.path.join(root, rel)
            if os.path.isfile(p):
                return p
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if os.path.isfile(p):
            return p
    for name in CANDIDATE_NAMES:
        p = shutil.which(name)
        if p:
            return p
    return None


def extract_content(doc, theme=None, is_html_doc=False):
    """从预览页里取回干净正文；取不到就按原样处理。"""
    if "<!--GZH_CONTENT_START-->" in doc and "<!--GZH_CONTENT_END-->" in doc:
        s = doc.index("<!--GZH_CONTENT_START-->") + len("<!--GZH_CONTENT_START-->")
        e = doc.index("<!--GZH_CONTENT_END-->")
        body = doc[s:e]
        if 'class="gzh-pane' not in body:
            return body.strip()
    panes = re.findall(
        r'<div class="gzh-pane[^"]*"[^>]*data-theme="([^"]*)"[^>]*>(.*?)</div>',
        doc, re.S)
    if panes:
        pick = None
        if theme:
            for label, body in panes:
                if label == theme or theme in label:
                    pick = body
                    break
            if pick is None:
                print(f"⚠ 未找到主题「{theme}」，可选：" + "、".join(l for l, _ in panes),
                      file=sys.stderr)
                pick = panes[0][1]
        else:
            pick = panes[0][1]
        return pick.strip()
    return None


def build_shot_html(content, width):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  html,body{{margin:0;padding:0;background:#ffffff;-webkit-text-size-adjust:100%;}}
  .gzh-shot{{width:{width}px;max-width:{width}px;margin:0;padding:0;box-sizing:border-box;overflow:hidden;}}
</style>
</head>
<body>
<div class="gzh-shot" id="gzh-shot">
{content}
</div>
<script>
  window.addEventListener('load', function(){{
    setTimeout(function(){{
      var el = document.getElementById('gzh-shot');
      var h = Math.max(el.scrollHeight, Math.ceil(el.getBoundingClientRect().height));
      document.documentElement.setAttribute('data-shot-height', String(h));
    }}, 60);
  }});
</script>
</body>
</html>
"""


def chrome_base(chrome, profile, scale):
    return [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--no-first-run", "--no-default-browser-check", "--disable-extensions",
            f"--force-device-scale-factor={scale}", f"--user-data-dir={profile}"]


AUDIT_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  html,body{{margin:0;padding:0;background:#ffffff;-webkit-text-size-adjust:100%;}}
  .gzh-shot{{width:{width}px;max-width:{width}px;margin:0;padding:0;box-sizing:border-box;}}
</style>
</head>
<body>
<div class="gzh-shot" id="gzh-shot">
{content}
</div>
<script>
window.addEventListener('load', function(){{
  setTimeout(function(){{
    var EXPECT = {width};
    var root = document.getElementById('gzh-shot');
    // 无头浏览器窗口有最小宽度（约 500px），窗口开不到 345/390，所以布局以
    // 强制宽 {width}px 的容器为准，溢出也相对容器右边界来量，而不是相对视口。
    var cr = root.getBoundingClientRect();
    var out = {{
      width: EXPECT,
      containerWidth: Math.round(cr.width * 10) / 10,
      viewport: window.innerWidth,
      scrollWidth: root.scrollWidth,
      offenders: [],
      overflowElements: 0
    }};
    var els = root.querySelectorAll('*');
    for (var i = 0; i < els.length; i++) {{
      var el = els[i];
      var r = el.getBoundingClientRect();
      if (r.width < 0.5 && r.height < 0.5) continue;
      var over = r.right - cr.right;
      var leftOut = cr.left - r.left;
      var bad = (over > 0.6) || (leftOut > 0.6);
      if (!bad) continue;
      out.overflowElements++;
      // 只记链上最外层的超宽元素（根因），避免父子重复计数
      var pr = el.parentElement ? el.parentElement.getBoundingClientRect() : null;
      var parentBad = pr && (pr.right - cr.right > 0.6 || cr.left - pr.left > 0.6);
      if (parentBad) continue;
      if (out.offenders.length < 8) {{
        var tag = el.tagName.toLowerCase();
        var label = tag;
        if (tag === 'table' || tag === 'img' || tag === 'section' || tag === 'p') {{
          label = tag;
        }}
        out.offenders.push({{
          tag: label,
          over: Math.round((over > 0.6 ? over : leftOut) * 10) / 10,
          width: Math.round(r.width * 10) / 10,
          text: (el.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 36)
        }});
      }}
    }}
    out.ok = (Math.abs(out.containerWidth - EXPECT) <= 1.5)
             && (out.scrollWidth <= Math.ceil(EXPECT) + 1)
             && (out.overflowElements === 0);
    var pre = document.createElement('pre');
    pre.id = 'gzh-audit';
    pre.textContent = JSON.stringify(out);
    document.body.appendChild(pre);
  }}, 120);
}});
</script>
</body>
</html>
"""


def _prepare_content(doc, theme):
    """把输入（section 片段 / 预览页 / 整页）统一成可包进审计壳的正文。"""
    content = extract_content(doc, theme)
    if content is None and not re.search(r"<html\b|<!doctype", doc, re.I):
        content = doc.strip()
    return content


def audit_one(chrome, content, width, timeout=120):
    """在指定 CSS 宽度下加载正文，返回溢出审计字典。"""
    temp_dir = tempfile.mkdtemp(prefix="gzh_audit_")
    try:
        profile = os.path.join(temp_dir, "profile")
        os.makedirs(profile, exist_ok=True)
        page = os.path.join(temp_dir, "audit.html")
        if content is not None:
            open(page, "w", encoding="utf-8").write(AUDIT_HTML.format(width=width, content=content))
            url = Path(page).as_uri()
        else:
            url = Path(page).as_uri()
        base = chrome_base(chrome, profile, 1)
        r = run(base + [f"--window-size={width},1000",
                        "--virtual-time-budget=4000", "--dump-dom", url],
                timeout=timeout)
        dom = r.stdout.decode("utf-8", "replace")
        m = re.search(r'<pre id="gzh-audit">(.*?)</pre>', dom, re.S)
        if not m:
            return {"width": width, "ok": False,
                    "error": "未取到审计结果（浏览器未执行脚本或页面结构异常）"}
        data = json.loads(html_lib.unescape(m.group(1)))
        data["ok"] = bool(data.get("ok"))
        return data
    except Exception as e:  # noqa: BLE001
        return {"width": width, "ok": False, "error": str(e)}
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def run_audit(args, doc, chrome):
    widths = [int(w) for w in str(args.widths).replace("，", ",").split(",") if w.strip()]
    content = _prepare_content(doc, args.theme)
    if content is None:
        print("✗ 无法从输入抽取正文：--audit 请对「干净正文 section.html」或「_预览.html」运行。",
              file=sys.stderr)
        sys.exit(2)
    results = []
    for w in widths:
        results.append(audit_one(chrome, content, w, timeout=args.timeout))

    all_ok = all(r.get("ok") for r in results)
    if args.json:
        print(json.dumps({"ok": all_ok, "widths": results}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            w = r.get("width")
            if r.get("error"):
                print(f"✗ {w}px 审计失败：{r['error']}")
                continue
            flag = "✓ PASS" if r.get("ok") else "✗ FAIL"
            print(f"{flag}  {w}px：容器 {r.get('containerWidth')}px / scrollWidth {r.get('scrollWidth')}，"
                  f"超出容器 {r.get('overflowElements', 0)} 处（根因 {len(r.get('offenders', []))} 个）")
            for o in r.get("offenders", []):
                print(f"    · <{o.get('tag')}> 超出 {o.get('over')}px（宽 {o.get('width')}px）"
                      f"「{o.get('text', '')}」")
        if all_ok:
            print("→ 双端纵向自检通过：无横向滚动、无元素超出容器。可直接进入交付；"
                  "不需要截图逐张目视。")
        else:
            print("→ 按硬规则 20 修超宽元素（常见：表格缺 table-layout:fixed / 图片缺 max-width:100% / "
                  "正文段落写了 letter-spacing / 并排用了 flex），修完复跑 --audit。")
    sys.exit(0 if all_ok else 1)


def run(cmd, timeout=120):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=timeout)


def main():
    ap = argparse.ArgumentParser(description="390px 整页长图 / 双端溢出审计（--audit）")
    ap.add_argument("input", help="section.html 或 预览页.html")
    ap.add_argument("-o", "--out", help="输出 PNG（默认 <输入名>_长图_<宽度>.png）")
    ap.add_argument("--width", type=int, default=390, help="CSS 像素宽（默认 390）")
    ap.add_argument("--scale", type=int, default=2, choices=[1, 2, 3], help="设备像素比（默认 2）")
    ap.add_argument("--theme", help="画廊预览页里要截的主题名（不填取第一个）")
    ap.add_argument("--chrome", help="Chrome/Edge 可执行文件路径")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--audit", action="store_true",
                    help="双端溢出审计：不截图，只输出 345/390/677 下的数值报告")
    ap.add_argument("--widths", default="345,390,677",
                    help="配合 --audit 的宽度列表（默认 345,390,677）")
    ap.add_argument("--timeout", type=int, default=120, help="单次 chrome 超时秒数")
    args = ap.parse_args()

    if not os.path.isfile(args.input):
        print(f"✗ 找不到文件: {args.input}", file=sys.stderr)
        sys.exit(2)
    chrome = find_chrome(args.chrome)
    if not chrome:
        print("✗ 未找到 Chrome/Edge。请安装浏览器，或用 --chrome 指定路径，"
              "或设置环境变量 GZH_CHROME。", file=sys.stderr)
        sys.exit(2)

    doc = open(args.input, encoding="utf-8", errors="replace").read()
    if args.audit:
        run_audit(args, doc, chrome)
        return
    out = args.out or (os.path.splitext(args.input)[0] + f"_长图_{args.width}.png")

    temp_dir = tempfile.mkdtemp(prefix="gzh_shot_")
    profile = os.path.join(temp_dir, "profile")
    os.makedirs(profile, exist_ok=True)
    shot_html = os.path.join(temp_dir, "shot.html")
    page_file = os.path.join(temp_dir, "source.html")

    content = extract_content(doc, args.theme)
    if content is None and not re.search(r"<html\b|<!doctype", doc, re.I):
        content = doc.strip()  # 纯 section 片段
    if content is not None:
        open(shot_html, "w", encoding="utf-8").write(build_shot_html(content, args.width))
        target_url = Path(shot_html).as_uri()
        page_is_wrapped = True
    else:
        # 普通整页 HTML：直接截，宽度交给窗口
        open(page_file, "w", encoding="utf-8").write(doc)
        target_url = Path(page_file).as_uri()
        page_is_wrapped = False

    base = chrome_base(chrome, profile, args.scale)
    # 1) 量高度：dump-dom 会执行脚本，读出 data-shot-height
    height = None
    if page_is_wrapped:
        try:
            r = run(base + [f"--window-size={args.width},1000",
                            "--virtual-time-budget=4000", "--dump-dom", target_url],
                    timeout=args.timeout)
            dom = r.stdout.decode("utf-8", "replace")
            m = re.search(r'data-shot-height="(\d+)"', dom)
            if m:
                height = int(m.group(1))
        except Exception as e:
            print(f"⚠ 量高度失败（改用默认 3000）: {e}", file=sys.stderr)
        if not height:
            height = 3000
    else:
        height = 3000
    height = max(1, min(height, 16000))

    # 2) 截图
    scale_tmp = os.path.join(temp_dir, "shot.png")
    cmd = base + [f"--window-size={args.width},{height}",
                  f"--screenshot={scale_tmp}", target_url]
    try:
        r = run(cmd, timeout=args.timeout)
    except Exception as e:
        print(f"✗ 截图失败: {e}", file=sys.stderr)
        sys.exit(2)
    if not os.path.isfile(scale_tmp) or os.path.getsize(scale_tmp) == 0:
        err = r.stderr.decode("utf-8", "replace")[-400:]
        print(f"✗ 截图未生成文件（chrome exit={r.returncode}）：{err}", file=sys.stderr)
        sys.exit(2)

    # 3) 输出
    if os.path.abspath(out) != os.path.abspath(scale_tmp):
        shutil.copyfile(scale_tmp, out)
    # 清理临时目录（保留产物后）
    shutil.rmtree(temp_dir, ignore_errors=True)
    size_kb = os.path.getsize(out) / 1024
    info = {
        "output": out,
        "css_width": args.width,
        "css_height": height,
        "scale": args.scale,
        "pixels": [args.width * args.scale, height * args.scale],
        "bytes": os.path.getsize(out),
        "chrome": chrome,
        "wrapped_from_preview": page_is_wrapped,
    }
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print(f"✓ 长图已生成: {out}")
        print(f"  {args.width}px 宽 × {height}px 高（{args.scale}x → {args.width * args.scale}×{height * args.scale}px），"
              f"{size_kb:.0f} KB")
        if height >= 16000:
            print("  ⚠ 高度已到上限 16000px，超出部分可能被截断，请分段检查。")
    sys.exit(0)


if __name__ == "__main__":
    main()
