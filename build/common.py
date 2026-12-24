# -*- coding: utf-8 -*-
"""公共模板：统一色板、组件样式与 Canvas 工具函数。"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from explanations import EXPLAIN
except Exception:
    EXPLAIN = {}

CSS = r"""
:root{--bg:#f7f6f2;--surface:#fff;--ink:#1a1814;--ink2:#6b6860;--ink3:#a8a69f;--border:#e4e2da;--blue:#2a5c8f;--blue-light:#e8f0f8;--blue-dark:#0c447c;--teal:#0f6e56;--teal-light:#e1f5ee;--amber:#854f0b;--amber-light:#faeeda;--red:#b84040;--radius:12px;--radius-sm:8px;}
*{margin:0;padding:0;box-sizing:border-box;}
body{background:var(--bg);font-family:'Noto Sans SC',sans-serif;color:var(--ink);min-height:100vh;display:flex;flex-direction:column;align-items:center;}
header{width:100%;max-width:860px;padding:22px 20px 0;}
.badge{font-size:12px;color:var(--ink2);background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:4px 12px;display:inline-block;margin-bottom:8px;}
h1{font-size:22px;font-weight:700;line-height:1.3;}
.sub{font-size:13px;color:var(--ink2);margin-top:4px;line-height:1.6;}
main{width:100%;max-width:860px;padding:14px 20px 36px;display:flex;flex-direction:column;gap:12px;}
.stat-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(108px,1fr));gap:8px;}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:8px 10px;text-align:center;}
.stat-lbl{font-size:11px;color:var(--ink2);line-height:1.4;}
.stat-val{font-size:16px;font-weight:700;font-family:'JetBrains Mono',monospace;line-height:1.5;word-break:break-all;}
canvas{width:100%;display:block;border-radius:var(--radius);background:var(--surface);border:1px solid var(--border);touch-action:none;}
.controls{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:12px 14px;display:grid;grid-template-columns:1fr 1fr;gap:10px 16px;}
.ctrl{display:flex;flex-direction:column;gap:3px;min-width:0;}
.ctrl-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;}
.ctrl-lbl{font-size:13px;color:var(--ink2);}
.ctrl-val{font-size:15px;font-weight:700;font-family:'JetBrains Mono',monospace;color:var(--blue);white-space:nowrap;}
input[type=range]{accent-color:var(--blue);cursor:pointer;width:100%;}
.btn-row{display:flex;gap:6px;flex-wrap:wrap;align-items:center;}
.btn{padding:6px 13px;border:2px solid var(--border);border-radius:20px;font-size:13px;font-family:inherit;cursor:pointer;background:var(--surface);color:var(--ink2);transition:all .18s;white-space:nowrap;}
.btn:hover{border-color:var(--blue);color:var(--blue);}
.btn.active{background:var(--blue);color:#fff;border-color:var(--blue);}
.btn.teal.active{background:var(--teal);border-color:var(--teal);}
.fb{background:var(--teal-light);border-left:4px solid var(--teal);border-radius:var(--radius-sm);padding:11px 14px;font-size:14px;line-height:1.7;color:var(--ink);}
.fb b{color:var(--teal);}
.math-link{font-size:12px;color:var(--ink2);line-height:1.7;padding-top:2px;}
.math-link a{color:var(--blue);text-decoration:none;border-bottom:1px dotted var(--blue);}
.note{font-size:12px;color:var(--ink3);line-height:1.6;}
.explain{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:11px 14px;}
.explain summary{cursor:pointer;font-size:13px;font-weight:700;color:var(--blue);outline:none;list-style:none;}
.explain summary::-webkit-details-marker{display:none;}
.explain summary::before{content:'▸ ';}
.explain[open] summary::before{content:'▾ ';}
.explain-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin-top:10px;}
.explain-item h4{font-size:12px;font-weight:700;color:var(--teal);margin-bottom:3px;letter-spacing:.02em;}
.explain-item p{font-size:13px;line-height:1.75;color:var(--ink2);}
.explain-item b{color:var(--ink);}

