# -*- coding: utf-8 -*-
"""物理 · 高中 8 个工具。"""

TOOLS = []

# ───────────────────────── 1. 匀变速直线运动 v-t 图像 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/匀变速直线运动v-t图像.html',
    title='匀变速直线运动 v-t 图像',
    subject='物理', grade='高中', topic='匀变速直线运动', difficulty='中', priority='A', cognitive='累积',
    desc='拖动初速度、加速度与时间，观察 v-t 图线斜率与阴影面积，理解斜率=加速度、面积=位移',
    sub='改变初速度和加速度，看 v-t 图线的倾斜程度与图线下方的面积怎样变化',
    pedagogy='''V1 动态跃迁: 图线斜率与面积随参数连续变化，静态图只能给出单个时刻
// PEDAGOGY V2 表征桥接: 公式、v-t 图、阴影面积、数值同步更新
// PEDAGOGY V5 操作先于符号: 先拖动看面积变化，再由反馈归纳 v=v₀+at 与 x=v₀t+½at²
// PEDAGOGY V6 动作-数学一致: a>0 图线上倾，a<0 图线下倾
// PEDAGOGY V7 单一认知动作: 累积（图线下方面积累积成位移）
// PEDAGOGY V8 概念反馈: 揭示"斜率=加速度、面积=位移"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='v = v₀ + at 是一次函数，斜率就是加速度 a，截距是 v₀'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">初速度 v₀</div><div class="stat-val" id="v0Stat" style="color:var(--ink)">4.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">加速度 a</div><div class="stat-val" id="aStat" style="color:var(--blue)">2.0 m/s²</div></div>
    <div class="stat"><div class="stat-lbl">时间 t</div><div class="stat-val" id="tStat" style="color:var(--ink)">4.0 s</div></div>
    <div class="stat"><div class="stat-lbl">末速度 v</div><div class="stat-val" id="vStat" style="color:var(--teal)">12.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">位移 x（面积）</div><div class="stat-val" id="xStat" style="color:var(--amber)">32.0 m</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">初速度 v₀</span><span class="ctrl-val" id="v0Lbl">4.0 m/s</span></div>
      <input type="range" id="v0Sl" min="0" max="10" step="0.5" value="4">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">加速度 a</span><span class="ctrl-val" id="aLbl">2.0 m/s²</span></div>
      <input type="range" id="aSl" min="-3" max="3" step="0.5" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">时间 t</span><span class="ctrl-val" id="tLbl">4.0 s</span></div>
      <input type="range" id="tSl" min="0" max="8" step="0.1" value="4">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row">
        <button class="btn" id="playBtn">▶ 播放</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 440;
let ctx;
const v0Sl = document.getElementById('v0Sl'), aSl = document.getElementById('aSl'), tSl = document.getElementById('tSl');
const playBtn = document.getElementById('playBtn');
let playing = false, timer = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const v0 = +v0Sl.value, a = +aSl.value, t = +tSl.value;
  const v = v0 + a * t;
  const x = v0 * t + 0.5 * a * t * t;

  const mL = 58, mR = 26, mT = 46, mB = 46;
  const gx0 = mL, gx1 = W - mR, gy0 = mT, gy1 = H - mB;
  const tMax = 8, vMin = -25, vMax = 35;
  const xToP = tt => gx0 + tt / tMax * (gx1 - gx0);
  const yToP = vv => gy1 - (vv - vMin) / (vMax - vMin) * (gy1 - gy0);

  // 网格
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let tt = 0; tt <= tMax; tt++){ ctx.beginPath(); ctx.moveTo(xToP(tt), gy0); ctx.lineTo(xToP(tt), gy1); ctx.stroke(); }
  for(let vv = vMin; vv <= vMax; vv += 5){ ctx.beginPath(); ctx.moveTo(gx0, yToP(vv)); ctx.lineTo(gx1, yToP(vv)); ctx.stroke(); }
  // 坐标轴
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(gx0, yToP(0)); ctx.lineTo(gx1, yToP(0)); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let tt = 0; tt <= tMax; tt += 1) ctx.fillText(String(tt), xToP(tt), gy1 + 4);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let vv = vMin; vv <= vMax; vv += 10) if(vv !== 0) ctx.fillText(String(vv), gx0 - 5, yToP(vv));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('v / (m·s⁻¹)', gx0 - 4, gy0 - 22);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('t / s', gx1, gy1 + 24);

  // 面积（位移）
  ctx.save(); ctx.beginPath(); ctx.rect(gx0, gy0, gx1 - gx0, gy1 - gy0); ctx.clip();
  ctx.fillStyle = 'rgba(133,79,11,0.16)';
  ctx.beginPath();
  ctx.moveTo(xToP(0), yToP(0));
  for(let k = 0; k <= 40; k++){
    const tt = t * k / 40;
    ctx.lineTo(xToP(tt), yToP(v0 + a * tt));
  }
  ctx.lineTo(xToP(t), yToP(0));
  ctx.closePath(); ctx.fill();
  // 图线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 3.5;
  ctx.beginPath(); ctx.moveTo(xToP(0), yToP(v0)); ctx.lineTo(xToP(tMax), yToP(v0 + a * tMax)); ctx.stroke();
  ctx.restore();

  // 当前点
  ctx.fillStyle = C.teal;
  ctx.beginPath(); ctx.arc(xToP(t), yToP(v), 6, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.teal; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(xToP(t), gy1); ctx.lineTo(xToP(t), yToP(v)); ctx.lineTo(gx0, yToP(v)); ctx.stroke();
  ctx.setLineDash([]);
  // 斜率标注
  ctx.fillStyle = C.blue; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('v = v₀ + at（斜率 = a）', gx0 + 6, gy0 + 14);
  // 面积标注
  if(t > 0.8){
    const mx = xToP(t * 0.45), my = yToP(v0 + a * t * 0.45) + 16;
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('面积 = 位移 ' + fx(x, 1) + ' m', mx, Math.min(gy1 - 14, Math.max(gy0 + 30, my)));
  }

  // 面板
  document.getElementById('v0Stat').textContent = fx(v0, 1) + ' m/s';
  document.getElementById('aStat').textContent = fx(a, 1) + ' m/s²';
  document.getElementById('tStat').textContent = fx(t, 1) + ' s';
  document.getElementById('vStat').textContent = fx(v, 1) + ' m/s';
  document.getElementById('xStat').textContent = fx(x, 1) + ' m';
  document.getElementById('v0Lbl').textContent = fx(v0, 1) + ' m/s';
  document.getElementById('aLbl').textContent = fx(a, 1) + ' m/s²';
  document.getElementById('tLbl').textContent = fx(t, 1) + ' s';

  let desc;
  if(a > 0) desc = '图线上倾，速度均匀增大（匀加速）。';
  else if(a < 0) desc = '图线下倾，速度均匀减小（匀减速）。注意 t 轴下方的面积表示负位移。';
  else desc = '图线水平，加速度为 0，物体做匀速直线运动。';
  document.getElementById('fb').innerHTML =
    `v-t 图线的斜率 = 加速度 a = <b>${fx(a, 1)} m/s²</b>；0~${fx(t, 1)} s 内图线与 t 轴围成的面积 = 位移 x = v₀t + ½at² = <b>${fx(x, 1)} m</b>。` + desc;
}

function tick(){
  let t = +tSl.value + 0.1;
  if(t > 8) t = 0;
  tSl.value = t.toFixed(1);
  draw();
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ timer = setInterval(tick, 90); } else { clearInterval(timer); timer = null; }
});
document.getElementById('resetBtn').addEventListener('click', () => {
  playing = false; playBtn.textContent = '▶ 播放';
  if(timer){ clearInterval(timer); timer = null; }
  v0Sl.value = '4'; aSl.value = '2'; tSl.value = '4'; draw();
});
[v0Sl, aSl, tSl].forEach(s => s.addEventListener('input', draw));

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 2. 平抛运动分解实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/平抛运动分解实验室.html',
    title='平抛运动分解实验室',
    subject='物理', grade='高中', topic='抛体运动', difficulty='中', priority='A', cognitive='分解',
    desc='把平抛运动分解为水平匀速与竖直自由落体，观察两个分运动与合运动的关系，理解运动独立性',
    sub='把平抛运动拆成水平匀速和竖直自由落体两个分运动，看它们怎样合成抛物线',
    pedagogy='''V1 动态跃迁: 两个分运动同步进行，静态图无法展示"同时性"与"独立性"
