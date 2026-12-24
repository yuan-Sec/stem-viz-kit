# -*- coding: utf-8 -*-
"""给数学副本的 127 个工具注入「📖 实验讲解」（与物化工具同一套 .explain 结构，幂等）。

- 文案来自 build/math_explanations.py（EXPLAIN_MATH）
- 样式用自带回退值的 .explain 规则，不依赖数学页面是否定义了 --blue / --teal
- 布局特殊的 3 个页面（main 是 grid / 固定高度）与 1 个无 <main> 的页面，
  讲解块放在 <main> 之外并包一层 .explain-wrap（居中、限宽）
- 只作用于 stem-viz-kit/数学/ 副本，不动上游 math-viz-kit
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402
from math_explanations import EXPLAIN_MATH  # noqa: E402

ROOT = os.path.dirname(HERE)
MATH = os.path.join(ROOT, '数学')

# main 为 grid / 固定高度，讲解块放到 main 之后
AFTER_MAIN = {
    '数学/初中/一次函数滑杆实验室.html',
    '数学/初中/二次函数参数实验室.html',
    '数学/初中/勾股定理拼图证明器.html',
}
# 没有 <main> 的页面，放到课堂模式悬浮按钮之前
NO_MAIN = {
    '数学/小学/数的分解与组成.html',
}

CSS_BLOCK = """
/* ── 实验讲解（数学副本注入，自带回退值） ── */
.explain{background:var(--surface,#ffffff);border:1px solid var(--border,#e0ddd6);border-radius:var(--radius,14px);padding:11px 14px;font-family:'Noto Sans SC',system-ui,sans-serif;text-align:left;}
.explain summary{cursor:pointer;font-size:13px;font-weight:700;color:#2a5c8f;outline:none;list-style:none;}
.explain summary::-webkit-details-marker{display:none;}
.explain summary::before{content:'\\25B8 ';}
.explain[open] summary::before{content:'\\25BE ';}
.explain-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin-top:10px;}
.explain-item h4{font-size:12px;font-weight:700;color:#0f6e56;margin:0 0 3px;letter-spacing:.02em;}
.explain-item p{font-size:13px;line-height:1.75;color:var(--ink2,#5a5650);margin:0;}
.explain-item b{color:var(--ink,#1a1814);}
.explain-wrap{max-width:760px;margin:0 auto 28px;padding:0 16px;width:100%;}
@media(max-width:560px){.explain-grid{grid-template-columns:1fr;}}
"""


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def explain_block(rel):
    e = EXPLAIN_MATH[rel]
    return common.explain_html({k: esc(v) for k, v in e.items()})


def inject(path):
    rel = os.path.relpath(path, ROOT).replace('\\', '/')
    if rel not in EXPLAIN_MATH:
        raise SystemExit('missing explanation: ' + rel)
    s = open(path, encoding='utf-8').read()
    if 'class="explain"' in s:
        return False
    block = explain_block(rel)
    if rel in NO_MAIN:
        anchor = '<div id="clsBar"'
        if anchor not in s:
            raise SystemExit('anchor not found: ' + rel)
        s = s.replace(anchor, '<div class="explain-wrap">\n' + block + '\n</div>\n' + anchor, 1)
    elif rel in AFTER_MAIN:
        s = s.replace('</main>', '</main>\n<div class="explain-wrap">\n' + block + '\n</div>', 1)
    else:
        s = s.replace('</main>', block + '\n</main>', 1)
    s = s.replace('</head>', '  <style>\n' + CSS_BLOCK + '  </style>\n</head>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return True


def main():
    n = 0
    for dirpath, _, files in os.walk(MATH):
        for fn in files:
            if fn.endswith('.html'):
                if inject(os.path.join(dirpath, fn)):
                    n += 1
    print('explain injected:', n, '/ total', len(EXPLAIN_MATH))


if __name__ == '__main__':
    main()
