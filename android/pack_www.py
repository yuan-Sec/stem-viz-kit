# -*- coding: utf-8 -*-
"""把站点（总目录.html + 数学/ 物理/ 化学/）打成 android 资产包 www.zip。

只打包运行必需的文件；zip 条目名用 UTF-8，Android 端 ZipInputStream 解压到私有目录后加载。
用法：python android/pack_www.py
"""
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(HERE, '.build')
OUT_ZIP = os.path.join(OUT_DIR, 'www.zip')
ITEMS = ['总目录.html', '数学', '物理', '化学']


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = []
    for item in ITEMS:
        p = os.path.join(ROOT, item)
        if not os.path.exists(p):
            raise SystemExit('missing: ' + p)
        if os.path.isfile(p):
            files.append((p, item))
            continue
        for dp, _, fns in os.walk(p):
            for fn in sorted(fns):
                if fn.endswith('.html'):
                    full = os.path.join(dp, fn)
                    files.append((full, os.path.relpath(full, ROOT).replace('\\', '/')))
    files.sort(key=lambda x: x[1])
    if os.path.exists(OUT_ZIP):
        os.remove(OUT_ZIP)
    with zipfile.ZipFile(OUT_ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for full, arc in files:
            z.write(full, arc)
    n_html = sum(1 for _, a in files if a.endswith('.html'))
    print('www.zip:', OUT_ZIP, 'files=', len(files), 'html=', n_html, 'size=', os.path.getsize(OUT_ZIP))


if __name__ == '__main__':
    main()