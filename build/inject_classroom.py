# -*- coding: utf-8 -*-
"""给数学副本的 127 个工具注入「课堂模式」（与物化工具同一套 UI / JS，幂等）。

只作用于 stem-viz-kit/数学/ 副本，不动上游 math-viz-kit。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402

ROOT = os.path.dirname(HERE)
MATH = os.path.join(ROOT, '数学')

CSS_BLOCK = common.CSS[common.CSS.index('/* ── 课堂模式 ── */'):common.CSS.index('@media(max-width:560px){.cls-bar')]

HTML_BLOCK = """
<div id="clsBar" class="cls-bar">
  <button class="cls-btn" id="clsExplain">📖 讲解</button>
  <button class="cls-btn" id="clsReset">↺ 复位</button>
  <button class="cls-btn" id="clsFull">⛶ 全屏</button>
  <button class="cls-btn cls-exit" id="clsExit">✕ 退出</button>
</div>
<button id="clsEnter" class="cls-enter" title="全屏投屏，隐藏多余信息">🎬 课堂模式</button>
"""


def inject(path):
    s = open(path, encoding='utf-8').read()
    if 'id="clsEnter"' in s:
        return False
    s = s.replace('</head>', '  <style>\n' + CSS_BLOCK + '\n  </style>\n</head>', 1)
    block = HTML_BLOCK + '<script>\n' + common.CLASSROOM_JS + '\n</script>\n'
    s = s.replace('</body>', block + '</body>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    return True


def main():
    n = 0
    for dirpath, _, files in os.walk(MATH):
        for fn in files:
            if fn.endswith('.html'):
                if inject(os.path.join(dirpath, fn)):
                    n += 1
    print('classroom injected:', n)


if __name__ == '__main__':
    main()
