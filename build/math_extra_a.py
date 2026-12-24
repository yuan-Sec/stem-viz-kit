# -*- coding: utf-8 -*-
"""数学 · 补齐（一）：初中人教版 10 个缺章。"""
import mini

TOOLS = []

# ───────────────────────── 1. 平面直角坐标系实验室（七下 第七章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/平面直角坐标系实验室.html',
    title='平面直角坐标系实验室', subject='数学', grade='初中', topic='平面直角坐标系',
    difficulty='易', priority='A', cognitive='表征',
    desc='拖动点的横纵坐标，观察象限、到坐标轴的距离以及平移后坐标的变化',
    sub='点 (3, 2) 到 x 轴的距离是 3 还是 2？向左平移 2 个单位，坐标怎么变？',
    stats=[('a', '坐标 P(x, y)', '(3, 2)'), ('b', '所在象限', '第一象限'), ('c', '到 x 轴距离', '2'), ('d', '到 y 轴距离', '3')],
    controls=[('buttons', 'op', '显示内容', [('coord', '读坐标'), ('dist', '到坐标轴距离'), ('trans', '平移 (x+2, y−1)')], 'coord', 'grid-column:1/-1'),
              ('range', 'x', '横坐标 x', -6, 6, 1, 3),
              ('range', 'y', '纵坐标 y', -6, 6, 1, 2)],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const x = S.x, y = S.y;
  const ox = W / 2, oy = 178, u = Math.min((W - 100) / 14, 26);
  const X = v => ox + v * u, Y = v => oy - v * u;
  // 网格
  for(let i = -6; i <= 6; i++){
    ctx.strokeStyle = i === 0 ? '#c9c6bd' : '#efede6'; ctx.lineWidth = i === 0 ? 1.6 : 1;
    ctx.beginPath(); ctx.moveTo(X(i), Y(-6)); ctx.lineTo(X(i), Y(6)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(X(-6), Y(i)); ctx.lineTo(X(6), Y(i)); ctx.stroke();
  }
  // 坐标轴
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.8;
  ctx.beginPath(); ctx.moveTo(X(-6), oy); ctx.lineTo(X(6) + 12, oy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(ox, Y(-6)); ctx.lineTo(ox, Y(6) - 12); ctx.stroke();
  arrow(ctx, X(6) + 2, oy, X(6) + 14, oy, C.ink2, 1.8, 6);
  arrow(ctx, ox, Y(6) - 2, ox, Y(6) - 14, C.ink2, 1.8, 6);
  ctx.fillStyle = C.ink2; ctx.font = "italic bold 13px serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('x', X(6) + 16, oy - 12); ctx.fillText('y', ox + 10, Y(6) - 14);
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3; ctx.textAlign = 'center';
  for(let i = -6; i <= 6; i++){
    if(i === 0) continue;
    ctx.fillText(i, X(i), oy + 12);
    ctx.textAlign = 'right'; ctx.fillText(i, ox - 5, Y(i)); ctx.textAlign = 'center';
  }
  ctx.fillText('O', ox - 8, oy + 12);
  // 象限标注
  ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.fillStyle = 'rgba(107,104,96,.55)';
  ctx.fillText('第一象限 (+,+)', X(3.4), Y(4.6)); ctx.fillText('第二象限 (−,+)', X(-3.4), Y(4.6));
  ctx.fillText('第三象限 (−,−)', X(-3.4), Y(-4.6)); ctx.fillText('第四象限 (+,−)', X(3.4), Y(-4.6));
  // 点与虚线
  ctx.setLineDash([4, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(X(x), oy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(ox, Y(y)); ctx.stroke(); ctx.setLineDash([]);
  if(S.op === 'dist'){
    ctx.strokeStyle = C.teal; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(X(x), oy); ctx.stroke();
    ctx.strokeStyle = C.amber;
    ctx.beginPath(); ctx.moveTo(X(x), Y(y)); ctx.lineTo(ox, Y(y)); ctx.stroke();
    ctx.fillStyle = C.teal; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('|y| = ' + Math.abs(y), X(x) + 8, (Y(y) + oy) / 2);
    ctx.fillStyle = C.amber; ctx.fillText('|x| = ' + Math.abs(x), (ox + X(x)) / 2, Y(y) - 12);
  }
  if(S.op === 'trans'){
    const x2 = x + 2, y2 = y - 1;
    arrow(ctx, X(x), Y(y), X(x2), Y(y2), C.teal, 2, 8);
    ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(X(x2), Y(y2), 6, 0, Math.PI * 2); ctx.fill();
    ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText("P'(" + x2 + ', ' + y2 + ')', X(x2) + 10, Y(y2) - 12);
  }
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(X(x), Y(y), 7, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.blueD; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('P(' + x + ', ' + y + ')', X(x) + 10, Y(y) + 12);
  // 读数
  let quad;
  if(x > 0 && y > 0) quad = '第一象限'; else if(x < 0 && y > 0) quad = '第二象限';
  else if(x < 0 && y < 0) quad = '第三象限'; else if(x > 0 && y < 0) quad = '第四象限';
  else if(x === 0 && y === 0) quad = '原点'; else if(y === 0) quad = 'x 轴上'; else quad = 'y 轴上';
  setStat('a', '(' + x + ', ' + y + ')'); setStat('b', quad, quad.indexOf('象限') >= 0 ? C.blue : C.amber);
  setStat('c', Math.abs(y) + '（纵坐标的绝对值）', C.teal); setStat('d', Math.abs(x) + '（横坐标的绝对值）', C.amber);
  const tip = S.op === 'trans' ? '平移规律：左右平移改横坐标（右加左减），上下平移改纵坐标（上加下减）。P(' + x + ',' + y + ') → P′(' + (x + 2) + ',' + (y - 1) + ')。' :
    (quad === '原点' ? '原点的坐标是 (0, 0)，既在 x 轴上也在 y 轴上。' : quad.indexOf('轴') >= 0 ? '坐标轴上的点不属于任何象限；' + (y === 0 ? 'x 轴上的点纵坐标为 0。' : 'y 轴上的点横坐标为 0。') : '点 (x, y) 到 x 轴的距离是 |y|，到 y 轴的距离是 |x|，不要记反。');
  $('fb').textContent = tip;
}
''',
    explain=dict(
        principle='在平面内两条互相垂直、原点重合的数轴组成平面直角坐标系：水平的 x 轴、竖直的 y 轴，点 P 的坐标记作 (x, y)，先横后纵。四个象限的符号：第一 (+,+)、第二 (−,+)、第三 (−,−)、第四 (+,−)；坐标轴上的点不属于任何象限。点 (x, y) 到 x 轴的距离是 |y|，到 y 轴的距离是 |x|。',
        howto='拖动横坐标、纵坐标滑杆移动点 P，看坐标、象限和到两轴距离的读数；切到「到坐标轴距离」看两条彩色线段，切到「平移」看 P → P′ 的平移向量与坐标变化。',
        conclusion='横坐标决定左右、纵坐标决定上下；到 x 轴的距离看纵坐标的绝对值，到 y 轴的距离看横坐标的绝对值；平移时“右加左减、上加下减”，只改变一个坐标。',
        pitfall='点到 x 轴的距离是 |y| 不是 x；坐标轴上的点（如 (−4, 0)、(0, 3)）不属于任何象限；平移时横坐标加 2、纵坐标减 1 是分别改变，不要都加到横坐标上。',
    ),
))

# ───────────────────────── 2. 二元一次方程组实验室（七下 第八章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/二元一次方程组实验室.html',
    title='二元一次方程组实验室', subject='数学', grade='初中', topic='二元一次方程组',
    difficulty='中', priority='A', cognitive='分析',
    desc='切换唯一解、无数解、无解、分数解四种情形，看两条直线与加减消元的过程',
    sub='为什么有的方程组无解，有的有无数个解？图像上怎么看出来？',
    stats=[('a', '方程①', 'x + y = 5'), ('b', '方程②', 'x − y = 1'), ('c', '解', 'x = 3，y = 2'), ('d', '图像关系', '两直线相交')],
    controls=[('buttons', 'case', '方程组情形', [('one', '唯一解'), ('inf', '无数解'), ('none', '无解'), ('frac', '分数解')], 'one', 'grid-column:1/-1')],
    script=r'''
const CASES = {
  one:{e1:[1,1,5], e2:[1,-1,1], t1:'x + y = 5', t2:'x − y = 1'},
  inf:{e1:[1,1,3], e2:[2,2,6], t1:'x + y = 3', t2:'2x + 2y = 6'},
  none:{e1:[1,1,3], e2:[1,1,5], t1:'x + y = 3', t2:'x + y = 5'},
  frac:{e1:[2,3,10], e2:[1,-1,1], t1:'2x + 3y = 10', t2:'x − y = 1'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const c = CASES[S.case], [a1, b1, c1] = c.e1, [a2, b2, c2] = c.e2;
  const det = a1 * b2 - a2 * b1;
  let solTxt, rel, col;
  if(Math.abs(det) > 1e-9){
    const x = (c1 * b2 - c2 * b1) / det, y = (a1 * c2 - a2 * c1) / det;
    solTxt = 'x = ' + (+x.toFixed(2)) + '，y = ' + (+y.toFixed(2)); rel = '两直线相交于一点（唯一解）'; col = C.teal;
  } else if(Math.abs(a1 * c2 - a2 * c1) < 1e-9){
    solTxt = '有无数个解'; rel = '两直线重合（无数解）'; col = C.blue;
  } else { solTxt = '无解'; rel = '两直线平行（无公共点）'; col = C.red; }
  setStat('a', c.t1); setStat('b', c.t2); setStat('c', solTxt, col); setStat('d', rel);
  // 坐标系
  const ox = W * 0.34, oy = 172, u = 20, R = 7;
  const X = v => ox + v * u, Y = v => oy - v * u;
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  for(let i = -R; i <= R; i++){
    ctx.strokeStyle = i === 0 ? '#c9c6bd' : '#f1efe8';
    ctx.beginPath(); ctx.moveTo(X(i), Y(-R)); ctx.lineTo(X(i), Y(R)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(X(-R), Y(i)); ctx.lineTo(X(R), Y(i)); ctx.stroke();
  }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(X(-R), oy); ctx.lineTo(X(R), oy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(ox, Y(-R)); ctx.lineTo(ox, Y(R)); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  for(let i = -6; i <= 6; i += 2){ if(i) { ctx.fillText(i, X(i), oy + 11); ctx.fillText(i, ox - 10, Y(i)); } }
  // 画直线
  const drawLine = (a, b, c, color, dash) => {
    ctx.strokeStyle = color; ctx.lineWidth = 2.2; ctx.setLineDash(dash ? [7, 5] : []);
    ctx.beginPath();
    if(Math.abs(b) > 1e-9){
      const y1 = (c - a * (-R)) / b, y2 = (c - a * R) / b;
      ctx.moveTo(X(-R), Y(Math.max(-R, Math.min(R, y1)))); ctx.lineTo(X(R), Y(Math.max(-R, Math.min(R, y2))));
    } else { const xv = c / a; ctx.moveTo(X(xv), Y(-R)); ctx.lineTo(X(xv), Y(R)); }
    ctx.stroke(); ctx.setLineDash([]);
  };
  drawLine(a1, b1, c1, C.blue, false);
  drawLine(a2, b2, c2, C.amber, true);
  if(Math.abs(det) > 1e-9){
    const x = (c1 * b2 - c2 * b1) / det, y = (a1 * c2 - a2 * c1) / det;
    ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(X(x), Y(y), 6, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('(' + (+x.toFixed(2)) + ', ' + (+y.toFixed(2)) + ')', X(x) + 10, Y(y) - 12);
  }
  ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('① ' + c.t1, 24, 30);
  ctx.fillStyle = C.amber; ctx.fillText('② ' + c.t2, 24, 50);
  // 右侧：消元过程
  const rx = ox + R * u + 24, rw = W - rx - 20;
  if(rw > 130){
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('消元过程', rx, 44);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    const lines = [];
    if(Math.abs(det) > 1e-9){
      const k = a2 / a1;
      lines.push('① × ' + (+k.toFixed(2)) + ' 得：' + (+(a1 * k).toFixed(2)) + 'x + ' + (+(b1 * k).toFixed(2)) + 'y = ' + (+(c1 * k).toFixed(2)));
      lines.push('与②相减消去 x：');
      lines.push('(' + (+(b2 - b1 * k).toFixed(2)) + ')y = ' + (+(c2 - c1 * k).toFixed(2)));
      const y = (a1 * c2 - a2 * c1) / det, x = (c1 * b2 - c2 * b1) / det;
      lines.push('解得 y = ' + (+y.toFixed(2)) + '，代回①得 x = ' + (+x.toFixed(2)));
    } else if(Math.abs(a1 * c2 - a2 * c1) < 1e-9){
      lines.push('② ÷ ① 的系数比相同：');
      lines.push('a₂/a₁ = b₂/b₁ = c₂/c₁');
      lines.push('两个方程本质是同一个方程，');
      lines.push('任意满足 ① 的 (x, y) 都是解。');
    } else {
      lines.push('系数比：a₂/a₁ = b₂/b₁，');
      lines.push('但 c₂/c₁ 不同 → 两直线平行，');
      lines.push('没有公共点，方程组无解。');
    }
    lines.forEach((s, i) => ctx.fillText(s, rx, 74 + i * 24));
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('代入消元或加减消元：把二元化为一元。', rx, 214);
    ctx.fillText('图像交点坐标 = 方程组的解。', rx, 236);
  }
  $('fb').textContent = '① ' + c.t1 + '，② ' + c.t2 + ' → ' + solTxt + '（' + rel + '）。';
}
''',
    explain=dict(
        principle='含有两个未知数、且未知项次数都是 1 的方程叫二元一次方程，两个合在一起组成二元一次方程组。解法核心是消元：代入消元法或加减消元法，把二元一次方程组转化为一元一次方程。从图像看，每个方程对应一条直线：相交 → 唯一解；重合 → 无数解；平行 → 无解。',
        howto='点选「唯一解 / 无数解 / 无解 / 分数解」四种情形，看坐标系中两条直线的位置关系、交点坐标与右侧的消元过程。',
        conclusion='两条直线相交于一点 ⇔ 方程组有唯一解；两直线重合 ⇔ 无数解；两直线平行 ⇔ 无解。加减消元时先让某个未知数的系数相等或互为相反数，再相减或相加。',
        pitfall='“无数解”不是“任意 x、y 都满足”，而是满足其中一条直线上的所有点；消元时两边同乘一个数，每一项都要乘，不要漏乘常数项；判断无解/无数解要比较系数比和常数项比，不能只看系数。',
    ),
))

# ───────────────────────── 3. 数据的收集、整理与描述实验室（七下 第十章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/数据的收集整理与描述实验室.html',
    title='数据的收集、整理与描述实验室', subject='数学', grade='初中', topic='数据的收集与整理',
    difficulty='易', priority='B', cognitive='归纳',
    desc='把同一组调查数据分别画成条形图、扇形图、折线图和频数直方图，比较四种统计图的用途',
    sub='要表示“各部分占总体的百分比”用哪种统计图？要表示“变化趋势”呢？',
    stats=[('a', '样本容量', '20'), ('b', '当前组', '1~2 h'), ('c', '该组人数', '7'), ('d', '该组占比', '35%')],
    controls=[('buttons', 'chart', '统计图类型', [('bar', '条形图'), ('pie', '扇形图'), ('line', '折线图'), ('hist', '频数直方图')], 'bar', 'grid-column:1/-1'),
              ('range', 'g', '选择组别', 0, 3, 1, 1)],
    script=r'''
const GROUPS = ['0~1 h', '1~2 h', '2~3 h', '3~4 h'];
const CNT = [3, 7, 6, 4];
const COLORS = ['#2a5c8f', '#0f6e56', '#854f0b', '#b84040'];
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const total = 20, g = S.g, pct = CNT[g] / total * 100;
  setStat('a', total + ' 人'); setStat('b', GROUPS[g]); setStat('c', CNT[g] + ' 人', C.blue); setStat('d', pct.toFixed(0) + '%', C.teal);
  const bx = 56, by = 56, bw = W - 96, bh = 200;
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('调查主题：某班 20 名学生一周课外阅读时间（小时）', 28, 28);
  if(S.chart === 'bar' || S.chart === 'hist'){
    const maxY = 8;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.stroke();
    ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3;
    for(let v = 0; v <= maxY; v += 2){
      const yy = by + bh - bh * v / maxY;
      ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(bx, yy); ctx.lineTo(bx + bw, yy); ctx.stroke();
      ctx.textAlign = 'right'; ctx.fillText(v, bx - 6, yy);
    }
    const gw = bw / 4;
    CNT.forEach((c, i) => {
      const h = bh * c / maxY;
      ctx.fillStyle = i === g ? COLORS[i] : '#d8d5cc';
      if(S.chart === 'bar') rr(ctx, bx + i * gw + gw * 0.22, by + bh - h, gw * 0.56, h, 5); else ctx.fillRect(bx + i * gw + 2, by + bh - h, gw - 4, h);
      ctx.fill();
      ctx.fillStyle = i === g ? COLORS[i] : C.ink2; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(c + '', bx + i * gw + gw / 2, by + bh - h - 12);
      ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
      ctx.fillText(GROUPS[i], bx + i * gw + gw / 2, by + bh + 16);
    });
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText(S.chart === 'bar' ? '条形图：用直条高度表示各类别的人数，便于比较多少。' : '频数直方图：横轴是连续区间，小长方形面积表示频数，各矩形相连。', 28, H - 18);
  } else if(S.chart === 'pie'){
    const cx = Math.min(W * 0.34, 220), cy = 170, r = 100;
    let a0 = -Math.PI / 2;
    CNT.forEach((c, i) => {
      const a1 = a0 + c / total * Math.PI * 2;
      ctx.fillStyle = i === g ? COLORS[i] : '#ddd9cf';
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, r, a0, a1); ctx.closePath(); ctx.fill();
      const mid = (a0 + a1) / 2;
      ctx.fillStyle = i === g ? '#fff' : C.ink2; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText((c / total * 100).toFixed(0) + '%', cx + Math.cos(mid) * r * 0.66, cy + Math.sin(mid) * r * 0.66);
      a0 = a1;
    });
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    GROUPS.forEach((gn, i) => {
      ctx.fillStyle = i === g ? COLORS[i] : '#c9c5bb';
      ctx.fillRect(cx + r + 40, 84 + i * 30, 12, 12);
      ctx.fillStyle = i === g ? C.ink : C.ink2;
      ctx.fillText(gn + '：' + CNT[i] + ' 人（' + (CNT[i] / total * 100).toFixed(0) + '%）', cx + r + 60, 90 + i * 30);
    });
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('扇形图：用扇形面积（圆心角）表示各部分占总体的百分比，各扇形圆心角之和为 360°。', 28, H - 18);
  } else {
    const maxY = 8;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.stroke();
    ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3;
    for(let v = 0; v <= maxY; v += 2){
      const yy = by + bh - bh * v / maxY;
      ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(bx, yy); ctx.lineTo(bx + bw, yy); ctx.stroke();
      ctx.textAlign = 'right'; ctx.fillText(v, bx - 6, yy);
    }
    const gw = bw / 4;
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4; ctx.beginPath();
    CNT.forEach((c, i) => {
      const px = bx + i * gw + gw / 2, py = by + bh - bh * c / maxY;
      i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    });
    ctx.stroke();
    CNT.forEach((c, i) => {
      const px = bx + i * gw + gw / 2, py = by + bh - bh * c / maxY;
      ctx.fillStyle = i === g ? COLORS[i] : C.blue; ctx.beginPath(); ctx.arc(px, py, i === g ? 6 : 4, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = i === g ? COLORS[i] : C.ink2; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(c + '', px, py - 12);
      ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.fillText(GROUPS[i], px, by + bh + 16);
    });
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('折线图：把各组的点用线段连接，便于看出数据的变化趋势。', 28, H - 18);
  }
  $('fb').textContent = '20 人中，' + GROUPS[g] + ' 的有 ' + CNT[g] + ' 人，占 ' + pct.toFixed(0) + '%；四种统计图描述的是同一组数据，只是侧重点不同。';
}
''',
    explain=dict(
        principle='数据的收集与整理过程：明确调查目的 → 确定调查对象 → 设计调查问卷/方案 → 收集数据 → 整理数据（划记、列表）→ 描述数据（统计图）→ 分析得出结论。条形图便于比较各类别数量；扇形图表示各部分占总体的百分比（圆心角 = 360° × 百分比）；折线图反映变化趋势；频数直方图用连续区间表示频数分布，小长方形面积表示频数。',
        howto='点选条形图、扇形图、折线图、频数直方图四种统计图，再拖动「选择组别」滑杆，看被选中组的高亮与人数、占比读数。',
        conclusion='同一组数据可以用不同统计图描述：比较多少用条形图，看占比用扇形图，看趋势用折线图，看连续数据分布用直方图。样本容量是数据总个数，各组占比之和为 100%。',
        pitfall='扇形图中扇形面积/圆心角表示百分比，不是具体人数；直方图各矩形通常相连，横轴是连续区间，而条形图各直条分开、横轴是类别；扇形图圆心角 = 百分比 × 360°，不要算成百分比 × 180°。',
    ),
))

# ───────────────────────── 4. 三角形内角和与三边关系实验室（八上 第十一章 三角形）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/三角形内角和与三边关系实验室.html',
    title='三角形内角和与三边关系实验室', subject='数学', grade='初中', topic='三角形',
    difficulty='易', priority='A', cognitive='归纳',
    desc='拖动参数改变三角形的角、边与多边形的边数，验证内角和 180°、外角定理与三边关系',
    sub='任意三角形的内角和都是 180° 吗？三条线段一定能围成三角形吗？',
    stats=[('a', '当前内容', '内角和'), ('b', '关键数值', '—'), ('c', '结论', '—'), ('d', '规律', '—')],
    controls=[('buttons', 'mode', '探究内容', [('sum', '三角形内角和'), ('ext', '三角形外角'), ('side', '三边关系'), ('poly', '多边形内角和')], 'sum', 'grid-column:1/-1'),
              ('range', 'p', '参数（角 A / 第三边 / 多边形边数）', 0, 100, 1, 40)],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const p = S.p;
  ctx.textBaseline = 'middle';
  if(S.mode === 'sum' || S.mode === 'ext'){
    const A = 35 + p * 0.5, B = 70, C = 180 - A - B;
    const L = Math.min(W * 0.5, 300), ax = 70, ay = 250;
    const bx = ax + L, by = ay;
    const AC = L * Math.sin(B * Math.PI / 180) / Math.sin(C * Math.PI / 180);
    const cx = ax + AC * Math.cos(A * Math.PI / 180), cy = ay - AC * Math.sin(A * Math.PI / 180);
    ctx.fillStyle = 'rgba(42,92,143,.08)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(cx, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('A', ax - 14, ay + 6); ctx.fillText('B', bx + 14, by + 6); ctx.fillText('C', cx, cy - 16);
    // 角弧
    const arc = (vx, vy, a1, a2, r, col, label) => {
      ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(vx, vy, r, a1, a2); ctx.stroke();
      const am = (a1 + a2) / 2;
      ctx.fillStyle = col; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(label, vx + Math.cos(am) * (r + 16), vy + Math.sin(am) * (r + 16));
    };
    arc(ax, ay, 0, -A * Math.PI / 180, 34, C.blue, A.toFixed(0) + '°');
    arc(bx, by, Math.PI - B * Math.PI / 180, Math.PI, 34, C.teal, B.toFixed(0) + '°');
    const aA = Math.atan2(ay - cy, ax - cx), aB = Math.atan2(by - cy, bx - cx);
    arc(cx, cy, aB, aA, 30, C.amber, C.toFixed(0) + '°');
    if(S.mode === 'ext'){
      // 延长 BC 到 D，外角 ACD = A + B
      const dx = cx + (cx - bx) * 0.4, dy = cy + (cy - by) * 0.4;
      ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.6; ctx.setLineDash([5, 4]);
      ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(dx, dy); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('D', dx + 6, dy);
      arc(cx, cy, aA, Math.atan2(dy - cy, dx - cx), 46, C.red, '外角 ' + (A + B).toFixed(0) + '°');
      setStat('a', '三角形外角', C.blue); setStat('b', '∠A = ' + A.toFixed(0) + '°，∠B = ' + B.toFixed(0) + '°，外角∠ACD = ' + (A + B).toFixed(0) + '°');
      setStat('c', '外角 = 与它不相邻的两个内角之和', C.teal); setStat('d', '外角 > 任意一个不相邻的内角');
      $('fb').textContent = '延长 BC 到 D，外角 ∠ACD = ∠A + ∠B = ' + (A + B).toFixed(0) + '°，且外角与相邻内角 ∠ACB = ' + C.toFixed(0) + '° 互补（和为 180°）。';
    } else {
      setStat('a', '三角形内角和', C.blue); setStat('b', '∠A = ' + A.toFixed(0) + '°，∠B = ' + B.toFixed(0) + '°，∠C = ' + C.toFixed(0) + '°');
      setStat('c', '∠A + ∠B + ∠C = ' + (A + B + C).toFixed(0) + '°', C.teal); setStat('d', '任意三角形的内角和都等于 180°');
      $('fb').textContent = '∠A + ∠B + ∠C = ' + A.toFixed(0) + '° + ' + B.toFixed(0) + '° + ' + C.toFixed(0) + '° = 180°，拖动滑杆改变角的大小，和始终是 180°。';
    }
    // 右侧结论
    const rx = Math.max(ax + L + 40, W * 0.62);
    if(W - rx > 120){
      ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
      ctx.fillText('为什么是 180°？', rx, 70);
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
      ['过 C 作 AB 的平行线，', '利用两直线平行、内错角相等，', '把 ∠A、∠B 移到 C 处，', '三个角恰好拼成一个平角 180°。'].forEach((s, i) => ctx.fillText(s, rx, 100 + i * 24));
      ctx.fillText('直角三角形：两锐角互余。', rx, 214);
    }
  } else if(S.mode === 'side'){
    const a = 3 + p * 0.06, b = 5, c = 7;
    const ok = a + b > c;
    setStat('a', '三边关系', C.blue); setStat('b', 'a = ' + a.toFixed(1) + '，b = 5，c = 7');
    setStat('c', ok ? 'a + b = ' + (a + b).toFixed(1) + ' > c = 7，能围成三角形' : 'a + b = ' + (a + b).toFixed(1) + ' ≤ c = 7，不能围成三角形', ok ? C.teal : C.red);
    setStat('d', '两边之和 > 第三边，两边之差 < 第三边');
    const cx = W * 0.3, by = 240, s = 24;
    if(ok){
      // 以 c 为底，用余弦定理求高
      const cosA = (b * b + c * c - a * a) / (2 * b * c), sinA = Math.sqrt(Math.max(0, 1 - cosA * cosA));
      const A0 = {x: cx - c * s / 2, y: by}, B0 = {x: cx + c * s / 2, y: by};
      const C0 = {x: A0.x + b * s * cosA, y: by - b * s * sinA};
      ctx.fillStyle = 'rgba(15,110,86,.08)'; ctx.strokeStyle = C.teal; ctx.lineWidth = 2.4;
      ctx.beginPath(); ctx.moveTo(A0.x, A0.y); ctx.lineTo(B0.x, B0.y); ctx.lineTo(C0.x, C0.y); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText('a = ' + a.toFixed(1), (B0.x + C0.x) / 2 + 14, (B0.y + C0.y) / 2);
      ctx.fillText('b = 5', (A0.x + C0.x) / 2 - 14, (A0.y + C0.y) / 2);
      ctx.fillText('c = 7', (A0.x + B0.x) / 2, by + 18);
    } else {
      // 不能围成：画三条线段
      ctx.strokeStyle = C.red; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(50, 160); ctx.lineTo(50 + a * s, 160); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(50, 190); ctx.lineTo(50 + b * s, 190); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(50, 220); ctx.lineTo(50 + c * s, 220); ctx.stroke();
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('a = ' + a.toFixed(1), 60 + a * s, 160); ctx.fillText('b = 5', 60 + b * s, 190); ctx.fillText('c = 7', 60 + c * s, 220);
      ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif";
      ctx.fillText('a + b = ' + (a + b).toFixed(1) + ' ≤ 7：两条短边接起来都够不到第三边的长度', 50, 256);
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('判断三条线段能否组成三角形，只需检查：较短两边之和 > 最长边。', 24, 40);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('三角形具有稳定性；三边确定时三角形的形状和大小就唯一确定（SSS）。', 24, H - 18);
    $('fb').textContent = 'a = ' + a.toFixed(1) + '，b = 5，c = 7：' + (ok ? 'a + b > c，能围成三角形。' : 'a + b ≤ c，不能围成三角形。');
  } else {
    const n = 3 + Math.floor(p / 10), sum = (n - 2) * 180, each = sum / n;
    setStat('a', '多边形内角和', C.blue); setStat('b', 'n = ' + n + ' 边形');
    setStat('c', '(n − 2) × 180° = ' + sum + '°', C.teal); setStat('d', '每个内角 = ' + each.toFixed(1) + '°（正 n 边形）');
    const cx = Math.min(W * 0.36, 230), cy = 172, r = 100;
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.2;
    ctx.beginPath();
    for(let i = 0; i < n; i++){
      const a = -Math.PI / 2 + i * Math.PI * 2 / n;
      const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.closePath(); ctx.stroke();
    // 从一个顶点出发的对角线
    ctx.strokeStyle = 'rgba(15,110,86,.7)'; ctx.lineWidth = 1.4; ctx.setLineDash([4, 3]);
    const v0 = [-Math.PI / 2, cx + Math.cos(-Math.PI / 2) * r, cy + Math.sin(-Math.PI / 2) * r];
    for(let i = 2; i < n - 1; i++){
      const a = -Math.PI / 2 + i * Math.PI * 2 / n;
      ctx.beginPath(); ctx.moveTo(v0[1], v0[2]); ctx.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); ctx.stroke();
    }
    ctx.setLineDash([]);
    // 三角形填色
    for(let i = 1; i < n - 1; i++){
      const a1 = -Math.PI / 2 + i * Math.PI * 2 / n, a2 = -Math.PI / 2 + (i + 1) * Math.PI * 2 / n;
      ctx.fillStyle = i % 2 ? 'rgba(42,92,143,.10)' : 'rgba(15,110,86,.10)';
      ctx.beginPath(); ctx.moveTo(v0[1], v0[2]); ctx.lineTo(cx + Math.cos(a1) * r, cy + Math.sin(a1) * r); ctx.lineTo(cx + Math.cos(a2) * r, cy + Math.sin(a2) * r); ctx.closePath(); ctx.fill();
    }
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('从 1 个顶点出发可作 ' + (n - 3) + ' 条对角线，把 n 边形分成 ' + (n - 2) + ' 个三角形', Math.max(cx + r + 30, W * 0.62), 100);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('每个三角形内角和 180°，', Math.max(cx + r + 30, W * 0.62), 132);
    ctx.fillText('所以 n 边形内角和 = (n − 2) × 180°', Math.max(cx + r + 30, W * 0.62), 156);
    ctx.fillText('外角和恒为 360°', Math.max(cx + r + 30, W * 0.62), 190);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('四边形 360°、五边形 540°、六边形 720°……每增加一条边，内角和增加 180°。', 24, H - 18);
    $('fb').textContent = 'n = ' + n + ' 时，内角和 = (n − 2) × 180° = ' + sum + '°，正 ' + n + ' 边形每个内角 ' + each.toFixed(1) + '°。';
  }
}
''',
    explain=dict(
        principle='三角形内角和定理：任意三角形的三个内角之和等于 180°（过顶点作对边平行线，把三个角拼成平角）。推论：直角三角形的两个锐角互余；三角形的一个外角等于与它不相邻的两个内角之和。三边关系：三角形任意两边之和大于第三边，任意两边之差小于第三边。n 边形内角和 = (n − 2) × 180°，外角和为 360°。',
        howto='切换「内角和 / 外角 / 三边关系 / 多边形内角和」四个视图，拖动参数滑杆：看角的读数、外角与内角的关系、三条线段能否围成三角形，以及多边形被分成几个三角形。',
        conclusion='内角和恒为 180°，外角等于不相邻两内角之和；较短两边之和大于最长边才能围成三角形；n 边形从一个顶点可分成 (n − 2) 个三角形，内角和 (n − 2)×180°。',
        pitfall='三角形三边关系只要检验“较短两边之和 > 最长边”即可，不必三组都算；“两边之和大于第三边”中的边必须是三角形的三条边，不是任意三条线段；外角是与它不相邻的两个内角之和，不是与它相邻的内角；多边形内角和公式里是 (n − 2) 不是 (n − 1)。',
    ),
))

# ───────────────────────── 5. 整式乘法与因式分解实验室（八上 第十四章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/整式乘法与因式分解实验室.html',
    title='整式乘法与因式分解实验室', subject='数学', grade='初中', topic='整式的乘法与因式分解',
    difficulty='中', priority='A', cognitive='表征',
    desc='拖动 a、b，用面积模型看多项式乘法、完全平方、平方差公式，并反向理解因式分解',
    sub='(x + a)(x + b) 展开后为什么有四项？因式分解和整式乘法是什么关系？',
    stats=[('a', '当前内容', '(x+a)(x+b)'), ('b', '展开 / 分解结果', '—'), ('c', '数值验证 x = 1', '—'), ('d', '口诀', '—')],
    controls=[('buttons', 'mode', '选择内容', [('mul', '多项式乘法'), ('sq', '完全平方'), ('diff', '平方差'), ('fac', '因式分解')], 'mul', 'grid-column:1/-1'),
              ('range', 'a', '参数 a', -6, 6, 1, 2),
              ('range', 'b', '参数 b', -6, 6, 1, 3)],
    script=r'''
function poly(a, b){ return a >= 0 ? '+ ' + a : '− ' + (-a); }
function term(coef, v){ if(coef === 0) return '0'; const c = coef === 1 ? '' : coef === -1 ? '−' : coef; return c + v; }
function fmt(parts){
  let s = '';
  parts.forEach(p => { if(p[0] === 0) return; s += (s === '' ? (p[0] < 0 ? '−' : '') : (p[0] < 0 ? ' − ' : ' + ')) + (Math.abs(p[0]) === 1 && p[1] !== '' ? '' : Math.abs(p[0])) + p[1]; });
  return s === '' ? '0' : s;
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const a = S.a, b = S.b, x = 1;
  ctx.textBaseline = 'middle';
  if(S.mode === 'mul' || S.mode === 'fac'){
    const res = fmt([[1, 'x²'], [a + b, 'x'], [a * b, '']]);
    const facTxt = '(x ' + poly(a, '') + ')(x ' + poly(b, '') + ')';
    setStat('a', S.mode === 'mul' ? '(x ' + poly(a, '') + ')(x ' + poly(b, '') + ')' : 'x² ' + poly(a + b, '') + 'x ' + poly(a * b, ''));
    setStat('b', S.mode === 'mul' ? res : facTxt, C.teal);
    setStat('c', (1 + a) * (1 + b) + ' = ' + (1 + (a + b) + a * b), C.ink2);
    setStat('d', 'x² + (a+b)x + ab');
    // 表格法
    const tx = 60, ty = 70, cw = 120, ch = 54;
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('表格法（面积模型）：(x ' + poly(a, '') + ')(x ' + poly(b, '') + ')', tx, 36);
    const cells = [['×', 'x', b + ''], ['x', 'x²', b + 'x'], [a + '', a + 'x', a * b + '']];
    for(let r = 0; r < 3; r++){
      for(let c = 0; c < 3; c++){
        const px = tx + c * cw, py = ty + r * ch;
        ctx.fillStyle = (r === 0 || c === 0) ? '#f2f0ea' : (r === c ? C.blueL : C.tealL);
        ctx.strokeStyle = C.border; ctx.lineWidth = 1.2; ctx.fillRect(px, py, cw, ch); ctx.strokeRect(px, py, cw, ch);
        ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
        ctx.fillText(cells[r][c], px + cw / 2, py + ch / 2);
      }
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('四个小格相加：x² ' + poly(b, '') + 'x ' + poly(a, '') + 'x ' + poly(a * b, '') + ' = ' + res, tx, ty + 3 * ch + 26);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('整式乘法：把乘积展开成和；因式分解：把和化成几个因式的积，两者互为逆变形。', tx, ty + 3 * ch + 52);
    $('fb').textContent = S.mode === 'mul' ? '(x ' + poly(a, '') + ')(x ' + poly(b, '') + ') = ' + res + '（x² + (a+b)x + ab）。' : 'x² ' + poly(a + b, '') + 'x ' + poly(a * b, '') + ' = ' + facTxt + '（十字相乘：找两数积为 ' + (a * b) + '、和为 ' + (a + b) + '）。';
  } else if(S.mode === 'sq'){
    const s1 = a + b;
    setStat('a', '(a ± b)² 公式', C.blue);
    setStat('b', '(a + b)² = a² + 2ab + b²；(a − b)² = a² − 2ab + b²', C.teal);
    setStat('c', '取 a = ' + Math.abs(a) + '，b = ' + Math.abs(b) + ' 时：' + ((Math.abs(a) + Math.abs(b)) ** 2) + ' = ' + (Math.abs(a) ** 2 + 2 * Math.abs(a) * Math.abs(b) + Math.abs(b) ** 2), C.ink2);
    setStat('d', '首平方，尾平方，积的 2 倍放中央');
    // 面积图
    const A = Math.abs(a), B = Math.abs(b), u = Math.min(260 / (A + B), 26), ax = 70, ay = 70;
    const S1 = A * u, S2 = B * u;
    ctx.fillStyle = C.blueL; ctx.fillRect(ax, ay, S1, S1);
    ctx.fillStyle = C.tealL; ctx.fillRect(ax + S1, ay + S1, S2, S2);
    ctx.fillStyle = C.amberL; ctx.fillRect(ax + S1, ay, S2, S1); ctx.fillRect(ax, ay + S1, S1, S2);
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.strokeRect(ax, ay, S1 + S2, S1 + S2);
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(ax + S1, ay); ctx.lineTo(ax + S1, ay + S1 + S2); ctx.moveTo(ax, ay + S1); ctx.lineTo(ax + S1 + S2, ay + S1); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('a²', ax + S1 / 2, ay + S1 / 2);
    ctx.fillStyle = C.teal; ctx.fillText('b²', ax + S1 + S2 / 2, ay + S1 + S2 / 2);
    ctx.fillStyle = C.amber; ctx.fillText('ab', ax + S1 + S2 / 2, ay + S1 / 2); ctx.fillText('ab', ax + S1 / 2, ay + S1 + S2 / 2);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('大正方形面积 = (a + b)² = a² + ab + ab + b² = a² + 2ab + b²', 70, ay + S1 + S2 + 28);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('(a − b)² 可看作边长为 a 的正方形去掉两个 ab 再补回 b²：a² − 2ab + b²。', 70, ay + S1 + S2 + 52);
    $('fb').textContent = '(a + b)² = a² + 2ab + b²，(a − b)² = a² − 2ab + b²；中间项是 2ab，不要漏掉。';
  } else {
    const aa = Math.abs(a), bb = Math.abs(b);
    setStat('a', '平方差公式', C.blue); setStat('b', '(a + b)(a − b) = a² − b²', C.teal);
    setStat('c', '取 a = ' + aa + '，b = ' + bb + '：(' + aa + ' + ' + bb + ')(' + aa + ' − ' + bb + ') = ' + (aa * aa - bb * bb), C.ink2);
    setStat('d', '相同项的平方 − 相反项的平方');
    const u = 24, A = aa * u, B = bb * u, ax = 80, ay = 60;
    ctx.fillStyle = C.blueL; ctx.fillRect(ax, ay, A, A);
    ctx.fillStyle = '#fff'; ctx.fillRect(ax + A - B, ay + A - B, B, B);
    ctx.strokeStyle = C.red; ctx.lineWidth = 2; ctx.strokeRect(ax + A - B, ay + A - B, B, B);
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.strokeRect(ax, ay, A, A);
    ctx.fillStyle = C.blueD; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('a²', ax + A * 0.3, ay + A * 0.3);
    ctx.fillStyle = C.red; ctx.fillText('b²', ax + A - B / 2, ay + A - B / 2);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('大正方形面积 a² 减去小正方形面积 b²，剩下的图形可拼成长 (a+b)、宽 (a−b) 的长方形。', 80, ay + A + 28);
    ctx.fillText('所以 (a + b)(a − b) = a² − b²。', 80, ay + A + 52);
    $('fb').textContent = '平方差公式：(a + b)(a − b) = a² − b²；只有符号相反的两项相乘才能用平方差。';
  }
}
''',
    explain=dict(
        principle='整式的乘法用分配律展开：(x + a)(x + b) = x² + (a + b)x + ab，可用“表格法/面积模型”四个小格相加理解。乘法公式：完全平方 (a ± b)² = a² ± 2ab + b²；平方差 (a + b)(a − b) = a² − b²。因式分解是把多项式化成几个整式的积，与整式乘法互为逆变形；x² + (a + b)x + ab = (x + a)(x + b)（十字相乘）。',
        howto='切换「多项式乘法 / 完全平方 / 平方差 / 因式分解」，拖动 a、b 滑杆，看表格或面积图中各块面积的变化与代数结果。',
        conclusion='(x + a)(x + b) 展开是四项合并后的三项；完全平方有三项且中间项为 ±2ab；平方差是两项之差；因式分解要分解到每个因式都不能再分解为止。',
        pitfall='(a + b)² ≠ a² + b²，中间项 2ab 不能漏；平方差是 a² − b²（两项都是平方且符号相反）；因式分解时提出公因式后要注意另一个因式的符号，如 −x² + 4 = −(x² − 4) = −(x + 2)(x − 2)。',
    ),
))

# ───────────────────────── 6. 分式化简与运算实验室（八上 第十五章 分式）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/分式化简与运算实验室.html',
    title='分式化简与运算实验室', subject='数学', grade='初中', topic='分式',
    difficulty='中', priority='A', cognitive='分析',
    desc='切换分式求值、约分、异分母加减与分式方程，看每一步变形与取值限制（定义域）',
    sub='分式有意义需要满足什么条件？解分式方程为什么必须检验？',
    stats=[('a', '表达式', '—'), ('b', '化简 / 求解', '—'), ('c', '当前值 / 解', '—'), ('d', '注意', '—')],
    controls=[('buttons', 'mode', '内容', [('val', '分式求值'), ('sim', '约分'), ('op', '异分母加减'), ('eq', '分式方程')], 'val', 'grid-column:1/-1'),
              ('range', 'x', 'x 的取值', -4, 4, 0.5, 2),
              ('range', 'k', '参数 k（分式方程）', 1, 6, 1, 2)],
    script=r'''
function fracText(n, d, x, y, size, col){
  ctx.textAlign = 'center'; ctx.fillStyle = col || C.ink; ctx.font = "bold " + size + "px 'Noto Sans SC',sans-serif";
  ctx.fillText(n, x, y - size * 0.62);
  ctx.fillText(d, x, y + size * 0.62);
  ctx.strokeStyle = col || C.ink; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(x - size * 0.95, y); ctx.lineTo(x + size * 0.95, y); ctx.stroke();
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const x = S.x, k = S.k;
  ctx.textBaseline = 'middle';
  let expr, simp, valTxt, note, steps = [];
  if(S.mode === 'val'){
    expr = '(x² − 1) / (x + 1)';
    simp = 'x − 1（x ≠ −1）';
    if(x === -1){ valTxt = '无意义（分母 x + 1 = 0）'; note = 'x = −1 时原分式无意义，不能代入'; }
    else { valTxt = '((' + x + ')² − 1) / (' + x + ' + 1) = ' + (x - 1); note = '化简后为 x − 1，但必须保留 x ≠ −1'; }
    steps = ['分子因式分解：x² − 1 = (x + 1)(x − 1)', '约去公因式 (x + 1)（需 x + 1 ≠ 0）', '得 x − 1，定义域 x ≠ −1'];
  } else if(S.mode === 'sim'){
    expr = '(x² − 4) / (x² + 2x)';
    simp = '(x − 2) / x（x ≠ 0 且 x ≠ −2）';
    if(x === 0 || x === -2){ valTxt = '无意义（分母为 0）'; note = 'x = 0 或 x = −2 时原分式无意义'; }
    else valTxt = '((' + x + ')² − 4) / ((' + x + ')² + 2×' + x + ') = ' + ((x - 2) / x).toFixed(2);
    steps = ['分子：x² − 4 = (x + 2)(x − 2)', '分母：x² + 2x = x(x + 2)', '约去公因式 (x + 2) 得 (x − 2)/x'];
  } else if(S.mode === 'op'){
    expr = '1/x + 1/(x + 1)';
    simp = '(2x + 1) / (x(x + 1))';
    if(x === 0 || x === -1){ valTxt = '无意义（有分母为 0）'; note = 'x = 0 或 x = −1 时原式无意义'; }
    else valTxt = (1 / x + 1 / (x + 1)).toFixed(3) + '（通分结果代入一致）';
    steps = ['最简公分母：x(x + 1)', '1/x = (x + 1) / (x(x + 1))', '1/(x+1) = x / (x(x + 1))', '相加得 (2x + 1) / (x(x + 1))'];
  } else {
    expr = '1/(x − 1) = k/(x + 1)';
    if(k === 1){ simp = '无解'; valTxt = '无解（化简后 2 = 0 不成立）'; note = 'k = 1 时方程无解'; }
    else {
      const sol = (k + 1) / (k - 1);
      simp = 'x = (k + 1)/(k − 1)';
      valTxt = 'x = ' + (+sol.toFixed(2)) + (sol === 1 || sol === -1 ? '（是增根，舍去）' : '（经检验是原方程的解）');
      note = '去分母后必须检验：使原分母为 0 的根是增根';
    }
    steps = ['两边同乘 (x − 1)(x + 1)：x + 1 = k(x − 1)', '整理：(1 − k)x = −k − 1', 'k ≠ 1 时 x = (k + 1)/(k − 1)', '检验：x ≠ 1 且 x ≠ −1'];
  }
  setStat('a', expr, C.blue); setStat('b', simp, C.teal); setStat('c', valTxt); setStat('d', note, C.amber);
  // 画布：大号分式 + 步骤
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('式子：' + expr, 28, 34);
  if(S.mode === 'val' || S.mode === 'sim'){
    const n1 = S.mode === 'val' ? 'x² − 1' : 'x² − 4', d1 = S.mode === 'val' ? 'x + 1' : 'x² + 2x';
    const n2 = S.mode === 'val' ? 'x − 1' : 'x − 2', d2 = S.mode === 'val' ? '1' : 'x';
    fracText(n1, d1, W * 0.2, 140, 20, C.blue);
    ctx.fillStyle = C.ink2; ctx.font = "bold 22px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('=', W * 0.36, 140);
    fracText(n2, d2, W * 0.52, 140, 20, C.teal);
  } else if(S.mode === 'op'){
    ctx.fillStyle = C.blue; ctx.font = "bold 20px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('1/x + 1/(x+1)', W * 0.28, 140);
    ctx.fillStyle = C.ink2; ctx.fillText('=', W * 0.5, 140);
    fracText('2x + 1', 'x(x + 1)', W * 0.7, 140, 20, C.teal);
  } else {
    fracText('1', 'x − 1', W * 0.22, 140, 20, C.blue);
    ctx.fillStyle = C.ink2; ctx.font = "bold 22px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('=', W * 0.34, 140);
    fracText(k + '', 'x + 1', W * 0.47, 140, 20, C.blue);
    ctx.fillStyle = C.teal; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('→  ' + valTxt, W * 0.58, 140);
  }
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('步骤', 28, 218);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
  steps.forEach((s, i) => ctx.fillText((i + 1) + '. ' + s, 28, 244 + i * 22));
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('分式有意义的条件：分母 ≠ 0；分式的基本性质：分子分母同乘（除以）同一个不为 0 的整式，分式的值不变。', 28, H - 14);
  $('fb').textContent = expr + ' → ' + simp + '；' + note + '。';
}
''',
    explain=dict(
        principle='分式有意义的条件是分母不为 0；分式的基本性质：分子与分母同乘（或除以）同一个不等于 0 的整式，分式的值不变。约分是把分子分母的公因式约去；异分母分式加减先通分（找最简公分母）再按同分母法则计算；解分式方程先去分母化为整式方程，求出解后必须检验是否使原分母为 0（增根）。',
        howto='切换「分式求值 / 约分 / 异分母加减 / 分式方程」，拖动 x 与 k 滑杆，看大号分式的变形、代入结果与每一步说明。',
        conclusion='化简分式先因式分解分子分母再约分，并保留分母不为 0 的限制；异分母加减通分为最简公分母；分式方程必须验根，增根要舍去。',
        pitfall='约分只能约去公因式，不能约去加减项（如 (x+1)/(x+2) 不能约 x）；代入求值时若使分母为 0 则原式无意义，不能先化简再代入“绕过”限制；解分式方程去分母后得到的根可能使原分母为 0，必须检验；通分时每一项都要乘，别漏乘。',
    ),
))

# ───────────────────────── 7. 二次根式实验室（八下 第十六章 二次根式）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/二次根式实验室.html',
    title='二次根式实验室', subject='数学', grade='初中', topic='二次根式',
    difficulty='易', priority='A', cognitive='分析',
    desc='调节被开方数，看二次根式化简、乘除、加减与分母有理化的过程，并在数轴上定位 √a',
    sub='√72 为什么等于 6√2？√8 + √18 能合并吗？',
    stats=[('a', '表达式', '—'), ('b', '化简结果', '—'), ('c', '近似值', '—'), ('d', '说明', '—')],
    controls=[('buttons', 'mode', '内容', [('simp', '化简 √a'), ('mul', '乘法 √a·√b'), ('add', '加法 √a + √b'), ('den', '分母有理化')], 'simp', 'grid-column:1/-1'),
              ('range', 'a', '被开方数 a', 2, 200, 1, 72),
              ('range', 'b', '被开方数 b', 2, 30, 1, 8)],
    script=r'''
function simp(n){
  let m = 1;
  for(let i = Math.floor(Math.sqrt(n)); i >= 2; i--){ if(n % (i * i) === 0){ m = i; n = n / (i * i); break; } }
  return [m, n];
}
function rad(m, n){ if(n === 1) return m + ''; return (m === 1 ? '' : m) + '√' + n; }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const a = S.a, b = S.b;
  let expr, res, note;
  ctx.textBaseline = 'middle';
  if(S.mode === 'simp'){
    const [m, n] = simp(a);
    expr = '√' + a; res = rad(m, n);
    note = m > 1 ? '把 a 分解成 m²·n：√(m²·n) = m√n' : 'a 不含平方数因数，已是最简二次根式';
    setStat('a', expr, C.blue); setStat('b', res, C.teal); setStat('c', Math.sqrt(a).toFixed(3)); setStat('d', note, C.amber);
  } else if(S.mode === 'mul'){
    const [m, n] = simp(a * b);
    expr = '√' + a + ' · √' + b; res = '√' + (a * b) + ' = ' + rad(m, n);
    note = '√a · √b = √(ab)（a ≥ 0，b ≥ 0）';
    setStat('a', expr, C.blue); setStat('b', res, C.teal); setStat('c', (Math.sqrt(a) * Math.sqrt(b)).toFixed(3)); setStat('d', note, C.amber);
  } else if(S.mode === 'add'){
    const [m1, n1] = simp(a), [m2, n2] = simp(b);
    expr = '√' + a + ' + √' + b; res = rad(m1, n1) + ' + ' + rad(m2, n2);
    if(n1 === n2){ res += ' = ' + rad(m1 + m2, n1); note = '化成最简二次根式后被开方数相同，是同类二次根式，可以合并'; }
    else note = '被开方数不同，不是同类二次根式，不能合并';
    setStat('a', expr, C.blue); setStat('b', res, C.teal); setStat('c', (Math.sqrt(a) + Math.sqrt(b)).toFixed(3)); setStat('d', note, C.amber);
  } else {
    const [m, n] = simp(a);
    expr = '1 / √' + a; res = '√' + a + ' / ' + a + ' = ' + rad(m, n) + ' / ' + (a / m / m);
    note = '分子分母同乘 √a：1/√a = √a/a';
    setStat('a', expr, C.blue); setStat('b', res, C.teal); setStat('c', (1 / Math.sqrt(a)).toFixed(4)); setStat('d', note, C.amber);
  }
  ctx.fillStyle = C.ink; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(expr + '  =  ' + res, 28, 40);
  // 数轴定位 √a（取当前主要数值）
  const target = S.mode === 'mul' ? a * b : S.mode === 'add' ? a : a;
  const val = Math.sqrt(target), R = Math.max(4, Math.ceil(val));
  const x0 = 50, x1 = W - 50, y0 = 160;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y0); ctx.stroke();
  arrow(ctx, x1 - 8, y0, x1 + 4, y0, C.ink2, 2, 7);
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3; ctx.textAlign = 'center';
  for(let i = 0; i <= R; i++){
    const px = x0 + (x1 - x0) * i / R;
    ctx.strokeStyle = C.ink3; ctx.beginPath(); ctx.moveTo(px, y0 - 4); ctx.lineTo(px, y0 + 4); ctx.stroke();
    ctx.fillText(i, px, y0 + 16);
  }
  // 正方形面积模型：边长 √target
  const side = Math.min(120, 60 + val * 6), sx = 80, sy = 210;
  ctx.fillStyle = 'rgba(42,92,143,.10)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
  ctx.strokeRect(sx, sy, side, side);
  ctx.fillStyle = C.blueD; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('面积 = ' + target, sx + side / 2, sy + side / 2 - 8);
  ctx.fillText('边长 = √' + target + ' ≈ ' + val.toFixed(2), sx + side / 2, sy + side / 2 + 12);
  const px = x0 + (x1 - x0) * Math.min(val, R) / R;
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(px, y0, 6, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.teal; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('√' + target + ' ≈ ' + val.toFixed(2), px, y0 - 18);
  // 右侧规则
  const rx = sx + side + 40;
  if(W - rx > 140){
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('二次根式的性质', rx, 230);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ['(√a)² = a（a ≥ 0）', '√(a²) = |a|', '√a · √b = √(ab)（a ≥ 0，b ≥ 0）', '√a / √b = √(a/b)（a ≥ 0，b > 0）'].forEach((s, i) => ctx.fillText(s, rx, 258 + i * 22));
  }
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('最简二次根式：被开方数不含能开得尽方的因数，也不含分母；同类二次根式才能合并。', 28, H - 14);
  $('fb').textContent = expr + ' = ' + res + ' ≈ ' + (S.mode === 'simp' ? Math.sqrt(a) : S.mode === 'mul' ? Math.sqrt(a * b) : S.mode === 'add' ? Math.sqrt(a) + Math.sqrt(b) : 1 / Math.sqrt(a)).toFixed(3) + '；' + note + '。';
}
''',
    explain=dict(
        principle='二次根式 √a（a ≥ 0）表示非负数 a 的算术平方根。性质：(√a)² = a（a ≥ 0），√(a²) = |a|，√a·√b = √(ab)（a ≥ 0，b ≥ 0），√a/√b = √(a/b)（a ≥ 0，b > 0）。化简时把被开方数分解出完全平方数因数：√(m²n) = m√n；化成最简二次根式后，被开方数相同的二次根式是同类二次根式，可以合并（系数相加减）。',
        howto='切换「化简 / 乘法 / 加法 / 分母有理化」，拖动 a、b 滑杆，看化简结果、数轴上 √a 的位置和面积模型（正方形面积 = 被开方数，边长 = 算术平方根）。',
        conclusion='√a 的化简要把平方因数开出来；√a·√b = √(ab) 让乘法合并成一个根号；只有同类二次根式才能相加减；分母有理化常分子分母同乘 √a。',
        pitfall='√(a + b) ≠ √a + √b；√a + √b 一般不能合并，只有化成最简二次根式后被开方数相同才行；√(a²) = |a| 而不是 a（a 可能为负）；分母有理化时分子分母要同乘，不要只乘分母。',
    ),
))

