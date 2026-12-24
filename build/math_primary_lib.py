# -*- coding: utf-8 -*-
"""小学数学新工具公共部分：绘图小助手 + 统一的 mini.tool 包装。"""
import mini

HELP = r'''
function T(t, x, y, size, col, align, bold){
  ctx.fillStyle = col || C.ink;
  ctx.font = (bold ? 'bold ' : '') + (size || 12) + "px 'Noto Sans SC',sans-serif";
  ctx.textAlign = align || 'left'; ctx.textBaseline = 'middle';
  ctx.fillText(t, x, y);
}
function box(x, y, w, h, fill, stroke, r){
  if(fill){ ctx.fillStyle = fill; rr(ctx, x, y, w, h, r === undefined ? 6 : r); ctx.fill(); }
  if(stroke){ ctx.strokeStyle = stroke; ctx.lineWidth = 1.6; rr(ctx, x, y, w, h, r === undefined ? 6 : r); ctx.stroke(); }
}
function dot(x, y, r, col){ ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill(); }
function seg(x1, y1, x2, y2, col, lw){
  ctx.strokeStyle = col || C.ink2; ctx.lineWidth = lw || 2;
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
}
function clearBg(){ const W = cvs.getBoundingClientRect().width; ctx.clearRect(0, 0, W, H); return W; }
'''


def ptool(path, title, topic, difficulty, priority, cognitive, desc, sub, stats, controls, script,
          explain, canvas_h=340, extra=''):
    return mini.tool(
        path=path, title=title, subject='数学', grade='小学', topic=topic,
        difficulty=difficulty, priority=priority, cognitive=cognitive,
        desc=desc, sub=sub, stats=stats, controls=controls, extra=extra,
        canvas_h=canvas_h, script=HELP + script, explain=explain)
