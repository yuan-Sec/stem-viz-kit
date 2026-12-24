# -*- coding: utf-8 -*-
"""新工具的紧凑模板：stats / controls / canvas / 绑定 / 结论条 的样板集中在这里。

工具只需提供：meta 字段 + stats + controls + 一小段 JS（定义 draw()，可选 init()）+ explain。
生成的 HTML 仍走 common.render()，因此课堂模式、讲解卡片、色板与物化工具完全一致。
"""
import common


def _stats_html(stats):
    if not stats:
        return ''
    cells = []
    for s in stats:
        sid, label, init = s[0], s[1], s[2]
        color = s[3] if len(s) > 3 else ''
        style = ' style="color:%s"' % color if color else ''
        cells.append('<div class="stat"><div class="stat-lbl">%s</div><div class="stat-val" id="%s"%s>%s</div></div>'
                     % (label, sid, style, init))
    return '  <div class="stat-row">\n    ' + '\n    '.join(cells) + '\n  </div>'


def _controls_html(controls):
    if not controls:
        return ''
    out = []
    for c in controls:
        kind = c[0]
        if kind == 'range':
            _, cid, label, mn, mx, step, val = c[:7]
            unit = c[7] if len(c) > 7 else ''
            span = c[8] if len(c) > 8 else ''
            out.append(
                '    <div class="ctrl"%s><div class="ctrl-head"><span class="ctrl-lbl">%s</span>'
                '<span class="ctrl-val" id="c_%sV">%s%s</span></div>'
                '<input type="range" id="c_%s" min="%s" max="%s" step="%s" value="%s"></div>'
                % (span, label, cid, val, unit, cid, mn, mx, step, val))
        elif kind == 'buttons':
            _, gid, label, opts = c[:4]
            act = c[4] if len(c) > 4 else opts[0][0]
            span = c[5] if len(c) > 5 else ''
            btns = ''.join('<button class="btn%s" data-g="%s" data-v="%s">%s</button>'
                           % (' active' if v == act else '', gid, v, txt) for v, txt in opts)
            out.append('    <div class="ctrl"%s><div class="ctrl-head"><span class="ctrl-lbl">%s</span></div>'
                       '<div class="btn-row" data-group="%s">%s</div></div>' % (span, label, gid, btns))
        elif kind == 'html':
            out.append('    ' + c[1])
    return '  <div class="controls">\n' + '\n'.join(out) + '\n  </div>'


def tool(path, title, subject, grade, topic, difficulty, priority, cognitive, desc, sub,
         stats=None, controls=None, extra='', canvas_h=340, script='', explain=None,
         pedagogy='', mathlink=None, extra_style='', canvas=True, fb=True):
    body = []
    if stats:
        body.append(_stats_html(stats))
    if canvas:
        body.append('  <canvas id="cvs"></canvas>')
    if controls:
        body.append(_controls_html(controls))
    if extra:
        body.append(extra)
    if fb:
        body.append('  <div class="fb" id="fb"></div>')

    # 读取控件值 + 按钮组状态
    js = []
    js.append("const S = {};")
    if canvas:
        js.append("const cvs = $('cvs'), H = %d; let ctx;" % canvas_h)
    for c in (controls or []):
        if c[0] == 'buttons':
            js.append("S['%s'] = '%s';" % (c[1], (c[4] if len(c) > 4 else c[3][0][0])))
    if controls:
        js.append("document.querySelectorAll('.btn-row[data-group]').forEach(row => {")
        js.append("  row.addEventListener('click', e => {")
        js.append("    const b = e.target.closest('.btn'); if(!b) return;")
        js.append("    S[b.dataset.g] = b.dataset.v;")
        js.append("    row.querySelectorAll('.btn').forEach(x => x.classList.toggle('active', x === b));")
        js.append("    if(typeof onBtn === 'function') onBtn(b.dataset.g, b.dataset.v);")
        js.append("    update();")
        js.append("  });")
        js.append("});")
    js.append(script)
    js.append("function update(){")
    for c in (controls or []):
        if c[0] == 'range':
            cid = c[1]
            unit = c[7] if len(c) > 7 else ''
            js.append("  S['%s'] = +$('c_%s').value; $('c_%sV').textContent = $('c_%s').value + '%s';" % (cid, cid, cid, cid, unit))
    js.append("  if(typeof draw === 'function') draw();")
    js.append("}")
    if controls:
        for c in (controls or []):
            if c[0] == 'range':
                js.append("$('c_%s').addEventListener('input', update);" % c[1])
    if canvas:
        js.append("window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); update(); });")
        js.append("ctx = fitCanvas(cvs, H);")
    js.append("if(typeof init === 'function') init();")
    js.append("update();")

    if not pedagogy:
        pedagogy = ('V1 动态跃迁: %s\n// PEDAGOGY V2 表征桥接: 图形、数值读数与结论条同步\n'
                    '// PEDAGOGY V4 信号聚焦: 蓝=主要量，青绿=结果，琥珀=辅助量\n'
                    '// PEDAGOGY V7 单一认知动作: %s\n// PEDAGOGY V8 概念反馈: 底部结论随操作实时更新'
                    % (sub, cognitive))
    return dict(path=path, title=title, subject=subject, grade=grade, topic=topic, difficulty=difficulty,
                priority=priority, cognitive=cognitive, desc=desc, sub=sub, pedagogy=pedagogy,
                body='\n'.join(body), script='\n'.join(js), explain=explain,
                mathlink=mathlink, extra_style=extra_style)