# ───────────────────────── 8. 平行四边形与特殊四边形实验室（八下 第十八章 平行四边形）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/平行四边形与特殊四边形实验室.html',
    title='平行四边形与特殊四边形实验室', subject='数学', grade='初中', topic='平行四边形',
    difficulty='中', priority='A', cognitive='比较',
    desc='切换平行四边形、矩形、菱形、正方形，拖动边长与夹角，看对角线、面积与性质的变化',
    sub='矩形、菱形、正方形分别是在平行四边形的基础上加了什么条件？',
    stats=[('a', '当前图形', '平行四边形'), ('b', '边长', '—'), ('c', '对角线', '—'), ('d', '面积 / 性质', '—')],
    controls=[('buttons', 'shape', '四边形', [('para', '平行四边形'), ('rect', '矩形'), ('rhom', '菱形'), ('sq', '正方形')], 'para', 'grid-column:1/-1'),
              ('range', 'a', '底 / 边长 a', 4, 12, 1, 9),
              ('range', 'b', '邻边 b（矩形为宽）', 3, 10, 1, 6),
              ('range', 'ang', '夹角 θ', 30, 150, 5, 70, '°')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  let a = S.a, b = S.b, th = S.ang * Math.PI / 180, name = '平行四边形';
  if(S.shape === 'rect'){ th = Math.PI / 2; name = '矩形'; }
  if(S.shape === 'rhom'){ b = a; name = '菱形'; }
  if(S.shape === 'sq'){ b = a; th = Math.PI / 2; name = '正方形'; }
  const s = Math.min(180 / Math.max(a, b), 26);
  const cx = Math.min(W * 0.34, 250), cy = 180;
  const ux = a * s, uy = 0, vx = b * s * Math.cos(th), vy = -b * s * Math.sin(th);
  const ox = cx - (ux + vx) / 2, oy = cy - vy / 2;
  const P = [[ox, oy], [ox + ux, oy], [ox + ux + vx, oy + vy], [ox + vx, oy + vy]];
  ctx.fillStyle = 'rgba(42,92,143,.10)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
  ctx.beginPath(); P.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); ctx.fill(); ctx.stroke();
  // 对角线
  ctx.strokeStyle = C.amber; ctx.lineWidth = 1.6; ctx.setLineDash([6, 4]);
  ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); ctx.lineTo(P[2][0], P[2][1]); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(P[1][0], P[1][1]); ctx.lineTo(P[3][0], P[3][1]); ctx.stroke();
  ctx.setLineDash([]);
  // 直角标记
  if(S.shape === 'rect' || S.shape === 'sq'){
    ctx.strokeStyle = C.teal; ctx.lineWidth = 1.6; ctx.strokeRect(P[0][0], P[0][1] - 12, 12, 12);
  }
  if(S.shape === 'rhom' || S.shape === 'sq'){
    // 对角线交点处标垂直
    const mx = (P[0][0] + P[2][0]) / 2, my = (P[0][1] + P[2][1]) / 2;
    ctx.strokeStyle = C.red; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.arc(mx, my, 3, 0, Math.PI * 2); ctx.fillStyle = C.red; ctx.fill();
  }
  ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('a = ' + a, (P[0][0] + P[1][0]) / 2, P[0][1] + 16);
  ctx.fillText('b = ' + b, (P[0][0] + P[3][0]) / 2 - 10, (P[0][1] + P[3][1]) / 2);
  // 对角线长度
  const d1 = Math.sqrt((ux + vx) ** 2 + vy ** 2) / s, d2 = Math.sqrt((ux - vx) ** 2 + vy ** 2) / s;
  const area = a * b * Math.sin(th);
  setStat('a', name, C.blue);
  setStat('b', S.shape === 'rhom' || S.shape === 'sq' ? '边长 ' + a + '（四边相等）' : 'a = ' + a + '，b = ' + b + (S.shape === 'para' ? '，夹角 ' + S.ang + '°' : ''));
  setStat('c', 'd₁ ≈ ' + d1.toFixed(2) + '，d₂ ≈ ' + d2.toFixed(2), C.amber);
  setStat('d', '面积 = ' + area.toFixed(1) + '；' + (S.shape === 'para' ? '对边平行且相等、对角相等、对角线互相平分' : S.shape === 'rect' ? '四个角都是直角、对角线相等且互相平分' : S.shape === 'rhom' ? '四边相等、对角线互相垂直且平分每组对角' : '四边相等、四角直角、对角线相等且互相垂直平分'), C.teal);
  // 右侧性质列表
  const rx = cx + Math.max(a, b) * s * 0.9 + 40, rw = W - rx - 20;
  if(rw > 130){
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText(name + '的性质', rx, 72);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    const lines = S.shape === 'para' ? ['两组对边分别平行且相等', '两组对角分别相等', '对角线互相平分', '是中心对称图形'] :
      S.shape === 'rect' ? ['有一个角是直角的平行四边形', '四个角都是直角', '对角线相等且互相平分', '轴对称图形（2 条对称轴）'] :
      S.shape === 'rhom' ? ['有一组邻边相等的平行四边形', '四条边都相等', '对角线互相垂直平分', '每条对角线平分一组对角'] :
      ['有一组邻边相等且有一个角是直角', '四边相等、四角都是直角', '对角线相等且互相垂直平分', '既是矩形又是菱形'];
    lines.forEach((s2, i) => ctx.fillText('· ' + s2, rx, 102 + i * 24));
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('面积 = 底 × 高 = ab·sinθ', rx, 102 + 5 * 24 + 10);
  }
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('判定：先证平行四边形，再加“一个直角”得矩形、加“一组邻边相等”得菱形、两者兼具得正方形。', 28, H - 18);
  $('fb').textContent = name + '：a = ' + a + '，b = ' + b + '，θ = ' + (th * 180 / Math.PI).toFixed(0) + '°；对角线 ' + d1.toFixed(2) + ' 与 ' + d2.toFixed(2) + '，面积 ' + area.toFixed(1) + '。';
}
''',
    explain=dict(
        principle='平行四边形：两组对边分别平行，对边相等、对角相等、对角线互相平分，是中心对称图形。矩形：有一个角是直角的平行四边形，四个角都是直角、对角线相等；菱形：有一组邻边相等的平行四边形，四边相等、对角线互相垂直且平分每组对角；正方形：既是矩形又是菱形，四边相等、四角直角、对角线相等且互相垂直平分。面积 = 底 × 高 = ab·sinθ。',
        howto='切换平行四边形、矩形、菱形、正方形，拖动边长 a、b 与夹角滑杆，看图形形状、对角线长度与面积的变化，对照右侧性质列表。',
        conclusion='矩形、菱形、正方形都是特殊的平行四边形；矩形由“角”特殊化（加直角），菱形由“边”特殊化（加邻边相等），正方形两者兼有；对角线在矩形中相等、在菱形中互相垂直。',
        pitfall='对角线相等的四边形不一定是矩形（如等腰梯形），还必须先满足是平行四边形；对角线互相垂直的四边形不一定是菱形；菱形的面积可以用对角线乘积的一半，但一般平行四边形不行；正方形既是矩形又是菱形，但矩形不一定是正方形。',
    ),
))

# ───────────────────────── 9. 一元二次方程实验室（九上 第二十一章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/一元二次方程实验室.html',
    title='一元二次方程实验室', subject='数学', grade='初中', topic='一元二次方程',
    difficulty='中', priority='A', cognitive='分析',
    desc='调节 a、b、c，观察判别式、求根公式、因式分解与抛物线交点，理解方程与函数的关系',
    sub='判别式 Δ 的符号怎样决定方程的根？方程的根在图像上对应什么？',
    stats=[('a', '方程', 'x² − 5x + 6 = 0'), ('b', '判别式 Δ', '1'), ('c', '根', 'x₁ = 3，x₂ = 2'), ('d', '图像与 x 轴', '两个交点')],
    controls=[('buttons', 'mode', '内容', [('plot', '图像与根'), ('formula', '求根公式'), ('factor', '因式分解')], 'plot', 'grid-column:1/-1'),
              ('range', 'a', '二次项系数 a', 1, 5, 1, 1),
              ('range', 'b', '一次项系数 b', -8, 8, 1, -5),
              ('range', 'c', '常数项 c', -10, 10, 1, 6)],
    script=r'''
