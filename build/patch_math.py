# -*- coding: utf-8 -*-
"""补齐从 math-viz-kit 迁入的数学工具的元数据与教学法标注（仅作用于本套件副本）。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MATH = os.path.join(ROOT, '数学')

META_FIX = {
    '小学/数轴跳跃加减法.html': dict(grade='小学', topic='加减法', difficulty='低', priority='A', cognitive='变换',
                                desc='角色在数轴上跳跃演示加减法，建立数轴位置与运算的直觉联系'),
    '初中/一次函数滑杆实验室.html': dict(grade='初中', topic='函数', difficulty='中', priority='A', cognitive='变换',
                                  desc='k/b滑杆联动直线图形、值表和公式，理解一次函数参数意义'),
    '初中/勾股定理拼图证明器.html': dict(grade='初中', topic='勾股定理', difficulty='中', priority='A', cognitive='分解',
                                  desc='拼图动画证明a²+b²=c²，理解勾股定理的几何本质'),
    '初中/几何体表面积探索器.html': dict(grade='初中', topic='几何体', difficulty='中', priority='B', cognitive='分解',
                                  desc='旋转展开三维几何体，理解表面积的计算原理'),
}

PED_BLOCK = ('// PEDAGOGY V1 动态跃迁: 用可操作的动态变化呈现核心数学关系\n'
             '// PEDAGOGY V3 分步揭示: 初始呈现最小信息单元，操作后逐步展开\n'
             '// PEDAGOGY V8 概念反馈: 操作后给出揭示数学规律的反馈\n')


def main():
    fixed_meta = 0
    for rel, m in META_FIX.items():
        p = os.path.join(MATH, rel)
        s = open(p, encoding='utf-8').read()
        if 'name="grade"' in s:
            continue
        tags = ''.join('  <meta name="%s" content="%s">\n' % (k, m[k])
                       for k in ['grade', 'topic', 'difficulty', 'priority', 'cognitive', 'desc'])
        s = s.replace('  <title>', tags + '  <title>', 1) if '  <title>' in s else re.sub(r'(<title>)', lambda x: tags + x.group(1), s, count=1)
        open(p, 'w', encoding='utf-8').write(s)
        fixed_meta += 1
        print('meta fixed:', rel)

    fixed_ped = 0
    for dirpath, _, files in os.walk(MATH):
        for fn in files:
            if not fn.endswith('.html'):
                continue
            p = os.path.join(dirpath, fn)
            s = open(p, encoding='utf-8').read()
            if 'PEDAGOGY' in s:
                continue
            m = re.search(r'<script[^>]*>', s)
            if not m:
                continue
            s = s[:m.end()] + '\n' + PED_BLOCK + s[m.end():]
            open(p, 'w', encoding='utf-8').write(s)
            fixed_ped += 1
            print('pedagogy added:', os.path.relpath(p, MATH))
    print('fixed meta:', fixed_meta, 'fixed pedagogy:', fixed_ped)


if __name__ == '__main__':
    main()