/* ── 课堂模式 ── */
.cls-enter{position:fixed;right:16px;bottom:16px;z-index:999;padding:9px 16px;border-radius:22px;border:2px solid var(--blue);background:#fff;color:var(--blue);font-size:13px;font-weight:700;font-family:inherit;cursor:pointer;box-shadow:0 4px 14px rgba(42,92,143,.18);}
.cls-enter:hover{background:var(--blue);color:#fff;}
.cls-bar{display:none;position:fixed;right:14px;top:14px;z-index:1000;gap:6px;background:rgba(255,255,255,.95);border:1px solid var(--border);border-radius:24px;padding:5px 6px;box-shadow:0 4px 16px rgba(0,0,0,.12);}
body.classroom .cls-bar{display:flex;}
body.classroom .cls-enter{display:none;}
body.classroom header{display:none;}
body.classroom main{max-width:1120px;padding:58px 16px 24px;gap:10px;}
body.classroom .math-link,body.classroom .note{display:none;}
body.classroom .explain{display:none;}
body.classroom.show-explain .explain{display:block;}
body.classroom .explain summary{display:none;}
.cls-btn{padding:6px 12px;border:1px solid var(--border);border-radius:18px;background:#fff;color:var(--ink2);font-size:12px;font-family:inherit;cursor:pointer;white-space:nowrap;}
.cls-btn:hover{border-color:var(--blue);color:var(--blue);}
.cls-btn.on{background:var(--blue);color:#fff;border-color:var(--blue);}
.cls-exit{color:var(--red);border-color:#f0c9c9;}
@media(max-width:560px){.cls-bar{right:8px;top:8px;flex-wrap:wrap;max-width:calc(100vw - 16px);}}
@media(max-width:560px){
  header{padding:16px 14px 0;}
  h1{font-size:19px;}
  main{padding:10px 12px 28px;}
  .controls{grid-template-columns:1fr;}
  .stat-row{grid-template-columns:repeat(2,1fr);}
  .explain-grid{grid-template-columns:1fr;}
}
"""

COMMON_JS = r"""
const C = {blue:'#2a5c8f', blueL:'#e8f0f8', blueD:'#0c447c', teal:'#0f6e56', tealL:'#e1f5ee', amber:'#854f0b', amberL:'#faeeda', red:'#b84040', ink:'#1a1814', ink2:'#6b6860', ink3:'#a8a69f', border:'#e4e2da', surf:'#fff'};
function fitCanvas(cvs, h){
  const r = cvs.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  const w = Math.max(1, Math.round(r.width * dpr));
  cvs.width = w; cvs.height = Math.round(h * dpr);
  cvs.style.height = h + 'px';
  const ctx = cvs.getContext('2d');
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  return ctx;
}
function fx(v, d){ d = (d === undefined) ? 2 : d; return (Math.round(v * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d); }
const $ = id => document.getElementById(id);
function bind(id, fn){ const el = $(id); el.addEventListener('input', () => fn(+el.value)); return el; }
function btn(id, fn){ const el = $(id); if(el) el.addEventListener('click', () => fn(el)); return el; }
function setStat(id, text, color){ const el = $(id); if(!el) return; el.textContent = text; if(color) el.style.color = color; }
function arrow(ctx, x1, y1, x2, y2, color, lw, head){
  lw = lw || 2; head = head || 8;
  const a = Math.atan2(y2 - y1, x2 - x1);
  ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = lw;
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(x2, y2);
  ctx.lineTo(x2 - head * Math.cos(a - 0.4), y2 - head * Math.sin(a - 0.4));
  ctx.lineTo(x2 - head * Math.cos(a + 0.4), y2 - head * Math.sin(a + 0.4));
  ctx.closePath(); ctx.fill();
}
function rr(ctx, x, y, w, h, r){
  if(w <= 0 || h <= 0) return;
  r = Math.max(0, Math.min(r, w / 2, h / 2));
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}
"""

CLASSROOM_JS = r"""
(function(){
  var enter = document.getElementById('clsEnter');
  if(!enter) return;
  var bar = document.getElementById('clsBar');
  function hasExplain(){ return !!document.querySelector('.explain'); }
  function syncExplain(){
    var b = document.getElementById('clsExplain');
    if(!b) return;
    if(!hasExplain()){ b.style.display = 'none'; return; }
    b.style.display = '';
    var on = document.body.classList.contains('show-explain');
    b.classList.toggle('on', on);
    b.textContent = on ? '📖 收起讲解' : '📖 讲解';
  }
  function fireResize(){ setTimeout(function(){ window.dispatchEvent(new Event('resize')); }, 80); }
  function enterClass(){
    document.body.classList.add('classroom');
    document.body.classList.remove('show-explain');
    syncExplain(); fireResize();
  }
  function exitClass(){
    document.body.classList.remove('classroom');
    document.body.classList.remove('show-explain');
    if(document.fullscreenElement && document.exitFullscreen){ document.exitFullscreen(); }
    fireResize();
  }
  enter.addEventListener('click', enterClass);
  document.getElementById('clsExit').addEventListener('click', exitClass);
  document.getElementById('clsExplain').addEventListener('click', function(){
    document.body.classList.toggle('show-explain'); syncExplain();
  });
  document.getElementById('clsReset').addEventListener('click', function(){
    var bs = [].slice.call(document.querySelectorAll('button'));
    var r = bs.find(function(b){ return /重置|↺|reset/i.test(b.textContent || '') && b.id !== 'clsReset'; });
    if(r){ r.click(); } else { location.reload(); }
  });
  document.getElementById('clsFull').addEventListener('click', function(){
    if(document.fullscreenElement){ document.exitFullscreen(); }
    else if(document.documentElement.requestFullscreen){ document.documentElement.requestFullscreen().catch(function(){}); }
  });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape' && document.body.classList.contains('classroom') && !document.fullscreenElement){ exitClass(); }
  });
})();
"""

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{title}} · {{subject}}可视化</title>
  <meta name="grade" content="{{grade}}">
  <meta name="topic" content="{{topic}}">
  <meta name="difficulty" content="{{difficulty}}">
  <meta name="priority" content="{{priority}}">
  <meta name="cognitive" content="{{cognitive}}">
  <meta name="desc" content="{{desc}}">
  <style>
{{css}}
{{extra_style}}
  </style>
</head>
<body>
<header>
  <div class="badge">{{grade}} · {{subject}} · {{topic}} · 认知动作：{{cognitive}}</div>
  <h1>{{title}}</h1>
  <p class="sub">{{sub}}</p>
</header>
<main>
{{body}}
{{explain}}
{{mathlink}}
</main>

<div id="clsBar" class="cls-bar">
  <button class="cls-btn" id="clsExplain">📖 讲解</button>
  <button class="cls-btn" id="clsReset">↺ 复位</button>
  <button class="cls-btn" id="clsFull">⛶ 全屏</button>
  <button class="cls-btn cls-exit" id="clsExit">✕ 退出</button>
</div>
<button id="clsEnter" class="cls-enter" title="全屏投屏，隐藏多余信息">🎬 课堂模式</button>

<script>
// PEDAGOGY {{pedagogy}}
{{common_js}}
{{script}}
{{classroom_js}}
</script>
</body>
</html>
"""


def explain_html(e):
    if not e:
        return ''
    items = [('原理', e.get('principle', '')), ('操作与观察', e.get('howto', '')),
             ('结论', e.get('conclusion', '')), ('易错点', e.get('pitfall', ''))]
    cells = ''.join('<div class="explain-item"><h4>%s</h4><p>%s</p></div>' % (k, v)
                    for k, v in items if v)
    return ('<details class="explain" open><summary>📖 实验讲解</summary>'
            '<div class="explain-grid">%s</div></details>' % cells)


def render(t):
    ml = t.get('mathlink')
    if ml:
        mathlink = ('<div class="math-link">🔗 数学连接：<a href="%s" target="_blank">%s</a> — %s</div>'
                    % (ml['href'], ml['name'], ml['note']))
    else:
        mathlink = ''
    html = HTML
    mapping = {
        '{{title}}': t['title'],
        '{{subject}}': t['subject'],
        '{{grade}}': t['grade'],
        '{{topic}}': t['topic'],
        '{{difficulty}}': t['difficulty'],
        '{{priority}}': t['priority'],
        '{{cognitive}}': t['cognitive'],
        '{{desc}}': t['desc'],
        '{{sub}}': t['sub'],
        '{{css}}': CSS,
        '{{extra_style}}': t.get('extra_style', ''),
        '{{body}}': t['body'],
        '{{explain}}': explain_html(t.get('explain') or EXPLAIN.get(t['path'])),
        '{{mathlink}}': mathlink,
        '{{pedagogy}}': t['pedagogy'],
        '{{common_js}}': COMMON_JS,
        '{{script}}': t['script'],
        '{{classroom_js}}': CLASSROOM_JS,
    }
    for k, v in mapping.items():
        html = html.replace(k, v)
    return html


def write_tool(t):
    out = os.path.join(ROOT, t['path'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(render(t))
    return out
