# -*- coding: utf-8 -*-
"""静态校验（只用 Python 标准库）：契约、映射、链接、离线与目录一致性。

用法：python build/check_static.py [项目根目录]
退出码：0 = 全部通过；1 = 存在失败项。
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.dirname(HERE)
sys.path.insert(0, HERE)
import textbook_map  # noqa: E402

SUBJECTS = ['数学', '物理', '化学']
GRADES = {'小学', '初中', '高中', '大学'}
DIFFS = {'低', '中', '高'}
PRIOS = {'A', 'B', 'C'}
COGNS = {'比较', '分解', '变换', '逼近', '累积', '缩放', '投影', '模拟'}
META_KEYS = ['grade', 'topic', 'difficulty', 'priority', 'cognitive', 'desc']
EXTERNAL_RE = re.compile(r'https?://(?!www\.w3\.org)')

fails = []
warns = []


def bad(msg):
    fails.append(msg)


def walk_html(subj):
    out = []
    base = os.path.join(ROOT, subj)
    for dirpath, _, files in os.walk(base):
        for fn in files:
            if fn.endswith('.html'):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


def main():
    tools = []
    for subj in SUBJECTS:
        tools += walk_html(subj)
    print('tools:', len(tools))

    n_meta = n_ped = n_explain = n_classroom = n_link = 0
    for f in tools:
        rel = os.path.relpath(f, ROOT).replace('\\', '/')
        s = open(f, encoding='utf-8').read()
        metas = dict(re.findall(r'<meta\s+name="(\w+)"\s+content="([^"]*)"', s))
        missing = [k for k in META_KEYS if not metas.get(k)]
        if missing:
            bad('meta missing %s: %s' % (missing, rel))
        else:
            n_meta += 1
            if metas['grade'] not in GRADES:
                bad('grade invalid (%s): %s' % (metas['grade'], rel))
            if metas['difficulty'] not in DIFFS:
                bad('difficulty invalid (%s): %s' % (metas['difficulty'], rel))
            if metas['priority'] not in PRIOS:
                bad('priority invalid (%s): %s' % (metas['priority'], rel))
            if metas['cognitive'] not in COGNS:
                bad('cognitive invalid (%s): %s' % (metas['cognitive'], rel))
        if 'PEDAGOGY' not in s:
            bad('PEDAGOGY missing: ' + rel)
        else:
            n_ped += 1
        if s.count('class="explain"') != 1:
            bad('explain block count=%d: %s' % (s.count('class="explain"'), rel))
        else:
            n_explain += 1
        if 'id="clsEnter"' not in s or 'id="clsBar"' not in s:
            bad('classroom missing: ' + rel)
        else:
            n_classroom += 1
        if EXTERNAL_RE.search(s):
            bad('external http(s) reference: ' + rel)
        for href in re.findall(r'<a[^>]+href="([^"]+)"', s):
            if href.startswith(('http://', 'https://', '#')):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(f), href.split('#')[0]))
            if not os.path.isfile(target):
                bad('broken link %s in %s' % (href, rel))
            elif 'class="math-link"' in s and href in s:
                pass
        if 'class="math-link"' in s:
            n_link += 1
        book, chapter, section, bo, co = textbook_map.lookup(rel)
        if not chapter:
            bad('textbook map missing: ' + rel)
        if not (book and section):
            warns.append('textbook book/section empty: ' + rel)

    print('meta ok: %d/%d | PEDAGOGY: %d | explain: %d | classroom: %d | math-link pages: %d'
          % (n_meta, len(tools), n_ped, n_explain, n_classroom, n_link))

    # 数学连接不能断链（逐个解析 .math-link 的 href）
    ml = 0
    for f in tools:
        s = open(f, encoding='utf-8').read()
        for href in re.findall(r'<div class="math-link">.*?<a href="([^"]+)"', s):
            ml += 1
            if not os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(f), href))):
                bad('math-link broken %s in %s' % (href, os.path.relpath(f, ROOT)))
    print('math-link targets:', ml)

    # 总目录一致性
    cat = os.path.join(ROOT, '总目录.html')
    if not os.path.isfile(cat):
        bad('总目录.html missing')
    else:
        cs = open(cat, encoding='utf-8').read()
        m = re.search(r'const TOOLS\s*=\s*(\[.*?\]);', cs, re.S)
        if not m:
            bad('catalog TOOLS json not found')
        else:
            items = json.loads(m.group(1))
            files = {os.path.relpath(f, ROOT).replace('\\', '/') for f in tools}
            cat_files = {t['file'] for t in items}
            if len(items) != len(tools):
                bad('catalog entries %d != tools %d' % (len(items), len(tools)))
            missing = files - cat_files
            extra = cat_files - files
            if missing:
                bad('catalog missing: %s' % sorted(missing)[:5])
            if extra:
                bad('catalog extra: %s' % sorted(extra)[:5])
            for t in items:
                if not all(t.get(k) for k in ('title', 'grade', 'topic', 'diff', 'prio', 'cogn', 'desc', 'chapter')):
                    bad('catalog field empty: ' + t['file'])
                if ('class="explain"' in open(os.path.join(ROOT, t['file']), encoding='utf-8').read()) != bool(t.get('explain')):
                    bad('catalog explain flag mismatch: ' + t['file'])
            by = {}
            for t in items:
                by[t['subject']] = by.get(t['subject'], 0) + 1
            print('catalog entries:', len(items), by)
        if EXTERNAL_RE.search(cs):
            bad('catalog has external http(s) reference')

    for w in warns[:20]:
        print('WARN', w)
    if fails:
        print('--- FAILED %d ---' % len(fails))
        for x in fails[:60]:
            print('FAIL', x)
        sys.exit(1)
    print('ALL STATIC CHECKS PASSED')


if __name__ == '__main__':
    main()