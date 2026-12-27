# -*- coding: utf-8 -*-
"""把目录打成 zip（保留顶层目录名；文件名按 UTF-8 写入，Windows 资源管理器可正常解压中文名）。
用法：python zip_dir.py <src_dir> <out_zip>
"""
import os
import sys
import zipfile

src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
top = os.path.basename(src.rstrip('\\/'))
if os.path.exists(out):
    os.remove(out)
files = []
for dp, _, fns in os.walk(src):
    for fn in fns:
        full = os.path.join(dp, fn)
        files.append((full, top + '/' + os.path.relpath(full, src).replace('\\', '/')))
files.sort(key=lambda x: x[1])
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for full, arc in files:
        z.write(full, arc)
print('ZIP_OK', out, 'files=%d' % len(files), 'size=%d' % os.path.getsize(out))