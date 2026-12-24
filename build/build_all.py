# -*- coding: utf-8 -*-
"""把全部工具编译为单文件 HTML。"""
import os
import sys
import importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402

MODULES = ['phys_junior', 'phys_senior', 'chem_junior_a', 'chem_junior_b', 'chem_senior_a', 'chem_senior_b',
           'phys_junior_b', 'phys_junior_c', 'phys_senior_b', 'phys_senior_c',
           'chem_junior_c', 'chem_junior_d', 'chem_senior_c', 'chem_senior_d',
           'chem_extra_a', 'chem_extra_b', 'phys_extra_a', 'phys_extra_b', 'phys_extra_c',
           'math_extra_a', 'math_extra_b', 'math_extra_p1', 'math_extra_p2', 'math_extra_p3', 'math_extra_p4']


def main():
    total = 0
    for name in MODULES:
        path = os.path.join(HERE, name + '.py')
        if not os.path.exists(path):
            print('[skip]', name)
            continue
        mod = importlib.import_module(name)
        for t in mod.TOOLS:
            out = common.write_tool(t)
            total += 1
            print('wrote', os.path.relpath(out, common.ROOT))
    print('done,', total, 'tools')


if __name__ == '__main__':
    main()