function fmtEq(a, b, c){
  let s = (a === 1 ? '' : a) + 'x²';
  if(b !== 0) s += (b > 0 ? ' + ' : ' − ') + (Math.abs(b) === 1 ? '' : Math.abs(b)) + 'x';
  if(c !== 0) s += (c > 0 ? ' + ' : ' − ') + Math.abs(c);
  return s + ' = 0';
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const a = S.a, b = S.b, c = S.c, D = b * b - 4 * a * c;
  let rootTxt, rel, col;
  if(D > 0){ const r1 = (-b + Math.sqrt(D)) / (2 * a), r2 = (-b - Math.sqrt(D)) / (2 * a); rootTxt = 'x₁ = ' + (+r1.toFixed(2)) + '，x₂ = ' + (+r2.toFixed(2)); rel = '两个交点'; col = C.teal; }
  else if(D === 0){ rootTxt = 'x₁ = x₂ = ' + (+(-b / (2 * a)).toFixed(2)); rel = '一个交点（相切）'; col = C.amber; }
  else { rootTxt = '没有实数根'; rel = '没有交点'; col = C.red; }
  setStat('a', fmtEq(a, b, c)); setStat('b', D + (D > 0 ? ' > 0' : D === 0 ? ' = 0' : ' < 0'), col);
  setStat('c', rootTxt, col); setStat('d', rel);
  // 坐标系
  const ox = W * 0.36, oy = 190, u = 22;
  const xv = -b / (2 * a), xmin = xv - 4, xmax = xv + 4;
  const ys = [];
  for(let k = 0; k <= 100; k++){ const xx = xmin + (xmax - xmin) * k / 100; ys.push(a * xx * xx + b * xx + c); }
  const ymin = Math.min(...ys), ymax = Math.max(...ys), yspan = Math.max(1, ymax - ymin);
  const X = v => ox + (v - xv) * u * (Math.min(W * 0.36, 300) / 150) / 1.0;
  const sx = Math.min(W * 0.36, 320) / (xmax - xmin);
  const PX = v => ox - (xmax - xmin) / 2 * sx + (v - xmin) * sx;
  const PY = v => oy + 40 - (v - ymin) / yspan * 170;
  const yAxis = Math.max(30, Math.min(310, PY(0)));
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  for(let i = -6; i <= 6; i++){
    const gx = PX(xv + i), gy = yAxis + i * 22;
    ctx.strokeStyle = '#f1efe8'; ctx.beginPath(); ctx.moveTo(gx, 30); ctx.lineTo(gx, 310); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(20, gy); ctx.lineTo(W * 0.72, gy); ctx.stroke();
  }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(20, yAxis); ctx.lineTo(W * 0.72, yAxis); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(PX(0), 24); ctx.lineTo(PX(0), 320); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('x', W * 0.72 - 8, yAxis + 12); ctx.fillText('y', PX(0) + 10, 30);
  // 抛物线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4; ctx.beginPath();
  for(let k = 0; k <= 100; k++){ const xx = xmin + (xmax - xmin) * k / 100; const yy = a * xx * xx + b * xx + c; k === 0 ? ctx.moveTo(PX(xx), PY(yy)) : ctx.lineTo(PX(xx), PY(yy)); }
  ctx.stroke();
  // 对称轴
  ctx.setLineDash([5, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2;
  ctx.beginPath(); ctx.moveTo(PX(xv), 24); ctx.lineTo(PX(xv), 320); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('x = ' + (+xv.toFixed(2)), PX(xv), 18);
  // 根
  if(D >= 0){
    const rs = D > 0 ? [(-b - Math.sqrt(D)) / (2 * a), (-b + Math.sqrt(D)) / (2 * a)] : [-b / (2 * a)];
    rs.forEach(r => {
      ctx.fillStyle = col; ctx.beginPath(); ctx.arc(PX(r), PY(0), 6, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = col; ctx.font = "bold 11px 'Noto Sans SC',sans-serif";
      ctx.fillText('x = ' + (+r.toFixed(2)), PX(r), PY(0) + 18);
    });
  }
  // 顶点
  const yv = a * xv * xv + b * xv + c;
  ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(PX(xv), PY(yv), 4, 0, Math.PI * 2); ctx.fill();
  // 右侧步骤
  const rx = W * 0.74, rw = W - rx - 16;
  if(rw > 110){
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText(S.mode === 'plot' ? '图像与方程' : S.mode === 'formula' ? '求根公式' : '因式分解', rx, 44);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    let lines;
    if(S.mode === 'plot'){
      lines = ['抛物线 y = ' + fmtEq(a, b, c).replace(' = 0', ''), '与 x 轴交点的横坐标', '就是方程的根。', '', 'Δ = b² − 4ac = ' + D, D > 0 ? 'Δ > 0：两个交点' : D === 0 ? 'Δ = 0：一个交点' : 'Δ < 0：没有交点', '', '顶点 x = −b/2a = ' + (+xv.toFixed(2))];
    } else if(S.mode === 'formula'){
      lines = ['x = (−b ± √Δ) / 2a', 'Δ = b² − 4ac = ' + D, D >= 0 ? 'x = (' + (-b) + ' ± √' + D + ') / ' + (2 * a) : 'Δ < 0，在实数范围内', D < 0 ? '没有实数根。' : '', D >= 0 ? '→ ' + rootTxt : ''];
    } else {
      lines = D >= 0 ? ['若两根为 x₁、x₂，则', 'x² − (x₁+x₂)x + x₁x₂', '= a(x − x₁)(x − x₂)/a', '', '本题：' + fmtEq(a, b, c), '= ' + (a === 1 ? '' : a) + '(x − ' + (+((-b + Math.sqrt(D)) / (2 * a)).toFixed(2)) + ')(x − ' + (+((-b - Math.sqrt(D)) / (2 * a)).toFixed(2)) + ')'] : ['Δ < 0，在实数范围内', '不能分解为两个一次因式', '的乘积。', '', '判别式 Δ = ' + D];
    }
    lines.forEach((s, i) => ctx.fillText(s, rx, 76 + i * 22));
  }
  $('fb').textContent = fmtEq(a, b, c) + '：Δ = ' + D + '，' + rootTxt + '；抛物线 y = ' + fmtEq(a, b, c).replace(' = 0', '') + ' 与 x 轴' + rel + '。';
}
''',
    explain=dict(
        principle='一元二次方程 ax² + bx + c = 0（a ≠ 0）的判别式 Δ = b² − 4ac：Δ > 0 有两个不相等的实数根，Δ = 0 有两个相等的实数根，Δ < 0 没有实数根。求根公式 x = (−b ± √Δ)/(2a)；因式分解法：若 x₁、x₂ 是根，则 ax² + bx + c = a(x − x₁)(x − x₂)。从函数角度看，方程的根就是抛物线 y = ax² + bx + c 与 x 轴交点的横坐标，对称轴 x = −b/(2a)。',
        howto='拖动 a、b、c 滑杆，看判别式与根的变化；切换「图像与根 / 求根公式 / 因式分解」查看抛物线交点、公式代入和因式分解形式。',
        conclusion='Δ 的符号决定实数根的个数，也决定抛物线与 x 轴的交点个数；求根公式适用于一切一元二次方程；方程的根与抛物线交点横坐标一一对应。',
        pitfall='判别式是 b² − 4ac，注意符号；a < 0 时抛物线开口向下，但求根公式不变；Δ = 0 时两根相等，不是“没有根”；因式分解时不要漏掉二次项系数 a；用因式分解法前先确认方程右边为 0。',
    ),
))

# ───────────────────────── 10. 投影与视图实验室（九下 第二十九章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/初中/投影与视图实验室.html',
    title='投影与视图实验室', subject='数学', grade='初中', topic='投影与视图',
    difficulty='中', priority='B', cognitive='表征',
    desc='观察同一组小正方体的主视图、左视图、俯视图，并比较平行投影与中心投影的影长变化',
    sub='一个几何体的三视图为什么能确定它的形状？太阳下影子的长度和什么有关？',
    stats=[('a', '当前内容', '主视图'), ('b', '小正方形个数', '—'), ('c', '形状说明', '—'), ('d', '规律', '—')],
    controls=[('buttons', 'view', '内容', [('front', '主视图'), ('side', '左视图'), ('top', '俯视图'), ('proj', '投影')], 'front', 'grid-column:1/-1'),
              ('range', 'p', '组合体最高层数 p', 1, 4, 1, 2),
              ('range', 'ang', '太阳高度角（投影视图）', 20, 80, 5, 45, '°')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const p = S.p;
  const HGT = [[p, 1, 0], [1, 2, 0], [0, 0, 0]];
  ctx.textBaseline = 'middle';
  if(S.view === 'proj'){
    const ang = S.ang * Math.PI / 180, poleH = 110;
    setStat('a', '投影（平行投影）', C.blue);
    setStat('b', '太阳高度角 ' + S.ang + '°');
    const shadow = poleH / Math.tan(ang);
    setStat('c', '杆高 : 影长 = 1 : ' + (1 / Math.tan(ang)).toFixed(2), C.teal);
    setStat('d', '同一时刻，物高与影长成正比');
    // 地面
    const gy = 260;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(40, gy); ctx.lineTo(W - 40, gy); ctx.stroke();
    // 太阳与光线
    const sunX = 120, sunY = 60;
    ctx.fillStyle = '#e8a33d'; ctx.beginPath(); ctx.arc(sunX, sunY, 20, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('太阳（平行光）', sunX + 28, sunY);
    // 杆
    const px = 300;
    ctx.strokeStyle = C.blue; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(px, gy); ctx.lineTo(px, gy - poleH); ctx.stroke();
    ctx.fillStyle = C.blue; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('杆高 h', px + 8, gy - poleH / 2);
    // 光线
    ctx.strokeStyle = 'rgba(232,163,61,.8)'; ctx.lineWidth = 1.6; ctx.setLineDash([6, 4]);
    for(let k = 0; k < 3; k++){
      const y0 = gy - poleH - 20 + k * 22;
      ctx.beginPath(); ctx.moveTo(sunX + 30, y0); ctx.lineTo(sunX + 30 + (gy - y0) / Math.tan(ang), gy); ctx.stroke();
    }
    ctx.setLineDash([]);
    // 影子
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(px, gy); ctx.lineTo(px + Math.min(shadow, W - px - 50), gy); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('影长 = h / tan' + S.ang + '° ≈ ' + (1 / Math.tan(ang)).toFixed(2) + ' h', px + 10, gy + 24);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('平行投影：太阳光可看作平行光，同一时刻不同物体的影长与物高成正比。', 40, 40);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('中心投影：点光源发出的光线形成的投影，物体离光源越近影子越大（如路灯下的影子、皮影戏）。', 40, H - 18);
    $('fb').textContent = '太阳高度角 ' + S.ang + '° 时，影长与物高之比 = 1/tan' + S.ang + '° ≈ ' + (1 / Math.tan(ang)).toFixed(2) + '；高度角越大，影子越短。';
  } else {
    // 左侧：等轴测组合体
    const ox = Math.min(W * 0.24, 190), oy = 200, cs = 24;
    const iso = (i, j, k) => [ox + (i - j) * cs * 0.87, oy + (i + j) * cs * 0.5 - k * cs];
    for(let i = 0; i < 3; i++){
      for(let j = 0; j < 3; j++){
        for(let k = 0; k < HGT[i][j]; k++){
          const [x, y] = iso(i, j, k);
          const top = [iso(i, j, k + 1), iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i, j + 1, k + 1)];
          const left = [iso(i, j + 1, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i, j + 1, k)];
          const right = [iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i + 1, j, k)];
          const face = (pts, fill) => { ctx.fillStyle = fill; ctx.beginPath(); pts.forEach((pt, idx) => idx ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1])); ctx.closePath(); ctx.fill(); ctx.strokeStyle = C.ink2; ctx.lineWidth = 1; ctx.stroke(); };
          face(left, '#dbe7f3'); face(right, '#b9cfe4'); face(top, '#f4f8fc');
        }
      }
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('立体图（由小正方体搭成，最高 ' + p + ' 层）', 24, 32);
    // 右侧：选定视图
    let rows, cols, grid, cnt, desc, name;
    if(S.view === 'front'){
      name = '主视图（从正面看）'; cols = 3; rows = Math.max(...HGT.map(r => Math.max(...r)));
      grid = []; for(let i = 0; i < 3; i++){ const mx = Math.max(...HGT[i]); grid.push([mx > 0 ? 1 : 0]); }
      cnt = 0; for(let i = 0; i < 3; i++) cnt += Math.max(...HGT[i]) > 0 ? 1 : 0;
      // 用列高表示：每列高 = max over j
      const heights = [0, 1, 2].map(i => Math.max(...HGT[i]));
      desc = '三列高度分别为 ' + heights.join('、') + '，共 ' + heights.filter(v => v > 0).length + ' 列';
      drawView(W * 0.55, 100, heights, 'front');
      setStat('b', heights.reduce((s, v) => s + v, 0) + ' 个');
    } else if(S.view === 'side'){
      name = '左视图（从左面看）'; 
      const heights = [0, 1, 2].map(j => Math.max(...HGT.map(r => r[j])));
      desc = '三列高度分别为 ' + heights.join('、') + '，共 ' + heights.filter(v => v > 0).length + ' 列';
      drawView(W * 0.55, 100, heights, 'side');
      setStat('b', heights.reduce((s, v) => s + v, 0) + ' 个');
    } else {
      name = '俯视图（从上面看）';
      drawTop(W * 0.55, 100, HGT);
      cnt = 0; HGT.forEach(r => r.forEach(v => { if(v > 0) cnt++; }));
      desc = '共 ' + cnt + ' 个位置有小正方体，标数字表示该位置层数';
      setStat('b', cnt + ' 个');
    }
    setStat('a', name, C.blue); setStat('c', desc, C.teal);
    setStat('d', '主视图看列高、左视图看行高、俯视图看底面形状与层数');
  }
}
function drawView(x0, y0, heights, kind){
  const cs = 34, maxH = Math.max(...heights, 1);
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(kind === 'front' ? '主视图（从正面看）' : '左视图（从左面看）', x0, y0 - 26);
  for(let c = 0; c < 3; c++){
    for(let k = 0; k < heights[c]; k++){
      const px = x0 + c * cs, py = y0 + (maxH - 1 - k) * cs;
      ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 1.8; ctx.fillRect(px, py, cs, cs); ctx.strokeRect(px, py, cs, cs);
    }
  }
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('从正面/左面看到的平面图形，每个小正方形表示看到的一个面', x0, y0 + maxH * cs + 22);
}
function drawTop(x0, y0, HGT){
  const cs = 34;
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('俯视图（从上面看，数字 = 该位置层数）', x0, y0 - 26);
  for(let i = 0; i < 3; i++){
    for(let j = 0; j < 3; j++){
      const px = x0 + j * cs, py = y0 + i * cs;
      if(HGT[i][j] > 0){
        ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal; ctx.lineWidth = 1.8; ctx.fillRect(px, py, cs, cs); ctx.strokeRect(px, py, cs, cs);
        ctx.fillStyle = C.teal; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText(HGT[i][j] + '', px + cs / 2, py + cs / 2);
      } else {
        ctx.strokeStyle = '#e4e2da'; ctx.lineWidth = 1; ctx.strokeRect(px, py, cs, cs);
      }
    }
  }
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('俯视图反映底面的形状，并在每个位置标出该列小正方体的个数', x0, y0 + 3 * cs + 22);
}
''',
    explain=dict(
        principle='一般地，用光线照射物体，在某个平面（地面、墙壁等）上得到的影子叫做物体的投影。平行投影由平行光线形成（如太阳光），同一时刻物高与影长成正比；中心投影由同一点发出的光线形成（如路灯、手电筒）。三视图：主视图（从正面看）、左视图（从左面看）、俯视图（从上面看）。主视图与俯视图“长对正”，主视图与左视图“高平齐”，俯视图与左视图“宽相等”。',
        howto='切换「主视图 / 左视图 / 俯视图」，看左侧立体图与右侧对应视图；在「投影」视图拖动太阳高度角滑杆，看影长随角度变化。',
        conclusion='三视图是从三个方向正投影得到的平面图形；俯视图上标数字可表示每个位置小正方体的层数；太阳高度角越大，影子越短，物高与影长之比等于 tan(高度角)。',
        pitfall='主视图、左视图、俯视图都是正投影（平行投影）得到的平面图形，不是立体图；画三视图时看不见的轮廓线要画虚线；中心投影中物体离光源越近影子越大，平行投影中同一时刻物高与影长成正比，不要混淆两种投影；俯视图的数字表示层数而不是面积。',
    ),
))