// PEDAGOGY V2 表征桥接: 轨迹、两个分运动的投影点、速度分量、数值同步更新
// PEDAGOGY V5 操作先于符号: 先播放观察两个影子，再由反馈归纳 x=v₀t、y=½gt²
// PEDAGOGY V7 单一认知动作: 分解（把合运动分解为两个独立分运动）
// PEDAGOGY V8 概念反馈: 揭示"落地时间只由高度决定，与初速度无关"''',
    mathlink=dict(href='../../数学/初中/二次函数参数实验室.html', name='二次函数参数实验室',
                  note='轨迹方程 y = gx²/(2v₀²) 是一条抛物线（二次函数）'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">初速度 v₀</div><div class="stat-val" id="v0Stat" style="color:var(--blue)">8.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">高度 h</div><div class="stat-val" id="hStat" style="color:var(--ink)">20 m</div></div>
    <div class="stat"><div class="stat-lbl">飞行时间 T</div><div class="stat-val" id="TStat" style="color:var(--amber)">2.00 s</div></div>
    <div class="stat"><div class="stat-lbl">水平位移 x</div><div class="stat-val" id="xStat" style="color:var(--teal)">0.0 m</div></div>
    <div class="stat"><div class="stat-lbl">下落高度 y</div><div class="stat-val" id="yStat" style="color:var(--teal)">0.0 m</div></div>
    <div class="stat"><div class="stat-lbl">射程 X</div><div class="stat-val" id="XStat" style="color:var(--blue)">16.0 m</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">初速度 v₀</span><span class="ctrl-val" id="v0Lbl">8.0 m/s</span></div>
      <input type="range" id="v0Sl" min="2" max="15" step="0.5" value="8">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">抛出高度 h</span><span class="ctrl-val" id="hLbl">20 m</span></div>
      <input type="range" id="hSl" min="5" max="45" step="1" value="20">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">时间 t</span><span class="ctrl-val" id="tLbl">0.00 s</span></div>
      <input type="range" id="tSl" min="0" max="3" step="0.02" value="0">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row">
        <button class="btn" id="playBtn">▶ 播放</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 440;
let ctx;
const v0Sl = document.getElementById('v0Sl'), hSl = document.getElementById('hSl'), tSl = document.getElementById('tSl');
const playBtn = document.getElementById('playBtn');
const g = 10;
let playing = false, raf = null, lastTs = 0;

function T(){ return Math.sqrt(2 * (+hSl.value) / g); }

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const v0 = +v0Sl.value, h = +hSl.value, Tt = T();
  let t = Math.min(+tSl.value, Tt);
  if(+tSl.value > Tt + 1e-6) tSl.value = Tt.toFixed(2);
  const x = v0 * t, y = 0.5 * g * t * t;
  const X = v0 * Tt;

  // 坐标系
  const ox = 66, oy = H - 54, topY = 34;
  const worldW = Math.max(X, 1);
  const scale = Math.min((W - ox - 30) / worldW, (oy - topY - 10) / h);
  const px = xx => ox + xx * scale;
  const py = yy => oy - yy * scale;

  // 地面与高度标尺
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(ox - 20, oy); ctx.lineTo(W - 16, oy); ctx.stroke();
  ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ox, py(h)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  ctx.fillText('h=' + h + 'm', ox - 6, py(h));
  ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('抛出点', ox + 4, py(h) - 18);

  // 轨迹（虚线）与已走过部分
  ctx.strokeStyle = C.border; ctx.lineWidth = 1.5; ctx.setLineDash([4, 4]);
  ctx.beginPath();
  for(let k = 0; k <= 60; k++){
    const tt = Tt * k / 60;
    const xx = px(v0 * tt), yy = py(0.5 * g * tt * tt);
    k === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke(); ctx.setLineDash([]);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 3;
  ctx.beginPath();
  for(let k = 0; k <= 60; k++){
    const tt = t * k / 60;
    const xx = px(v0 * tt), yy = py(0.5 * g * tt * tt);
    k === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();

  // 两个分运动幽灵点
  const gx = px(x), gyGround = oy, gy = py(y), gyAxis = py(0);
  // 水平分运动：地面上的点
  ctx.fillStyle = C.teal;
  ctx.beginPath(); ctx.arc(gx, gyGround, 6, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('水平匀速', gx, gyGround + 8);
  // 竖直分运动：y 轴上的点
  const vxAxis = px(0);
  ctx.fillStyle = C.amber;
  ctx.beginPath(); ctx.arc(vxAxis, gy, 6, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('竖直自由落体', vxAxis + 10, Math.min(oy - 12, Math.max(topY + 10, gy)));
  // 虚线投影
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(gx, gyGround); ctx.lineTo(gx, gy); ctx.lineTo(vxAxis, gy); ctx.stroke();
  ctx.setLineDash([]);

  // 合运动小球与速度分解
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(gx, gy, 8, 0, Math.PI * 2); ctx.fill();
  const vx = v0, vy = g * t;
  const sc = 5;
  if(t > 0.01){
    arrow(ctx, gx, gy, gx + vx * sc, gy, C.teal, 2, 7);
    arrow(ctx, gx, gy, gx, gy + vy * sc, C.amber, 2, 7);
    arrow(ctx, gx, gy, gx + vx * sc, gy + vy * sc, C.blue, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.font = "bold 10px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
    ctx.fillText('vx=' + fx(vx, 1), gx + vx * sc + 4, gy - 2);
    ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('vy=' + fx(vy, 1), gx + 6, gy + vy * sc);
  }

  // 面板
  document.getElementById('v0Stat').textContent = fx(v0, 1) + ' m/s';
  document.getElementById('hStat').textContent = h + ' m';
  document.getElementById('TStat').textContent = fx(Tt, 2) + ' s';
  document.getElementById('xStat').textContent = fx(x, 1) + ' m';
  document.getElementById('yStat').textContent = fx(y, 1) + ' m';
  document.getElementById('XStat').textContent = fx(X, 1) + ' m';
  document.getElementById('v0Lbl').textContent = fx(v0, 1) + ' m/s';
  document.getElementById('hLbl').textContent = h + ' m';
  document.getElementById('tLbl').textContent = fx(t, 2) + ' s';

  document.getElementById('fb').innerHTML =
    `水平方向：不受力，做<b>匀速直线运动</b>，x = v₀t = ${fx(x, 1)} m；竖直方向：只受重力，做<b>自由落体运动</b>，y = ½gt² = ${fx(y, 1)} m。两者独立进行、互不影响——所以飞行时间 T = √(2h/g) = <b>${fx(Tt, 2)} s</b> 只由高度 h 决定，与初速度 v₀ 无关；v₀ 越大只是射程 X = v₀T = ${fx(X, 1)} m 越远。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  let t = +tSl.value + dt;
  const Tt = T();
  if(t >= Tt){ t = Tt; playing = false; playBtn.textContent = '▶ 播放'; }
  tSl.value = t.toFixed(2);
  draw();
  if(playing) raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){
    if(+tSl.value >= T() - 0.01) tSl.value = '0';
    lastTs = 0;
    raf = requestAnimationFrame(loop);
  } else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
document.getElementById('resetBtn').addEventListener('click', () => {
  playing = false; playBtn.textContent = '▶ 播放';
  if(raf){ cancelAnimationFrame(raf); raf = null; }
  tSl.value = '0'; draw();
});
v0Sl.addEventListener('input', () => { draw(); });
hSl.addEventListener('input', () => {
  const Tt = T();
  tSl.max = Tt.toFixed(2);
  if(+tSl.value > Tt) tSl.value = Tt.toFixed(2);
  draw();
});
tSl.addEventListener('input', draw);

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 3. 圆周运动向心力实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/圆周运动向心力实验室.html',
    title='圆周运动与向心力实验室',
    subject='物理', grade='高中', topic='圆周运动', difficulty='中', priority='A', cognitive='变换',
    desc='调节线速度、半径和质量，观察向心力与向心加速度，理解 F=mv²/r 及向心力方向',
    sub='让小球在圆周上运动，改变速度、半径和质量，看向心力怎样变化',
    pedagogy='''V1 动态跃迁: 小球持续运动，速度方向不断改变，静态图无法体现"方向时刻变化"
// PEDAGOGY V2 表征桥接: 小球运动、速度/加速度矢量、数值同步更新
// PEDAGOGY V5 操作先于符号: 先观察矢量方向，再由反馈归纳 a=v²/r、F=mv²/r
// PEDAGOGY V6 动作-数学一致: 速度越大球转得越快，向心力箭头越长
// PEDAGOGY V7 单一认知动作: 变换（v、r、m 如何控制向心力）
// PEDAGOGY V8 概念反馈: 揭示"向心力指向圆心、与速度垂直，只改变方向不改变速率"''',
    mathlink=dict(href='../../数学/高中/单位圆三角函数.html', name='单位圆三角函数',
                  note='圆周运动用角度 θ=ωt 描述，坐标 (r cosθ, r sinθ) 正是三角函数'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">线速度 v</div><div class="stat-val" id="vStat" style="color:var(--blue)">4.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">半径 r</div><div class="stat-val" id="rStat" style="color:var(--ink)">2.0 m</div></div>
    <div class="stat"><div class="stat-lbl">向心加速度 a=v²/r</div><div class="stat-val" id="aStat" style="color:var(--teal)">8.0 m/s²</div></div>
    <div class="stat"><div class="stat-lbl">向心力 F=mv²/r</div><div class="stat-val" id="fStat" style="color:var(--amber)">8.0 N</div></div>
    <div class="stat"><div class="stat-lbl">周期 T=2πr/v</div><div class="stat-val" id="TStat" style="color:var(--ink)">3.14 s</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">线速度 v</span><span class="ctrl-val" id="vLbl">4.0 m/s</span></div>
      <input type="range" id="vSl" min="1" max="10" step="0.5" value="4">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">半径 r</span><span class="ctrl-val" id="rLbl">2.0 m</span></div>
      <input type="range" id="rSl" min="1" max="5" step="0.1" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">质量 m</span><span class="ctrl-val" id="mLbl">1.0 kg</span></div>
      <input type="range" id="mSl" min="0.5" max="5" step="0.5" value="1">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row">
        <button class="btn" id="playBtn">⏸ 暂停</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 400;
let ctx;
const vSl = document.getElementById('vSl'), rSl = document.getElementById('rSl'), mSl = document.getElementById('mSl');
const playBtn = document.getElementById('playBtn');
let theta = 0, lastTs = 0, playing = true, raf = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const v = +vSl.value, r = +rSl.value, m = +mSl.value;
  const a = v * v / r, F = m * a, Tt = 2 * Math.PI * r / v;

  const cx = W / 2, cy = 206, R = Math.min(112, W * 0.27);

  // 圆轨道
  ctx.strokeStyle = C.border; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
  // 圆心
  ctx.fillStyle = C.ink2;
  ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('圆心 O', cx + 6, cy + 4);

  const px = cx + R * Math.cos(theta), py = cy - R * Math.sin(theta);
  // 半径线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke();
  ctx.setLineDash([]);

  // 速度（切向）
  const vlen = 26 + v * 5;
  const tx = -Math.sin(theta), ty = -Math.cos(theta);
  arrow(ctx, px, py, px + tx * vlen, py + ty * vlen, C.blue, 3, 9);
  ctx.fillStyle = C.blue; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('v', px + tx * vlen + 4, py + ty * vlen);

  // 向心加速度（指向圆心）
  const alen = 16 + Math.min(1, a / 100) * 56;
  const ux = (cx - px) / R, uy = (cy - py) / R;
  arrow(ctx, px, py, px + ux * alen, py + uy * alen, C.teal, 2.5, 8);
  // 向心力（更长）
  const flen = Math.min(88, alen * 1.25);
  arrow(ctx, px, py, px + ux * flen, py + uy * flen, C.amber, 3.5, 10);

  // 小球
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(px, py, 9, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('m=' + fx(m, 1) + 'kg', px, py - 12);

  // 图例
  ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blue; ctx.fillRect(18, 16, 14, 4); ctx.fillStyle = C.ink2; ctx.fillText('速度 v（沿切线）', 38, 18);
  ctx.fillStyle = C.teal; ctx.fillRect(18, 36, 14, 4); ctx.fillStyle = C.ink2; ctx.fillText('向心加速度 a（指向圆心）', 38, 38);
  ctx.fillStyle = C.amber; ctx.fillRect(18, 56, 14, 4); ctx.fillStyle = C.ink2; ctx.fillText('向心力 F（指向圆心）', 38, 58);

  // 面板
  document.getElementById('vStat').textContent = fx(v, 1) + ' m/s';
  document.getElementById('rStat').textContent = fx(r, 1) + ' m';
  document.getElementById('aStat').textContent = fx(a, 1) + ' m/s²';
  document.getElementById('fStat').textContent = fx(F, 1) + ' N';
  document.getElementById('TStat').textContent = fx(Tt, 2) + ' s';
  document.getElementById('vLbl').textContent = fx(v, 1) + ' m/s';
  document.getElementById('rLbl').textContent = fx(r, 1) + ' m';
  document.getElementById('mLbl').textContent = fx(m, 1) + ' kg';

  document.getElementById('fb').innerHTML =
    `v = ${fx(v, 1)} m/s，r = ${fx(r, 1)} m → a = v²/r = <b>${fx(a, 1)} m/s²</b>，F = mv²/r = <b>${fx(F, 1)} N</b>。向心力方向始终指向圆心、与速度垂直，只改变速度方向、不改变速度大小。半径不变时，速度变为 2 倍，所需向心力变为 4 倍（与 v² 成正比）。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  const v = +vSl.value, r = +rSl.value;
  theta += (v / r) * dt;
  draw();
  raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ lastTs = 0; raf = requestAnimationFrame(loop); }
  else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
document.getElementById('resetBtn').addEventListener('click', () => {
  vSl.value = '4'; rSl.value = '2'; mSl.value = '1'; theta = 0; draw();
});
[vSl, rSl, mSl].forEach(s => s.addEventListener('input', draw));

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 4. 牛顿第二定律实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/牛顿第二定律实验室.html',
    title='牛顿第二定律实验室',
    subject='物理', grade='高中', topic='牛顿运动定律', difficulty='中', priority='A', cognitive='变换',
    desc='调节合力和质量，观察物块加速度、速度与 a-F 图像，理解 a=F/m 及加速度与合力的方向关系',
    sub='改变拉力和质量，看物块加速得快不快，以及 a-F 图像怎样变化',
    pedagogy='''V1 动态跃迁: 力与质量变化→加速度、运动状态实时变化
// PEDAGOGY V2 表征桥接: 物块运动、a-F 图像、数值同步更新
// PEDAGOGY V5 操作先于符号: 先观察运动快慢，再由反馈归纳 a=F/m
// PEDAGOGY V6 动作-数学一致: 拉力向右增大→加速度向右增大→物块向右加速更明显
// PEDAGOGY V7 单一认知动作: 变换（F、m 如何控制加速度）
// PEDAGOGY V8 概念反馈: 揭示"a 与 F 成正比、与 m 成反比"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='质量一定时 a = (1/m)·F，a-F 图是一条过原点的直线'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">合力 F</div><div class="stat-val" id="fStat" style="color:var(--blue)">8.0 N</div></div>
    <div class="stat"><div class="stat-lbl">质量 m</div><div class="stat-val" id="mStat" style="color:var(--ink)">2.0 kg</div></div>
    <div class="stat"><div class="stat-lbl">加速度 a=F/m</div><div class="stat-val" id="aStat" style="color:var(--teal)">4.00 m/s²</div></div>
    <div class="stat"><div class="stat-lbl">当前速度 v</div><div class="stat-val" id="vStat" style="color:var(--amber)">0.0 m/s</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">合力 F</span><span class="ctrl-val" id="fLbl">8.0 N</span></div>
      <input type="range" id="fSl" min="0" max="20" step="0.5" value="8">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">质量 m</span><span class="ctrl-val" id="mLbl">2.0 kg</span></div>
      <input type="range" id="mSl" min="0.5" max="10" step="0.5" value="2">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="playBtn">▶ 开始运动</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">光滑水平面，忽略摩擦；改变 F 或 m 会重新从静止开始</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const fSl = document.getElementById('fSl'), mSl = document.getElementById('mSl');
const playBtn = document.getElementById('playBtn');
let pos = 0, vel = 0, playing = false, lastTs = 0, raf = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const F = +fSl.value, m = +mSl.value, a = F / m;

  // 轨道
  const trackY = 152, tx0 = 34, tx1 = W - 34;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(tx0, trackY); ctx.lineTo(tx1, trackY); ctx.stroke();
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let i = 0; i <= 20; i++){
    const xx = tx0 + (tx1 - tx0) * i / 20;
    ctx.beginPath(); ctx.moveTo(xx, trackY); ctx.lineTo(xx, trackY + 8); ctx.stroke();
  }
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let i = 0; i <= 20; i += 5) ctx.fillText(i + 'm', tx0 + (tx1 - tx0) * i / 20, trackY + 12);

  // 物块
  const px = tx0 + (tx1 - tx0) * Math.min(1, pos / 20);
  const bw = 54, bh = 44;
  const bx = Math.min(tx1 - bw - 4, px);
  ctx.fillStyle = C.blue;
  rr(ctx, bx, trackY - bh, bw, bh, 7); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(m + 'kg', bx + bw / 2, trackY - bh / 2);

  // 力箭头
  const flen = 14 + F * 4.2;
  if(F > 0){
    arrow(ctx, bx + bw, trackY - bh / 2, bx + bw + flen, trackY - bh / 2, C.amber, 3.5, 10);
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('F=' + fx(F, 1) + 'N', bx + bw + flen + 4, trackY - bh / 2);
  }
  // 速度箭头
  if(vel > 0.05){
    const vlen = Math.min(80, 14 + vel * 3);
    arrow(ctx, bx + bw / 2, trackY - bh - 16, bx + bw / 2 + vlen, trackY - bh - 16, C.teal, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
    ctx.fillText('v=' + fx(vel, 1) + 'm/s', bx + bw / 2 + vlen + 4, trackY - bh - 14);
  }
  // 轨迹虚线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([3, 4]);
  ctx.beginPath(); ctx.moveTo(bx + bw / 2, trackY - 2); ctx.lineTo(bx + bw / 2, trackY - bh - 34); ctx.stroke();
  ctx.setLineDash([]);

  // a-F 图像
  const gx0 = W * 0.60, gx1 = W - 22, gy0 = 214, gy1 = H - 42;
  const fMax = 20, aMax = 40;
  const xToP = ff => gx0 + ff / fMax * (gx1 - gx0);
  const yToP = aa => gy1 - Math.min(aa, aMax) / aMax * (gy1 - gy0);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let ff = 0; ff <= fMax; ff += 5){ ctx.beginPath(); ctx.moveTo(xToP(ff), gy0); ctx.lineTo(xToP(ff), gy1); ctx.stroke(); }
  for(let aa = 0; aa <= aMax; aa += 10){ ctx.beginPath(); ctx.moveTo(gx0, yToP(aa)); ctx.lineTo(gx1, yToP(aa)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let ff = 0; ff <= fMax; ff += 5) ctx.fillText(String(ff), xToP(ff), gy1 + 4);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let aa = 0; aa <= aMax; aa += 10) ctx.fillText(String(aa), gx0 - 5, yToP(aa));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('a/(m·s⁻²)', gx0 - 4, gy0 - 18);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('F/N', gx1, gy1 + 22);
  ctx.save(); ctx.beginPath(); ctx.rect(gx0, gy0, gx1 - gx0, gy1 - gy0); ctx.clip();
  ctx.strokeStyle = C.teal; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(xToP(0), yToP(0)); ctx.lineTo(xToP(fMax), yToP(fMax / m)); ctx.stroke();
  ctx.restore();
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(xToP(F), yToP(Math.min(a, aMax)), 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('a-F 图像（斜率 = 1/m）', gx0, gy0 - 20);

  // 面板
  document.getElementById('fStat').textContent = fx(F, 1) + ' N';
  document.getElementById('mStat').textContent = fx(m, 1) + ' kg';
  document.getElementById('aStat').textContent = fx(a, 2) + ' m/s²';
  document.getElementById('vStat').textContent = fx(vel, 1) + ' m/s';
  document.getElementById('fLbl').textContent = fx(F, 1) + ' N';
  document.getElementById('mLbl').textContent = fx(m, 1) + ' kg';

  document.getElementById('fb').innerHTML =
    `F = ${fx(F, 1)} N，m = ${fx(m, 1)} kg → a = F/m = <b>${fx(a, 2)} m/s²</b>。质量一定时，a 与 F 成<b>正比</b>（a-F 图是过原点的直线，斜率 = 1/m = ${fx(1 / m, 2)}）；F 一定时，m 越大，a 越小（成反比）。加速度方向与合力方向相同。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  const a = (+fSl.value) / (+mSl.value);
  vel += a * dt;
  pos += vel * dt;
  if(pos >= 20){ pos = 20; vel = 0; playing = false; playBtn.textContent = '▶ 开始运动'; }
  draw();
  if(playing) raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 开始运动';
  if(playing){
    if(pos >= 20){ pos = 0; vel = 0; }
    lastTs = 0; raf = requestAnimationFrame(loop);
  } else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
function resetMotion(){
  playing = false; playBtn.textContent = '▶ 开始运动';
  if(raf){ cancelAnimationFrame(raf); raf = null; }
  pos = 0; vel = 0; draw();
}
[fSl, mSl].forEach(s => s.addEventListener('input', resetMotion));
document.getElementById('resetBtn').addEventListener('click', () => {
  fSl.value = '8'; mSl.value = '2'; resetMotion();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 5. 机械能守恒实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/机械能守恒实验室.html',
    title='机械能守恒实验室',
    subject='物理', grade='高中', topic='机械能守恒定律', difficulty='中', priority='A', cognitive='变换',
    desc='让小球在光滑 U 形轨道上往复运动，观察动能与势能相互转化、总机械能保持不变',
    sub='小球在光滑轨道上滑下又滑上，看动能和势能怎样此消彼长、总量不变',
    pedagogy='''V1 动态跃迁: 动能势能的连续转化只有动画能完整呈现
// PEDAGOGY V2 表征桥接: 小球位置、速度、能量柱状图、数值同步更新
// PEDAGOGY V5 操作先于符号: 先看能量柱变化，再由反馈归纳 Ek+Ep=常量
// PEDAGOGY V7 单一认知动作: 变换（动能与势能的相互转化）
// PEDAGOGY V8 概念反馈: 揭示"只有重力做功时机械能守恒"''',
    mathlink=dict(href='../../数学/初中/二次函数参数实验室.html', name='二次函数参数实验室',
                  note='U 形轨道是抛物线 y=0.25x²，高度随水平位置按二次函数变化'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">高度 h</div><div class="stat-val" id="hStat" style="color:var(--blue)">3.00 m</div></div>
    <div class="stat"><div class="stat-lbl">速度 v</div><div class="stat-val" id="vStat" style="color:var(--ink)">0.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">动能 Ek</div><div class="stat-val" id="ekStat" style="color:var(--teal)">0.0 J</div></div>
    <div class="stat"><div class="stat-lbl">势能 Ep</div><div class="stat-val" id="epStat" style="color:var(--amber)">60.0 J</div></div>
    <div class="stat"><div class="stat-lbl">机械能 E</div><div class="stat-val" id="eStat" style="color:var(--blue)">60.0 J</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">初始高度 h₀</span><span class="ctrl-val" id="h0Lbl">3.0 m</span></div>
      <input type="range" id="h0Sl" min="0.5" max="4" step="0.1" value="3">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">小球质量 m</span><span class="ctrl-val" id="mLbl">2.0 kg</span></div>
      <input type="range" id="mSl" min="0.5" max="5" step="0.5" value="2">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="playBtn">⏸ 暂停</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">轨道光滑、忽略空气阻力，只有重力做功；g 取 10 m/s²</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const h0Sl = document.getElementById('h0Sl'), mSl = document.getElementById('mSl');
const playBtn = document.getElementById('playBtn');
const g = 10;
let x = 0, dir = 1, playing = true, lastTs = 0, raf = null;
let x0 = 0, h0 = 0;

function resetState(){
  h0 = +h0Sl.value;
  x0 = 2 * Math.sqrt(h0);
  x = -x0; dir = 1;
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const m = +mSl.value;
  h0 = +h0Sl.value;
  const E = m * g * h0;
  const h = 0.25 * x * x;
  const v = Math.sqrt(Math.max(0, 2 * g * (h0 - h)));
  const Ek = 0.5 * m * v * v, Ep = m * g * h;

  // 世界坐标
  const groundY = 280, scale = Math.min((W - 80) / 8, 190 / 4);
  const cx = W / 2;
  const px = xx => cx + xx * scale;
  const py = hh => groundY - hh * scale;

  // 轨道
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 4; ctx.lineCap = 'round';
  ctx.beginPath();
  for(let i = 0; i <= 120; i++){
    const xx = -4 + 8 * i / 120;
    const yy = 0.25 * xx * xx;
    i === 0 ? ctx.moveTo(px(xx), py(yy)) : ctx.lineTo(px(xx), py(yy));
  }
  ctx.stroke(); ctx.lineCap = 'butt';
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(px(-4), groundY); ctx.lineTo(px(4), groundY); ctx.stroke();

  // 初始高度虚线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([5, 4]);
  ctx.beginPath(); ctx.moveTo(px(-x0), py(h0)); ctx.lineTo(px(x0), py(h0)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink3; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('h₀=' + fx(h0, 1) + 'm', px(-x0) + 4, py(h0) - 4);

  // 小球
  const bx = px(x), by = py(h);
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(bx, by - 9, 9, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 9px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('m', bx, by - 9);
  // 高度标注
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(bx + 16, by); ctx.lineTo(bx + 16, groundY); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText(fx(h, 2) + 'm', bx + 20, (by + groundY) / 2);
  // 速度箭头
  if(v > 0.05){
    const slope = 0.5 * x;
    const tx = dir / Math.sqrt(1 + slope * slope), ty = -slope * dir / Math.sqrt(1 + slope * slope);
    const vl = 10 + Math.min(60, v * 5);
    arrow(ctx, bx, by - 9, bx + tx * vl, by - 9 + ty * vl, C.teal, 2.5, 8);
  }

  // 能量柱状图
  const baseY = H - 28, maxH = 62;
  const bars = [
    {label: '动能 Ek', val: Ek, color: C.teal, x: W * 0.30},
    {label: '势能 Ep', val: Ep, color: C.amber, x: W * 0.50},
    {label: '总机械能 E', val: Ek + Ep, color: C.blue, x: W * 0.70}
  ];
  const maxE = m * g * 4;
  bars.forEach(b => {
    const bh = 6 + (b.val / maxE) * maxH;
    ctx.fillStyle = b.color;
    rr(ctx, b.x - 26, baseY - bh, 52, bh, 4); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(b.label, b.x, baseY + 4);
    ctx.fillStyle = b.color; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textBaseline = 'bottom';
    ctx.fillText(fx(b.val, 1) + 'J', b.x, baseY - bh - 3);
  });

  // 面板
  document.getElementById('hStat').textContent = fx(h, 2) + ' m';
  document.getElementById('vStat').textContent = fx(v, 1) + ' m/s';
  document.getElementById('ekStat').textContent = fx(Ek, 1) + ' J';
  document.getElementById('epStat').textContent = fx(Ep, 1) + ' J';
  document.getElementById('eStat').textContent = fx(Ek + Ep, 1) + ' J';
  document.getElementById('h0Lbl').textContent = fx(h0, 1) + ' m';
  document.getElementById('mLbl').textContent = fx(m, 1) + ' kg';

  document.getElementById('fb').innerHTML =
    `初始高度 h₀ = ${fx(h0, 1)} m → 总机械能 E = mgh₀ = <b>${fx(E, 1)} J</b>。当前高度 h = ${fx(h, 2)} m：势能 Ep = ${fx(Ep, 1)} J，动能 Ek = ${fx(Ek, 1)} J，两者之和始终为 ${fx(Ek + Ep, 1)} J。只有重力做功时，动能和势能相互转化，<b>机械能守恒</b>；到达另一侧同一高度时速度减为 0，然后返回。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.03, (ts - lastTs) / 1000);
  lastTs = ts;
  const h = 0.25 * x * x;
  const v = Math.sqrt(Math.max(0, 2 * g * (h0 - h)));
  const slope = 0.5 * x;
  const dx = dir * v * dt / Math.sqrt(1 + slope * slope);
  x += dx;
  if(Math.abs(x) >= x0){ x = Math.sign(x) * x0; dir = -dir; }
  draw();
  raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ lastTs = 0; raf = requestAnimationFrame(loop); }
  else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
h0Sl.addEventListener('input', () => { resetState(); draw(); });
mSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => {
  h0Sl.value = '3'; mSl.value = '2'; resetState(); draw();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
resetState();
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 6. 动量与碰撞实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/动量与碰撞实验室.html',
    title='动量与碰撞实验室',
    subject='物理', grade='高中', topic='动量守恒定律', difficulty='高', priority='A', cognitive='模拟',
    desc='比较弹性碰撞与完全非弹性碰撞，观察碰撞前后总动量与动能的变化，理解动量守恒',
    sub='让两辆小车相撞，切换碰撞类型，看总动量和总动能分别怎样变化',
    pedagogy='''V1 动态跃迁: 碰撞瞬间速度突变，静态图无法展示过程与守恒量
// PEDAGOGY V2 表征桥接: 小车运动、速度数值、动量与动能数值同步更新
// PEDAGOGY V5 操作先于符号: 先播放碰撞，再由反馈归纳动量守恒与动能变化
// PEDAGOGY V7 单一认知动作: 模拟（碰撞过程的动态模拟）
// PEDAGOGY V8 概念反馈: 揭示"碰撞前后总动量守恒，弹性碰撞动能守恒"''',
    mathlink=dict(href='../../数学/初中/二元方程组交点.html', name='二元方程组交点',
                  note='联立动量守恒与动能守恒两个方程，解出碰撞后的两个速度'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">总动量 p</div><div class="stat-val" id="pStat" style="color:var(--blue)">8.0 kg·m/s</div></div>
    <div class="stat"><div class="stat-lbl">碰前动能</div><div class="stat-val" id="ek0Stat" style="color:var(--ink)">16.0 J</div></div>
    <div class="stat"><div class="stat-lbl">碰后动能</div><div class="stat-val" id="ek1Stat" style="color:var(--teal)">16.0 J</div></div>
    <div class="stat"><div class="stat-lbl">碰后速度 v₁′ / v₂′</div><div class="stat-val" id="vAfterStat" style="font-size:13px">1.6 / 5.6 m/s</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">小车 1 质量 m₁</span><span class="ctrl-val" id="m1Lbl">2.0 kg</span></div>
      <input type="range" id="m1Sl" min="1" max="5" step="0.5" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">小车 1 初速度 v₁</span><span class="ctrl-val" id="v1Lbl">4.0 m/s</span></div>
      <input type="range" id="v1Sl" min="1" max="8" step="0.5" value="4">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">小车 2 质量 m₂</span><span class="ctrl-val" id="m2Lbl">3.0 kg</span></div>
      <input type="range" id="m2Sl" min="1" max="5" step="0.5" value="3">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">小车 2 初速度 v₂</span><span class="ctrl-val" id="v2Lbl">0.0 m/s</span></div>
      <input type="range" id="v2Sl" min="-4" max="4" step="0.5" value="0">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" data-type="elastic">弹性碰撞</button>
        <button class="btn" data-type="inelastic">完全非弹性碰撞</button>
        <button class="btn" id="playBtn">▶ 播放碰撞</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const m1Sl = document.getElementById('m1Sl'), v1Sl = document.getElementById('v1Sl');
const m2Sl = document.getElementById('m2Sl'), v2Sl = document.getElementById('v2Sl');
const playBtn = document.getElementById('playBtn');
let type = 'elastic';
let x1 = 1.6, x2 = 7.4, cv1 = 0, cv2 = 0, collided = false;
let playing = false, lastTs = 0, raf = null;

function calc(){
  const m1 = +m1Sl.value, m2 = +m2Sl.value, v1 = +v1Sl.value, v2 = +v2Sl.value;
  let u1, u2;
  if(type === 'elastic'){
    u1 = ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2);
    u2 = ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2);
  } else {
    const u = (m1 * v1 + m2 * v2) / (m1 + m2);
    u1 = u; u2 = u;
  }
  const p = m1 * v1 + m2 * v2;
  const ek0 = 0.5 * m1 * v1 * v1 + 0.5 * m2 * v2 * v2;
  const ek1 = 0.5 * m1 * u1 * u1 + 0.5 * m2 * u2 * u2;
  return {m1, m2, v1, v2, u1, u2, p, ek0, ek1};
}

function resetSim(){
  playing = false; playBtn.textContent = '▶ 播放碰撞';
  if(raf){ cancelAnimationFrame(raf); raf = null; }
  collided = false;
  const r = calc();
  x1 = 1.6; x2 = 7.4; cv1 = r.v1; cv2 = r.v2;
  draw();
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const r = calc();
  const trackX0 = 34, trackX1 = W - 34, trackY = 190;
  const xToP = xx => trackX0 + xx / 10 * (trackX1 - trackX0);

  // 轨道
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(trackX0, trackY); ctx.lineTo(trackX1, trackY); ctx.stroke();
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let i = 0; i <= 10; i++){
    const xx = xToP(i);
    ctx.beginPath(); ctx.moveTo(xx, trackY); ctx.lineTo(xx, trackY + 8); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(i + 'm', xx, trackY + 12);
  }

  function cart(xm, mass, vel, color, label){
    const cx = xToP(xm), w = 58, h = 40;
    ctx.fillStyle = color;
    rr(ctx, cx - w / 2, trackY - h, w, h, 7); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(label, cx, trackY - h / 2 - 5);
    ctx.font = "10px 'JetBrains Mono',monospace";
    ctx.fillText(mass + 'kg', cx, trackY - h / 2 + 10);
    // 速度箭头
    if(Math.abs(vel) > 0.05){
      const len = Math.min(70, 14 + Math.abs(vel) * 9);
      const dir = Math.sign(vel);
      arrow(ctx, cx, trackY - h - 18, cx + dir * len, trackY - h - 18, color, 2.5, 8);
      ctx.fillStyle = color; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = dir > 0 ? 'left' : 'right'; ctx.textBaseline = 'bottom';
      ctx.fillText(fx(vel, 1) + 'm/s', cx + dir * (len + 4), trackY - h - 14);
    }
  }
  cart(x1, r.m1, cv1, C.blue, '1');
  cart(x2, r.m2, cv2, C.amber, '2');

  // 动量条形图
  const barY = 296, barMaxW = Math.min(220, W * 0.28);
  const pmax = 5 * 8 + 5 * 4;
  const p1 = r.m1 * cv1, p2 = r.m2 * cv2;
  function bar(y, label, val, color, scaleVal){
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(label, 34, y);
    const w = Math.max(2, Math.abs(val) / scaleVal * barMaxW);
    ctx.fillStyle = color;
    if(val >= 0) ctx.fillRect(150, y - 8, w, 16);
    else ctx.fillRect(150 - w, y - 8, w, 16);
    ctx.fillStyle = C.ink; ctx.font = "bold 11px 'JetBrains Mono',monospace";
    ctx.fillText(fx(val, 1), val >= 0 ? 154 + w : 146 - w, y);
  }
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('动量条形图（kg·m/s）', 34, 258);
  bar(barY, '小车1', p1, C.blue, pmax);
  bar(barY + 26, '小车2', p2, C.amber, pmax);
  bar(barY + 52, '总动量', p1 + p2, C.teal, pmax);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  ctx.fillText('碰撞' + (collided ? '后' : '前'), W - 30, 270);

  // 面板
  document.getElementById('pStat').textContent = fx(r.p, 1) + ' kg·m/s';
  document.getElementById('ek0Stat').textContent = fx(r.ek0, 1) + ' J';
  document.getElementById('ek1Stat').textContent = fx(r.ek1, 1) + ' J';
  document.getElementById('vAfterStat').textContent = fx(r.u1, 2) + ' / ' + fx(r.u2, 2) + ' m/s';
  document.getElementById('m1Lbl').textContent = fx(r.m1, 1) + ' kg';
  document.getElementById('v1Lbl').textContent = fx(r.v1, 1) + ' m/s';
  document.getElementById('m2Lbl').textContent = fx(r.m2, 1) + ' kg';
  document.getElementById('v2Lbl').textContent = fx(r.v2, 1) + ' m/s';

  const loss = r.ek0 - r.ek1;
  const fb = document.getElementById('fb');
  if(type === 'elastic'){
    fb.innerHTML = `碰撞前总动量 p = m₁v₁ + m₂v₂ = <b>${fx(r.p, 1)} kg·m/s</b>，碰撞后仍为 ${fx(r.p, 1)} kg·m/s——<b>动量守恒</b>。弹性碰撞动能也守恒：${fx(r.ek0, 1)} J → ${fx(r.ek1, 1)} J（损失 ${fx(Math.max(0, loss), 2)} J）。碰撞后 v₁′ = ${fx(r.u1, 2)} m/s，v₂′ = ${fx(r.u2, 2)} m/s。`;
  } else {
    fb.innerHTML = `碰撞前总动量 p = <b>${fx(r.p, 1)} kg·m/s</b>，碰撞后两车共速 v = p/(m₁+m₂) = ${fx(r.u1, 2)} m/s，总动量仍为 ${fx(r.p, 1)} kg·m/s——<b>动量守恒</b>。但动能由 ${fx(r.ek0, 1)} J 减少到 ${fx(r.ek1, 1)} J，损失 <b>${fx(Math.max(0, loss), 2)} J</b>（转化为内能），完全非弹性碰撞动能损失最大。`;
  }
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.04, (ts - lastTs) / 1000) * 1.2;
  lastTs = ts;
  x1 += cv1 * dt; x2 += cv2 * dt;
  if(!collided && x2 - x1 <= 1.0 && cv1 - cv2 > 0){
    const r = calc();
    cv1 = r.u1; cv2 = r.u2; collided = true;
    const mid = (x1 + x2) / 2;
    x1 = mid - 0.5; x2 = mid + 0.5;
  }
  if(x1 < 0.4 || x1 > 9.6 || x2 < 0.4 || x2 > 9.6 || (collided && Math.abs(cv1 - cv2) < 0.01)){
    playing = false; playBtn.textContent = '▶ 播放碰撞';
  }
  draw();
  if(playing) raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  if(playing){ playing = false; playBtn.textContent = '▶ 播放碰撞'; if(raf) cancelAnimationFrame(raf); return; }
  if(collided || x1 > 9.5 || x2 < 0.5) resetSim();
  playing = true; playBtn.textContent = '⏸ 暂停';
  lastTs = 0; raf = requestAnimationFrame(loop);
});
document.querySelectorAll('.btn[data-type]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-type]').forEach(x => x.classList.remove('active'));
  b.classList.add('active');
  type = b.dataset.type;
  resetSim();
}));
[m1Sl, v1Sl, m2Sl, v2Sl].forEach(s => s.addEventListener('input', resetSim));
document.getElementById('resetBtn').addEventListener('click', resetSim);

function setup(){ ctx = fitCanvas(cvs, H); resetSim(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 7. 简谐运动实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/简谐运动实验室.html',
    title='简谐运动实验室',
    subject='物理', grade='高中', topic='机械振动', difficulty='中', priority='A', cognitive='变换',
    desc='观察弹簧振子的位移、速度与回复力，调节振幅、劲度系数和质量，理解周期只由 m 和 k 决定',
    sub='让弹簧振子来回振动，改变振幅、劲度系数和质量，看周期与位移图像怎样变化',
    pedagogy='''V1 动态跃迁: 振动过程与 x-t 图像同步呈现，静态图无法展示相位关系
// PEDAGOGY V2 表征桥接: 振子位置、x-t 图像、矢量、数值同步更新
// PEDAGOGY V5 操作先于符号: 先改变参数观察周期，再由反馈归纳 T=2π√(m/k)
// PEDAGOGY V7 单一认知动作: 变换（参数如何控制振动）
// PEDAGOGY V8 概念反馈: 揭示"周期与振幅无关，由 m、k 决定"''',
    mathlink=dict(href='../../数学/高中/三角函数参数变化实验室.html', name='三角函数参数变化实验室',
                  note='x = A cos(ωt) 就是余弦型函数，A 是振幅、ω 是圆频率、T=2π/ω'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">振幅 A</div><div class="stat-val" id="aStat" style="color:var(--blue)">2.0 m</div></div>
    <div class="stat"><div class="stat-lbl">周期 T=2π√(m/k)</div><div class="stat-val" id="TStat" style="color:var(--ink)">3.14 s</div></div>
    <div class="stat"><div class="stat-lbl">频率 f=1/T</div><div class="stat-val" id="fStat" style="color:var(--ink)">0.32 Hz</div></div>
    <div class="stat"><div class="stat-lbl">当前位移 x</div><div class="stat-val" id="xStat" style="color:var(--teal)">2.00 m</div></div>
    <div class="stat"><div class="stat-lbl">回复力 F=−kx</div><div class="stat-val" id="FStat" style="color:var(--amber)">−16.0 N</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">振幅 A</span><span class="ctrl-val" id="aLbl">2.0 m</span></div>
      <input type="range" id="aSl" min="0.5" max="3" step="0.1" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">劲度系数 k</span><span class="ctrl-val" id="kLbl">8 N/m</span></div>
      <input type="range" id="kSl" min="1" max="20" step="1" value="8">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">质量 m</span><span class="ctrl-val" id="mLbl">2.0 kg</span></div>
      <input type="range" id="mSl" min="0.5" max="5" step="0.5" value="2">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row">
        <button class="btn" id="playBtn">⏸ 暂停</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const aSl = document.getElementById('aSl'), kSl = document.getElementById('kSl'), mSl = document.getElementById('mSl');
const playBtn = document.getElementById('playBtn');
let t = 0, playing = true, lastTs = 0, raf = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const A = +aSl.value, k = +kSl.value, m = +mSl.value;
  const w = Math.sqrt(k / m), T = 2 * Math.PI / w, f = 1 / T;
  const x = A * Math.cos(w * t), v = -A * w * Math.sin(w * t), F = -k * x;

  // 弹簧振子
  const wallX = 34, y0 = 96, eqX = W * 0.56, sc = 26;
  const px = eqX + x * sc;
  // 墙
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(wallX, y0 - 42); ctx.lineTo(wallX, y0 + 42); ctx.stroke();
  ctx.lineWidth = 1;
  for(let i = -40; i <= 40; i += 10){ ctx.beginPath(); ctx.moveTo(wallX, y0 + i); ctx.lineTo(wallX - 8, y0 + i - 6); ctx.stroke(); }
  // 弹簧
  const mw = 52, mh = 46;
  const sx0 = wallX, sx1 = px - mw / 2;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath();
  const coils = 12, seg = (sx1 - sx0) / coils;
  for(let i = 0; i <= coils; i++){
    const xx = sx0 + seg * i;
    const yy = y0 + (i === 0 || i === coils ? 0 : (i % 2 === 0 ? -12 : 12));
    i === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();
  // 物块
  ctx.fillStyle = C.blue;
  rr(ctx, px - mw / 2, y0 - mh / 2, mw, mh, 7); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(m + 'kg', px, y0);
  // 平衡位置
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(eqX, y0 - 46); ctx.lineTo(eqX, y0 + 46); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('平衡位置 O', eqX, y0 + 50);
  // 位移、速度、回复力箭头
  if(Math.abs(x) > 0.02){
    arrow(ctx, eqX, y0 - 58, px, y0 - 58, C.teal, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('x=' + fx(x, 2) + 'm', (eqX + px) / 2, y0 - 62);
  }
  if(Math.abs(v) > 0.05){
    const vl = Math.min(70, Math.abs(v) * 12);
    arrow(ctx, px, y0 + 44, px + Math.sign(v) * vl, y0 + 44, C.blue, 2, 7);
    ctx.fillStyle = C.blue; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('v=' + fx(v, 1) + 'm/s', px + Math.sign(v) * vl / 2, y0 + 50);
  }
  if(Math.abs(F) > 0.1){
    const fl = Math.min(76, Math.abs(F) * 4);
    arrow(ctx, px, y0 - mh / 2 - 10, px + Math.sign(F) * fl, y0 - mh / 2 - 10, C.amber, 3, 9);
    ctx.fillStyle = C.amber; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('F=' + fx(F, 1) + 'N', px + Math.sign(F) * fl / 2, y0 - mh / 2 - 14);
  }

  // x-t 图像
  const gx0 = 46, gx1 = W - 18, gy0 = 236, gy1 = H - 42;
  const xToP = tt => gx0 + (tt % (2 * T)) / (2 * T) * (gx1 - gx0);
  const yToP = xx => (gy0 + gy1) / 2 - xx / Math.max(A, 0.5) * ((gy1 - gy0) / 2 - 8);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let i = 0; i <= 4; i++){ const xx = gx0 + (gx1 - gx0) * i / 4; ctx.beginPath(); ctx.moveTo(xx, gy0); ctx.lineTo(xx, gy1); ctx.stroke(); }
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(gx0, (gy0 + gy1) / 2); ctx.lineTo(gx1, (gy0 + gy1) / 2); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.stroke();
  // 完整曲线（浅色）
  ctx.strokeStyle = 'rgba(42,92,143,0.25)'; ctx.lineWidth = 2;
  ctx.beginPath();
  for(let i = 0; i <= 160; i++){
    const tt = 2 * T * i / 160;
    const xx = xToP(tt), yy = yToP(A * Math.cos(w * tt));
    i === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();
  // 已走过部分
  const tmod = t % (2 * T);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  ctx.beginPath();
  for(let i = 0; i <= 160; i++){
    const tt = tmod * i / 160;
    const xx = xToP(tt), yy = yToP(A * Math.cos(w * tt));
    i === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(xToP(tmod), yToP(x), 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('x-t 图像：x = A cos(ωt)，ω = √(k/m)', gx0, gy0 - 18);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('t', gx1, gy1 + 20);

  // 面板
  document.getElementById('aStat').textContent = fx(A, 1) + ' m';
  document.getElementById('TStat').textContent = fx(T, 2) + ' s';
  document.getElementById('fStat').textContent = fx(f, 2) + ' Hz';
  document.getElementById('xStat').textContent = fx(x, 2) + ' m';
  document.getElementById('FStat').textContent = fx(F, 1) + ' N';
  document.getElementById('aLbl').textContent = fx(A, 1) + ' m';
  document.getElementById('kLbl').textContent = k + ' N/m';
  document.getElementById('mLbl').textContent = fx(m, 1) + ' kg';

  document.getElementById('fb').innerHTML =
    `T = 2π√(m/k) = <b>${fx(T, 2)} s</b>——周期只由质量 m 和劲度系数 k 决定，<b>与振幅 A 无关</b>。位移最大时回复力最大、速度为 0；经过平衡位置时回复力为 0、速度最大。回复力 F = −kx，方向总指向平衡位置。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.04, (ts - lastTs) / 1000);
  lastTs = ts;
  t += dt;
  draw();
  raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ lastTs = 0; raf = requestAnimationFrame(loop); }
  else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
document.getElementById('resetBtn').addEventListener('click', () => {
  aSl.value = '2'; kSl.value = '8'; mSl.value = '2'; t = 0; draw();
});
[aSl, kSl, mSl].forEach(s => s.addEventListener('input', draw));

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 8. 电磁感应实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/电磁感应实验室.html',
    title='电磁感应实验室',
    subject='物理', grade='高中', topic='电磁感应', difficulty='高', priority='A', cognitive='变换',
    desc='导体棒在磁场中切割磁感线，调节 B、L、v、R，观察感应电动势、电流方向与安培力，理解 E=BLv',
    sub='让导体棒在磁场里向右运动，看回路中怎样产生感应电流，改变参数又有什么影响',
    pedagogy='''V1 动态跃迁: 导体棒运动→电流产生，静态图无法展示"切割"过程
// PEDAGOGY V2 表征桥接: 棒运动、电流方向、电表读数、数值同步更新
// PEDAGOGY V5 操作先于符号: 先看电流产生，再由反馈归纳 E=BLv
// PEDAGOGY V6 动作-数学一致: 速度向右→棒中电流向上（右手定则）
// PEDAGOGY V7 单一认知动作: 变换（B、L、v、R 如何控制感应电动势与电流）
// PEDAGOGY V8 概念反馈: 揭示"E=BLv，电流方向由右手定则判断"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='E = BLv 中，B、L 一定时 E 与 v 成正比（正比例函数）'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">磁感应强度 B</div><div class="stat-val" id="bStat" style="color:var(--ink)">0.50 T</div></div>
    <div class="stat"><div class="stat-lbl">电动势 E=BLv</div><div class="stat-val" id="eStat" style="color:var(--blue)">2.00 V</div></div>
    <div class="stat"><div class="stat-lbl">电流 I=E/R</div><div class="stat-val" id="iStat" style="color:var(--teal)">1.00 A</div></div>
    <div class="stat"><div class="stat-lbl">安培力 F=BIL</div><div class="stat-val" id="fStat" style="color:var(--amber)">0.50 N</div></div>
    <div class="stat"><div class="stat-lbl">电功率 P=EI</div><div class="stat-val" id="pStat" style="color:var(--ink)">2.00 W</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">磁感应强度 B</span><span class="ctrl-val" id="bLbl">0.50 T</span></div>
      <input type="range" id="bSl" min="0.1" max="2" step="0.05" value="0.5">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">导体棒有效长度 L</span><span class="ctrl-val" id="lLbl">1.0 m</span></div>
      <input type="range" id="lSl" min="0.2" max="2" step="0.1" value="1">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">运动速度 v</span><span class="ctrl-val" id="vLbl">4.0 m/s</span></div>
      <input type="range" id="vSl" min="0" max="10" step="0.5" value="4">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">回路电阻 R</span><span class="ctrl-val" id="rLbl">2.0 Ω</span></div>
      <input type="range" id="rSl" min="1" max="10" step="0.5" value="2">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="playBtn">⏸ 暂停</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">磁场方向垂直纸面向里（×）；导体棒向右运动</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const bSl = document.getElementById('bSl'), lSl = document.getElementById('lSl'), vSl = document.getElementById('vSl'), rSl = document.getElementById('rSl');
const playBtn = document.getElementById('playBtn');
let rodX = 150, playing = true, lastTs = 0, raf = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const B = +bSl.value, L = +lSl.value, v = +vSl.value, R = +rSl.value;
  const E = B * L * v, I = E / R, F = B * I * L, P = E * I;

  const railX0 = 84, railX1 = W - 40, yTop = 130, yBot = 300;
  // 磁场 ×
  ctx.strokeStyle = 'rgba(107,104,96,0.5)'; ctx.lineWidth = 1.2;
  for(let xx = railX0 + 30; xx < railX1; xx += 52){
    for(let yy = yTop + 30; yy < yBot; yy += 50){
      ctx.beginPath(); ctx.moveTo(xx - 4, yy - 4); ctx.lineTo(xx + 4, yy + 4); ctx.moveTo(xx + 4, yy - 4); ctx.lineTo(xx - 4, yy + 4); ctx.stroke();
    }
  }
  // 导轨
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(railX0, yTop); ctx.lineTo(railX1, yTop); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(railX0, yBot); ctx.lineTo(railX1, yBot); ctx.stroke();
  // 左侧电阻
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(railX0, yTop); ctx.lineTo(railX0, yBot); ctx.stroke();
  ctx.fillStyle = C.surface; ctx.fillRect(railX0 - 16, (yTop + yBot) / 2 - 26, 32, 52);
  ctx.strokeStyle = C.amber; ctx.lineWidth = 2;
  ctx.strokeRect(railX0 - 16, (yTop + yBot) / 2 - 26, 32, 52);
  ctx.fillStyle = C.amber; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('R', railX0, (yTop + yBot) / 2);

  // 导体棒
  const bx = rodX;
  ctx.strokeStyle = C.blue; ctx.lineWidth = 8; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(bx, yTop); ctx.lineTo(bx, yBot); ctx.stroke();
  ctx.lineCap = 'butt';
  ctx.fillStyle = C.blue; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('导体棒 L=' + fx(L, 1) + 'm', bx, yTop - 8);
  // 速度箭头
  if(v > 0){
    arrow(ctx, bx + 8, (yTop + yBot) / 2, bx + 8 + 24 + v * 6, (yTop + yBot) / 2, C.blue, 2.5, 8);
    ctx.fillStyle = C.blue; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('v=' + fx(v, 1) + 'm/s', bx + 14 + v * 6, (yTop + yBot) / 2 - 12);
  }
  // 电流方向（闭合回路，I 与 v 成正比；用箭头表示）
  if(E > 0.01){
    const arrowLen = Math.min(40, 16 + I * 4);
    // 棒中向上
    arrow(ctx, bx, yBot - 30, bx, yBot - 30 - arrowLen, C.teal, 2.5, 8);
    // 上轨向左
    arrow(ctx, bx - 30, yTop, bx - 30 - arrowLen, yTop, C.teal, 2.5, 8);
    // 下轨向右
    arrow(ctx, bx - 30, yBot, bx - 30 + arrowLen, yBot, C.teal, 2.5, 8);
    // 电阻处向下
    arrow(ctx, railX0, (yTop + yBot) / 2 - 46, railX0, (yTop + yBot) / 2 - 46 + Math.min(30, arrowLen), C.teal, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('感应电流方向：棒中向上 → 上轨向左 → 电阻向下 → 下轨向右', 20, H - 26);
  } else {
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('导体棒静止，不切割磁感线，没有感应电流', 20, H - 26);
  }
  // 电表
  const mx = W - 74, my = 64;
  ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.arc(mx, my, 26, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const ang = -Math.PI * 0.78 + Math.min(1, I / 10) * Math.PI * 0.56;
  ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(mx, my + 6); ctx.lineTo(mx + 18 * Math.cos(ang), my + 6 + 18 * Math.sin(ang)); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('电流表', mx, my + 30);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('磁场 B = ' + fx(B, 2) + ' T（垂直纸面向里 ×）', 20, 18);

  // 面板
  document.getElementById('bStat').textContent = fx(B, 2) + ' T';
  document.getElementById('eStat').textContent = fx(E, 2) + ' V';
  document.getElementById('iStat').textContent = fx(I, 2) + ' A';
  document.getElementById('fStat').textContent = fx(F, 2) + ' N';
  document.getElementById('pStat').textContent = fx(P, 2) + ' W';
  document.getElementById('bLbl').textContent = fx(B, 2) + ' T';
  document.getElementById('lLbl').textContent = fx(L, 1) + ' m';
  document.getElementById('vLbl').textContent = fx(v, 1) + ' m/s';
  document.getElementById('rLbl').textContent = fx(R, 1) + ' Ω';

  document.getElementById('fb').innerHTML =
    `E = BLv = ${fx(B, 2)} × ${fx(L, 1)} × ${fx(v, 1)} = <b>${fx(E, 2)} V</b>，I = E/R = <b>${fx(I, 2)} A</b>。导体棒切割磁感线产生感应电动势，v、B、L 越大 E 越大；电流方向用<b>右手定则</b>判断：磁感线穿入手心，拇指指向运动方向，四指指向棒中感应电流方向（向上）。安培力 F = BIL = ${fx(F, 2)} N，方向阻碍导体棒运动。`;
}

function loop(ts){
  if(!playing) return;
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.04, (ts - lastTs) / 1000);
  lastTs = ts;
  const v = +vSl.value;
  rodX += (10 + v * 14) * dt;
  const W = cvs.getBoundingClientRect().width;
  if(rodX > W - 70) rodX = 150;
  draw();
  raf = requestAnimationFrame(loop);
}
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ lastTs = 0; raf = requestAnimationFrame(loop); }
  else if(raf){ cancelAnimationFrame(raf); raf = null; }
});
document.getElementById('resetBtn').addEventListener('click', () => {
  bSl.value = '0.5'; lSl.value = '1'; vSl.value = '4'; rSl.value = '2'; rodX = 150; draw();
});
[bSl, lSl, vSl, rSl].forEach(s => s.addEventListener('input', draw));

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))
