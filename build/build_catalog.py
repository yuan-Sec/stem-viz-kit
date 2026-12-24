# -*- coding: utf-8 -*-
"""扫描全部工具 HTML 的 meta 标签，生成统一目录页 总目录.html。"""
import os
import re
import json
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import textbook_map  # noqa: E402
ROOT = os.path.dirname(HERE)

META_KEYS = ['grade', 'topic', 'difficulty', 'priority', 'cognitive', 'desc']


def parse_tool(path):
    with open(path, encoding='utf-8') as f:
        s = f.read()
    metas = dict(re.findall(r'<meta\s+name="(\w+)"\s+content="([^"]*)"', s))
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    title = m.group(1).strip().split(' · ')[0] if m else os.path.splitext(os.path.basename(path))[0]
    rel = os.path.relpath(path, ROOT).replace('\\', '/')
    parts = rel.split('/')
    subject = parts[0]
    grade = metas.get('grade') or (parts[1] if len(parts) > 2 else '')
    if subject in ('物理', '化学'):
        book, chapter, section, bo, co = textbook_map.lookup(rel)
    else:
        book, chapter, section, bo, co = grade, metas.get('topic', ''), '', 0, 0
    return {
        'file': rel,
        'title': title,
        'subject': subject,
        'grade': grade,
        'topic': metas.get('topic', ''),
        'diff': metas.get('difficulty', ''),
        'prio': metas.get('priority', ''),
        'cogn': metas.get('cognitive', ''),
        'desc': metas.get('desc', ''),
        'explain': 'class="explain"' in s,
        'book': book,
        'chapter': chapter,
        'section': section,
        'bookOrder': bo,
        'chapterOrder': co,
        'edition': textbook_map.EDITION.get((subject, grade), ''),
    }


def main():
    tools = []
    for subject in ['数学', '物理', '化学']:
        base = os.path.join(ROOT, subject)
        if not os.path.isdir(base):
            continue
        for dirpath, _, files in os.walk(base):
            for fn in files:
                if not fn.endswith('.html'):
                    continue
                tools.append(parse_tool(os.path.join(dirpath, fn)))
    subj_order = {'数学': 0, '物理': 1, '化学': 2}
    grade_order = {'小学': 0, '初中': 1, '高中': 2, '大学': 3}
    tools.sort(key=lambda t: (subj_order.get(t['subject'], 9), grade_order.get(t['grade'], 9), t['title']))

    with open(os.path.join(HERE, 'catalog_template.html'), encoding='utf-8') as f:
        tpl = f.read()
    data = json.dumps(tools, ensure_ascii=False, indent=1)
    html = tpl.replace('/*__TOOLS__*/[]', data)
    out = os.path.join(ROOT, '总目录.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    cnt = {}
    for t in tools:
        cnt[t['subject']] = cnt.get(t['subject'], 0) + 1
    print('catalog written:', out)
    print('total', len(tools), cnt)
    missing = [t['file'] for t in tools if not all([t['topic'], t['diff'], t['prio'], t['cogn'], t['desc'], t['grade']])]
    if missing:
        print('missing meta:', missing)
    no_book = [t['file'] for t in tools if t['subject'] in ('物理', '化学') and not t['chapter']]
    if no_book:
        print('missing textbook map:', no_book)
    else:
        print('textbook mapped:', sum(1 for t in tools if t['subject'] in ('物理', '化学')))


if __name__ == '__main__':
    main()
