# -*- coding: utf-8 -*-
"""物理 · 初中 8 个工具。"""

TOOLS = []

# ───────────────────────── 1. 速度图像实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/速度图像实验室.html',
    title='速度图像实验室',
    subject='物理', grade='初中', topic='机械运动', difficulty='中', priority='A', cognitive='变换',
    desc='拖动速度与时间滑杆，道路、s-t 图、v-t 图同步联动，理解 s=vt 与图像斜率、面积的含义',
    sub='拖动滑杆改变速度和时间，看小车的位置、s-t 图像和 v-t 图像怎样一起变化',
    pedagogy='''V1 动态跃迁: v 改变时 s-t 图斜率变陡、v-t 图高度改变，静态图无法展示"斜率=速度"
// PEDAGOGY V2 表征桥接: 道路位置、s-t 图、v-t 图、数值四层同步更新
// PEDAGOGY V5 操作先于符号: 先拖滑杆观察图像，再由反馈归纳 s=vt
// PEDAGOGY V6 动作-数学一致: 滑杆向右=v 增大=小车跑得更快=直线更陡
// PEDAGOGY V7 单一认知动作: 变换（参数 v 如何控制图像形态）
// PEDAGOGY V8 概念反馈: 揭示"s-t 图斜率就是速度、v-t 图面积就是位移"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='s = vt 就是过原点的正比例函数，斜率 k 在这里是速度 v'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">速度 v</div><div class="stat-val" id="vStat" style="color:var(--blue)">2.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">时间 t</div><div class="stat-val" id="tStat" style="color:var(--ink)">4.0 s</div></div>
    <div class="stat"><div class="stat-lbl">位移 s = vt</div><div class="stat-val" id="sStat" style="color:var(--teal)">8.0 m</div></div>
    <div class="stat"><div class="stat-lbl">s-t 图斜率</div><div class="stat-val" id="kStat" style="color:var(--amber)">2.0 m/s</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">速度 v</span><span class="ctrl-val" id="vLbl">2.0 m/s</span></div>
      <input type="range" id="vSl" min="0.5" max="5" step="0.1" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">时间 t</span><span class="ctrl-val" id="tLbl">4.0 s</span></div>
      <input type="range" id="tSl" min="0" max="10" step="0.1" value="4">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="playBtn">▶ 播放</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">拖动滑杆或点播放，观察小车与两幅图像同步变化</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const vSl = document.getElementById('vSl'), tSl = document.getElementById('tSl');
const playBtn = document.getElementById('playBtn');
let playing = false, timer = null;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const v = +vSl.value, t = +tSl.value, s = v * t;
  const maxS = 50;

  // ── 顶部道路：小车位置 ──
  const roadY = 64, roadX0 = 30, roadX1 = W - 30;
  ctx.strokeStyle = C.border; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(roadX0, roadY); ctx.lineTo(roadX1, roadY); ctx.stroke();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  for(let i = 0; i <= 10; i++){
    const x = roadX0 + (roadX1 - roadX0) * i / 10;
    ctx.beginPath(); ctx.moveTo(x, roadY - 4); ctx.lineTo(x, roadY + 4); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(String(i * 5), x, roadY + 7);
  }
  const carX = roadX0 + (roadX1 - roadX0) * Math.min(1, s / maxS);
  ctx.fillStyle = C.blue;
  rr(ctx, carX - 16, roadY - 20, 32, 16, 4); ctx.fill();
  ctx.fillStyle = C.blueD;
  ctx.beginPath(); ctx.arc(carX - 9, roadY - 3, 4, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(carX + 9, roadY - 3, 4, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('小车位置 s = ' + fx(s, 1) + ' m', roadX0, roadY - 26);

  // ── 两幅图像 ──
  const top = 105, bottom = H - 34, mid = W / 2;
  const gap = 18;
  const panels = [
    {x0: 46, x1: mid - gap / 2, title: 's-t 图像（斜率 = 速度）', color: C.blue},
    {x0: mid + gap / 2 + 8, x1: W - 16, title: 'v-t 图像（面积 = 位移）', color: C.teal}
  ];

  // s-t 图
  {
    const p = panels[0], pw = p.x1 - p.x0, ph = bottom - top;
    const xToP = tt => p.x0 + tt / 10 * pw;
    const yToP = ss => bottom - ss / maxS * ph;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1;
    for(let i = 0; i <= 10; i++){ ctx.beginPath(); ctx.moveTo(xToP(i), top); ctx.lineTo(xToP(i), bottom); ctx.stroke(); }
    for(let ss = 0; ss <= maxS; ss += 10){ ctx.beginPath(); ctx.moveTo(p.x0, yToP(ss)); ctx.lineTo(p.x1, yToP(ss)); ctx.stroke(); }
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(p.x0, top); ctx.lineTo(p.x0, bottom); ctx.lineTo(p.x1, bottom); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    for(let i = 0; i <= 10; i += 2) ctx.fillText(String(i), xToP(i), bottom + 4);
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    for(let ss = 0; ss <= maxS; ss += 10) ctx.fillText(String(ss), p.x0 - 5, yToP(ss));
    // 直线（裁剪到图框）
    ctx.save(); ctx.beginPath(); ctx.rect(p.x0, top, pw, ph); ctx.clip();
    ctx.strokeStyle = C.blue; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(xToP(0), yToP(0)); ctx.lineTo(xToP(10), yToP(10 * v)); ctx.stroke();
    ctx.restore();
    // 当前点
    ctx.fillStyle = C.blue;
    ctx.beginPath(); ctx.arc(xToP(t), yToP(Math.min(s, maxS)), 5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText(p.title, p.x0, top - 20);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
    ctx.fillText('s/m', p.x1, top - 20);
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('t/s', p.x1, bottom - 2);
  }

  // v-t 图
  {
    const p = panels[1], pw = p.x1 - p.x0, ph = bottom - top;
    const vMax = 5.5;
    const xToP = tt => p.x0 + tt / 10 * pw;
    const yToP = vv => bottom - vv / vMax * ph;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1;
    for(let i = 0; i <= 10; i++){ ctx.beginPath(); ctx.moveTo(xToP(i), top); ctx.lineTo(xToP(i), bottom); ctx.stroke(); }
    for(let vv = 0; vv <= 5; vv += 1){ ctx.beginPath(); ctx.moveTo(p.x0, yToP(vv)); ctx.lineTo(p.x1, yToP(vv)); ctx.stroke(); }
    // 面积
    ctx.fillStyle = 'rgba(15,110,86,0.16)';
    ctx.fillRect(xToP(0), yToP(v), xToP(t) - xToP(0), yToP(0) - yToP(v));
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(p.x0, top); ctx.lineTo(p.x0, bottom); ctx.lineTo(p.x1, bottom); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    for(let i = 0; i <= 10; i += 2) ctx.fillText(String(i), xToP(i), bottom + 4);
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    for(let vv = 0; vv <= 5; vv++) ctx.fillText(String(vv), p.x0 - 5, yToP(vv));
    ctx.strokeStyle = C.teal; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(xToP(0), yToP(v)); ctx.lineTo(xToP(10), yToP(v)); ctx.stroke();
    ctx.fillStyle = C.teal;
    ctx.beginPath(); ctx.arc(xToP(t), yToP(v), 5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText(p.title, p.x0, top - 20);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
    ctx.fillText('v/(m/s)', p.x1, top - 20);
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
    ctx.fillText('t/s', p.x1, bottom - 2);
    // 面积标注
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if(t > 1.2) ctx.fillText('面积 = ' + fx(s, 1) + ' m', (xToP(0) + xToP(t)) / 2, (yToP(0) + yToP(v)) / 2);
  }

  // ── 数值与反馈 ──
  document.getElementById('vStat').textContent = fx(v, 1) + ' m/s';
  document.getElementById('tStat').textContent = fx(t, 1) + ' s';
  document.getElementById('sStat').textContent = fx(s, 1) + ' m';
  document.getElementById('kStat').textContent = fx(v, 1) + ' m/s';
  document.getElementById('vLbl').textContent = fx(v, 1) + ' m/s';
  document.getElementById('tLbl').textContent = fx(t, 1) + ' s';
  document.getElementById('fb').innerHTML =
    `v = <b>${fx(v, 1)} m/s</b>，t = <b>${fx(t, 1)} s</b> → s = vt = <b>${fx(s, 1)} m</b>。` +
    `s-t 图像是过原点的直线，斜率就是速度 ${fx(v, 1)} m/s；v-t 图像是一条水平线，它与时间轴围成的面积 = ${fx(s, 1)} m，正好等于位移。` +
    `速度越大，s-t 直线越陡，相同时间内的位移越大。`;
}

function tick(){
  let t = +tSl.value + 0.1;
  if(t > 10) t = 0;
  tSl.value = t.toFixed(1);
  draw();
}

playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
  if(playing){ timer = setInterval(tick, 90); }
  else { clearInterval(timer); timer = null; }
});

document.getElementById('resetBtn').addEventListener('click', () => {
  playing = false; playBtn.textContent = '▶ 播放';
  if(timer){ clearInterval(timer); timer = null; }
  vSl.value = '2'; tSl.value = '4';
  draw();
});

vSl.addEventListener('input', draw);
tSl.addEventListener('input', draw);

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 2. 杠杆平衡实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/杠杆平衡实验室.html',
    title='杠杆平衡实验室',
    subject='物理', grade='初中', topic='简单机械', difficulty='低', priority='A', cognitive='比较',
    desc='拖动两侧力与力臂的滑杆，观察杠杆倾斜方向，验证杠杆平衡条件 F₁L₁ = F₂L₂',
    sub='改变两侧的力和力臂，看杠杆往哪边沉，找出让它保持水平的条件',
    pedagogy='''V1 动态跃迁: 力矩变化→杠杆实时倾斜，静态图难以呈现"哪边会沉"
// PEDAGOGY V2 表征桥接: 杠杆姿态、力矩数值、平衡状态同步更新
// PEDAGOGY V5 操作先于符号: 先拖滑杆观察平衡，再由反馈给出 F₁L₁=F₂L₂
// PEDAGOGY V6 动作-数学一致: 力臂越长/力越大，那一端越向下沉
// PEDAGOGY V7 单一认知动作: 比较（比较两侧力矩大小）
// PEDAGOGY V8 概念反馈: 揭示"平衡取决于力与力臂的乘积，而不是力本身"''',
    mathlink=dict(href='../../数学/初中/反比例函数.html', name='反比例函数',
                  note='F₁L₁ = F₂L₂ 中，若力矩一定，F 与 L 成反比例关系'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">左侧力矩 F₁L₁</div><div class="stat-val" id="t1Stat" style="color:var(--blue)">8.0 N·格</div></div>
    <div class="stat"><div class="stat-lbl">右侧力矩 F₂L₂</div><div class="stat-val" id="t2Stat" style="color:var(--amber)">8.0 N·格</div></div>
    <div class="stat"><div class="stat-lbl">杠杆状态</div><div class="stat-val" id="stStat" style="color:var(--teal)">平衡</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">左侧力 F₁</span><span class="ctrl-val" id="f1Lbl">4.0 N</span></div>
      <input type="range" id="f1Sl" min="1" max="10" step="0.5" value="4">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">左侧力臂 L₁</span><span class="ctrl-val" id="l1Lbl">2.0 格</span></div>
      <input type="range" id="l1Sl" min="1" max="5" step="0.5" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">右侧力 F₂</span><span class="ctrl-val" id="f2Lbl">2.0 N</span></div>
      <input type="range" id="f2Sl" min="1" max="10" step="0.5" value="2">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">右侧力臂 L₂</span><span class="ctrl-val" id="l2Lbl">4.0 格</span></div>
      <input type="range" id="l2Sl" min="1" max="5" step="0.5" value="4">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置为平衡状态</button>
      <span class="note">力臂 = 支点到力的作用线的距离；杠杆绕支点转动</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 380;
let ctx;
const ids = ['f1Sl', 'l1Sl', 'f2Sl', 'l2Sl'];
const el = {};
ids.forEach(id => el[id] = document.getElementById(id));

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const F1 = +el.f1Sl.value, L1 = +el.l1Sl.value, F2 = +el.f2Sl.value, L2 = +el.l2Sl.value;
  const t1 = F1 * L1, t2 = F2 * L2;
  const balanced = Math.abs(t1 - t2) < 1e-6;

  const cx = W / 2, cy = 190;
  const armPx = Math.min(W * 0.40, 300);
  const unit = armPx / 5;
  const ang = Math.max(-0.34, Math.min(0.34, (t1 - t2) * 0.028));

  // 支点底座
  ctx.fillStyle = C.border;
  ctx.beginPath(); ctx.moveTo(cx, cy + 6); ctx.lineTo(cx - 28, cy + 78); ctx.lineTo(cx + 28, cy + 78); ctx.closePath(); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('支点', cx, cy + 82);

  // 杠杆
  const cos = Math.cos(ang), sin = Math.sin(ang);
  const leftEnd = [cx - armPx * cos, cy + armPx * sin];
  const rightEnd = [cx + armPx * cos, cy - armPx * sin];
  ctx.strokeStyle = balanced ? C.teal : C.ink2; ctx.lineWidth = 9; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(leftEnd[0], leftEnd[1]); ctx.lineTo(rightEnd[0], rightEnd[1]); ctx.stroke();
  ctx.lineCap = 'butt';
  // 刻度
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  for(let i = 1; i <= 5; i++){
    const lx = cx - i * unit * cos, ly = cy + i * unit * sin;
    const rx = cx + i * unit * cos, ry = cy - i * unit * sin;
    ctx.beginPath(); ctx.arc(lx, ly, 2, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(rx, ry, 2, 0, Math.PI * 2); ctx.fill();
  }
  // 支点圆
  ctx.fillStyle = C.ink;
  ctx.beginPath(); ctx.arc(cx, cy, 6, 0, Math.PI * 2); ctx.fill();

  // 悬挂重物
  function hang(side, dist, force, color, label){
    const sgn = side === 'left' ? -1 : 1;
    const px = cx + sgn * dist * unit * cos;
    const py = cy - sgn * dist * unit * sin;
    ctx.strokeStyle = color; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py + 34); ctx.stroke();
    ctx.fillStyle = color;
    rr(ctx, px - 22, py + 34, 44, 30, 6); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(force + 'N', px, py + 49);
    ctx.fillStyle = color; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText(label + '：' + fx(force * dist, 1) + ' N·格', px, py - 8);
    // 力臂虚线
    ctx.strokeStyle = color; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
    ctx.beginPath(); ctx.moveTo(cx, cy + 98); ctx.lineTo(px, cy + 98); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = color; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(dist + ' 格', (cx + px) / 2, cy + 102);
  }
  hang('left', L1, F1, C.blue, 'F₁L₁');
  hang('right', L2, F2, C.amber, 'F₂L₂');

  // 状态文字
  ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillStyle = balanced ? C.teal : C.ink2;
  ctx.fillText(balanced ? '两边力矩相等 → 杠杆平衡' : (t1 > t2 ? '左边力矩大 → 左端下沉' : '右边力矩大 → 右端下沉'), cx, 18);

  // 面板数值
  document.getElementById('t1Stat').textContent = fx(t1, 1) + ' N·格';
  document.getElementById('t2Stat').textContent = fx(t2, 1) + ' N·格';
  document.getElementById('stStat').textContent = balanced ? '平衡' : (t1 > t2 ? '左端下沉' : '右端下沉');
  document.getElementById('stStat').style.color = balanced ? C.teal : C.amber;
  document.getElementById('f1Lbl').textContent = fx(F1, 1) + ' N';
  document.getElementById('l1Lbl').textContent = fx(L1, 1) + ' 格';
  document.getElementById('f2Lbl').textContent = fx(F2, 1) + ' N';
  document.getElementById('l2Lbl').textContent = fx(L2, 1) + ' 格';

  const fb = document.getElementById('fb');
  if(balanced){
    fb.innerHTML = `F₁L₁ = ${fx(F1, 1)} × ${fx(L1, 1)} = <b>${fx(t1, 1)}</b> N·格，F₂L₂ = ${fx(F2, 1)} × ${fx(L2, 1)} = <b>${fx(t2, 1)}</b> N·格，两边相等，杠杆水平平衡——这就是杠杆平衡条件 <b>F₁L₁ = F₂L₂</b>。注意：决定是否平衡的是力和力臂的乘积，不是力本身。`;
  } else {
    const big = t1 > t2 ? '左' : '右';
    fb.innerHTML = `F₁L₁ = <b>${fx(t1, 1)}</b> N·格，F₂L₂ = <b>${fx(t2, 1)}</b> N·格，${big}边力矩更大，所以${big}端下沉。要让杠杆重新平衡，可以减小${big}边的力或力臂，或者增大另一边的力或力臂，使两边乘积相等。`;
  }
}

ids.forEach(id => el[id].addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => {
  el.f1Sl.value = '4'; el.l1Sl.value = '2'; el.f2Sl.value = '2'; el.l2Sl.value = '4';
  draw();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 3. 凸透镜成像规律 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/凸透镜成像规律.html',
    title='凸透镜成像规律实验室',
    subject='物理', grade='初中', topic='透镜及其应用', difficulty='高', priority='A', cognitive='变换',
    desc='拖动蜡烛（物距）与焦距，观察像的位置、大小、倒正变化，归纳凸透镜成像规律',
    sub='拖动滑杆改变物距和焦距，看像怎样在透镜另一侧移动、放大或缩小',
    pedagogy='''V1 动态跃迁: 物距连续变化时像的位置和大小连续改变，静态图无法展示临界点
// PEDAGOGY V2 表征桥接: 物体、光线、像、物距/像距数值同步更新
// PEDAGOGY V5 操作先于符号: 先拖动物距观察像，再由反馈归纳成像规律
// PEDAGOGY V6 动作-数学一致: 滑杆向右=物距增大=物体远离透镜
// PEDAGOGY V7 单一认知动作: 变换（物距如何控制像的性质）
// PEDAGOGY V8 概念反馈: 揭示 u>2f / f<u<2f / u<f 三类成像规律''',
    mathlink=dict(href='../../数学/初中/相似三角形缩放器.html', name='相似三角形缩放器',
                  note='像的大小 = 物的大小 × v/u，放大率来自相似三角形'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物距 u</div><div class="stat-val" id="uStat" style="color:var(--blue)">25.0 cm</div></div>
    <div class="stat"><div class="stat-lbl">像距 v</div><div class="stat-val" id="vStat" style="color:var(--teal)">16.7 cm</div></div>
    <div class="stat"><div class="stat-lbl">放大率 |v/u|</div><div class="stat-val" id="mStat" style="color:var(--amber)">0.67</div></div>
    <div class="stat"><div class="stat-lbl">像的性质</div><div class="stat-val" id="nStat" style="font-size:13px;color:var(--ink)">倒立缩小实像</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">物距 u（物体到透镜的距离）</span><span class="ctrl-val" id="uLbl">25.0 cm</span></div>
      <input type="range" id="uSl" min="2" max="40" step="0.5" value="25">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">焦距 f</span><span class="ctrl-val" id="fLbl">10.0 cm</span></div>
      <input type="range" id="fSl" min="5" max="15" step="0.5" value="10">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">蓝色箭头是物体，绿色箭头是像（虚线表示虚像）；F 为焦点，2F 为二倍焦距处</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const uSl = document.getElementById('uSl'), fSl = document.getElementById('fSl');

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const u = +uSl.value, f = +fSl.value;
  const cx = W / 2, cy = H / 2 + 18;
  const worldHalf = 46;
  const scale = Math.min((W / 2 - 14) / worldHalf, (H * 0.30) / 8);
  const hObj = 4;
  const objX = cx - u * scale, objTop = cy - hObj * scale;

  // 主光轴
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(8, cy); ctx.lineTo(W - 8, cy); ctx.stroke();
  // 透镜
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx, cy - 108); ctx.lineTo(cx, cy + 108); ctx.stroke();
  ctx.fillStyle = C.ink2;
  ctx.beginPath(); ctx.moveTo(cx, cy - 116); ctx.lineTo(cx - 6, cy - 104); ctx.lineTo(cx + 6, cy - 104); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(cx, cy + 116); ctx.lineTo(cx - 6, cy + 104); ctx.lineTo(cx + 6, cy + 104); ctx.closePath(); ctx.fill();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('凸透镜', cx, cy + 122);

  // 焦点与 2F
  ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textBaseline = 'bottom';
  [['F', f], ['2F', 2 * f]].forEach(([name, d]) => {
    [-1, 1].forEach(sgn => {
      const x = cx + sgn * d * scale;
      ctx.fillStyle = C.ink3;
      ctx.beginPath(); ctx.arc(x, cy, 3, 0, Math.PI * 2); ctx.fill();
      ctx.fillText(name, x, cy - 6);
    });
  });

  // 物体
  arrow(ctx, objX, cy, objX, objTop, C.blue, 4, 9);
  ctx.fillStyle = C.blue; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('物体', objX, cy + 6);

  // 成像计算
  const nearFocus = Math.abs(u - f) < 0.26;
  let v = nearFocus ? Infinity : (u * f) / (u - f);
  const m = nearFocus ? Infinity : -v / u; // 负=倒立
  const nature = nearFocus ? '不成像（平行光）'
    : (u > 2 * f + 0.01) ? '倒立缩小实像'
    : (Math.abs(u - 2 * f) <= 0.01) ? '倒立等大实像'
    : (u > f) ? '倒立放大实像'
    : '正立放大虚像';

  // 光线
  ctx.lineWidth = 1.6;
  function rayToX(x1, y1, x2, y2, xEnd, color, dash){
    if(Math.abs(x2 - x1) < 1e-6) return;
    const tt = (xEnd - x1) / (x2 - x1);
    const yEnd = y1 + (y2 - y1) * tt;
    ctx.strokeStyle = color; ctx.setLineDash(dash || []);
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(xEnd, yEnd); ctx.stroke();
    ctx.setLineDash([]);
  }
  const rightX = W - 8, leftX = 8;
  const fRightX = cx + f * scale;
  // 平行光线 → 经焦点
  ctx.strokeStyle = C.amber; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(objX, objTop); ctx.lineTo(cx, objTop); ctx.stroke();
  rayToX(cx, objTop, fRightX, cy, rightX, C.amber);
  // 过光心光线
  rayToX(objX, objTop, cx, cy, rightX, C.blue);
  // 虚像：反向延长
  if(!nearFocus && v < 0){
    rayToX(cx, objTop, fRightX, cy, leftX, C.amber, [5, 5]);
    rayToX(objX, objTop, cx, cy, leftX, C.blue, [5, 5]);
  }

  // 像
  let vTxt = '—';
  if(!nearFocus){
    const ix = cx + v * scale;
    const iy = cy - m * hObj * scale;
    const clampedX = Math.max(10, Math.min(W - 10, ix));
    const real = v > 0;
    ctx.strokeStyle = real ? C.teal : C.amber; ctx.lineWidth = 4;
    ctx.setLineDash(real ? [] : [6, 5]);
    arrow(ctx, clampedX, cy, clampedX, iy, real ? C.teal : C.amber, 4, 9);
    ctx.setLineDash([]);
    ctx.fillStyle = real ? C.teal : C.amber; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(real ? '实像' : '虚像', clampedX, cy + 6);
    vTxt = fx(v, 1) + ' cm' + (Math.abs(v) > worldHalf ? '（超出画面）' : '');
  }

  // 物距/像距标注
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(objX, cy + 26); ctx.lineTo(cx, cy + 26); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx, cy + 26); ctx.lineTo(Math.min(W - 8, cx + (nearFocus ? 0 : v * scale)), cy + 26); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('u=' + fx(u, 1), (objX + cx) / 2, cy + 23);
  if(!nearFocus && Math.abs(v) < worldHalf) ctx.fillText('v=' + fx(v, 1), cx + v * scale / 2, cy + 23);

  // 面板
  document.getElementById('uStat').textContent = fx(u, 1) + ' cm';
  document.getElementById('vStat').textContent = vTxt;
  document.getElementById('mStat').textContent = nearFocus ? '—' : fx(Math.abs(m), 2);
  document.getElementById('nStat').textContent = nature;
  document.getElementById('uLbl').textContent = fx(u, 1) + ' cm';
  document.getElementById('fLbl').textContent = fx(f, 1) + ' cm';

  // 反馈
  const fb = document.getElementById('fb');
  let tip;
  if(nearFocus){
    tip = `u = f = ${fx(f, 1)} cm 时，从焦点发出的光经凸透镜后变成平行光，<b>不成像</b>。`;
  } else if(u > 2 * f + 0.01){
    tip = `u = ${fx(u, 1)} cm > 2f = ${fx(2 * f, 1)} cm → 像距 v = ${fx(v, 1)} cm，成<b>倒立、缩小的实像</b>（照相机原理）。`;
  } else if(Math.abs(u - 2 * f) <= 0.01){
    tip = `u = 2f = ${fx(u, 1)} cm → 像距 v = ${fx(v, 1)} cm，成<b>倒立、等大的实像</b>，这是放大和缩小的分界点。`;
  } else if(u > f){
    tip = `f = ${fx(f, 1)} cm < u = ${fx(u, 1)} cm < 2f = ${fx(2 * f, 1)} cm → 像距 v = ${fx(v, 1)} cm，成<b>倒立、放大的实像</b>（投影仪原理）。`;
  } else {
    tip = `u = ${fx(u, 1)} cm < f = ${fx(f, 1)} cm → 成正立、放大的<b>虚像</b>（放大镜原理），像与物在透镜同侧，光屏承接不到。`;
  }
  fb.innerHTML = tip + ` 规律：物近像远像变大；u = 2f 是缩小与放大的分界，u = f 是实像与虚像的分界。满足 1/u + 1/v = 1/f。`;
}

uSl.addEventListener('input', draw);
fSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => { uSl.value = '25'; fSl.value = '10'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 4. 浮力与密度实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/浮力与密度实验室.html',
    title='浮力与密度实验室',
    subject='物理', grade='初中', topic='浮力', difficulty='中', priority='A', cognitive='模拟',
    desc='调节物体密度、液体密度与体积，观察物体漂浮、悬浮或下沉，理解阿基米德原理与浮沉条件',
    sub='改变物体和液体的密度，看物体是漂着、悬着还是沉底，浮力又怎样变化',
    pedagogy='''V1 动态跃迁: 密度对比变化→浮沉状态实时切换，静态图难以展示临界状态
// PEDAGOGY V2 表征桥接: 物体位置、浮力/重力箭头、数值同步更新
// PEDAGOGY V5 操作先于符号: 先调密度观察浮沉，再由反馈归纳 ρ物 与 ρ液 的关系
// PEDAGOGY V6 动作-数学一致: 物体密度增大→下沉趋势增强
// PEDAGOGY V7 单一认知动作: 模拟（浮沉条件的动态模拟）
// PEDAGOGY V8 概念反馈: 揭示漂浮时 F浮=G、浸入体积比=ρ物/ρ液''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='F浮 = ρ液gV排 中，浮力与排开液体的体积 V排 成正比'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物体密度 ρ物</div><div class="stat-val" id="roStat" style="color:var(--blue)">0.60 g/cm³</div></div>
    <div class="stat"><div class="stat-lbl">液体密度 ρ液</div><div class="stat-val" id="rlStat" style="color:var(--teal)">1.00 g/cm³</div></div>
    <div class="stat"><div class="stat-lbl">浮力 F浮</div><div class="stat-val" id="fbStat" style="color:var(--teal)">0.38 N</div></div>
    <div class="stat"><div class="stat-lbl">重力 G</div><div class="stat-val" id="gStat" style="color:var(--amber)">0.38 N</div></div>
    <div class="stat"><div class="stat-lbl">状态</div><div class="stat-val" id="stStat" style="font-size:15px">漂浮</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">物体密度 ρ物</span><span class="ctrl-val" id="roLbl">0.60 g/cm³</span></div>
      <input type="range" id="roSl" min="0.2" max="2.0" step="0.05" value="0.6">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">液体密度 ρ液</span><span class="ctrl-val" id="rlLbl">1.00 g/cm³</span></div>
      <input type="range" id="rlSl" min="0.7" max="1.4" step="0.05" value="1.0">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">物体体积 V</span><span class="ctrl-val" id="vLbl">64 cm³</span></div>
      <input type="range" id="vSl" min="20" max="100" step="4" value="64">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button><span class="note">g 取 10 N/kg</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const roSl = document.getElementById('roSl'), rlSl = document.getElementById('rlSl'), vSl = document.getElementById('vSl');

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const ro = +roSl.value, rl = +rlSl.value, V = +vSl.value;
  const G = ro * V / 100;         // N（g=10）
  const Fmax = rl * V / 100;      // 全部浸没时的浮力
  const eps = 0.001;
  let state, Fb, subFrac;
  if(ro > rl + eps){ state = '下沉'; Fb = Fmax; subFrac = 1; }
  else if(ro < rl - eps){ state = '漂浮'; Fb = G; subFrac = ro / rl; }
  else { state = '悬浮'; Fb = G; subFrac = 1; }

  // 容器
  const bx0 = W * 0.24, bx1 = W * 0.76, bTop = 70, bBot = 370;
  const surface = 120;
  ctx.fillStyle = 'rgba(42,92,143,0.12)';
  ctx.fillRect(bx0 + 6, surface, bx1 - bx0 - 12, bBot - surface);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(bx0 + 6, surface); ctx.lineTo(bx1 - 6, surface); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('液面', bx1 + 8, surface + 4);

  // 物块尺寸与位置
  const side = 50 + 28 * (V - 20) / 80;
  const cx = W / 2;
  let topY;
  if(state === '下沉') topY = bBot - side;
  else if(state === '悬浮') topY = surface + (bBot - surface - side) / 2;
  else topY = surface - side * (1 - subFrac);

  // 物块（在水中部分被水色轻微覆盖）
  ctx.fillStyle = ro > rl + eps ? '#c9a227' : '#d8b45a';
  rr(ctx, cx - side / 2, topY, side, side, 6); ctx.fill();
  ctx.strokeStyle = '#8a6d1f'; ctx.lineWidth = 1.5; ctx.stroke();
  // 液面以下遮罩
  if(topY + side > surface){
    ctx.save(); ctx.beginPath(); ctx.rect(bx0 + 6, surface, bx1 - bx0 - 12, bBot - surface); ctx.clip();
    ctx.fillStyle = 'rgba(42,92,143,0.18)';
    rr(ctx, cx - side / 2, topY, side, side, 6); ctx.fill();
    ctx.restore();
  }
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('ρ物=' + fx(ro, 2), cx, topY + side / 2 - 8);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('V=' + V + 'cm³', cx, topY + side / 2 + 10);

  // 力箭头
  const my = topY + side / 2;
  const lenG = 16 + G * 30;
  arrow(ctx, cx, my, cx, my + lenG, C.amber, 3, 8);
  ctx.fillStyle = C.amber; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('G=' + fx(G, 2) + 'N', cx + 8, my + lenG * 0.6);
  if(Fb > 0.005){
    const lenF = 16 + Fb * 30;
    arrow(ctx, cx - 4, my, cx - 4, my - lenF, C.teal, 3, 8);
    ctx.fillStyle = C.teal; ctx.textAlign = 'right';
    ctx.fillText('F浮=' + fx(Fb, 2) + 'N', cx - 12, my - lenF * 0.6);
  }

  // 面板
  document.getElementById('roStat').textContent = fx(ro, 2) + ' g/cm³';
  document.getElementById('rlStat').textContent = fx(rl, 2) + ' g/cm³';
  document.getElementById('fbStat').textContent = fx(Fb, 2) + ' N';
  document.getElementById('gStat').textContent = fx(G, 2) + ' N';
  document.getElementById('stStat').textContent = state;
  document.getElementById('stStat').style.color = state === '漂浮' ? C.teal : state === '悬浮' ? C.blue : C.amber;
  document.getElementById('roLbl').textContent = fx(ro, 2) + ' g/cm³';
  document.getElementById('rlLbl').textContent = fx(rl, 2) + ' g/cm³';
  document.getElementById('vLbl').textContent = V + ' cm³';

  const fb = document.getElementById('fb');
  if(state === '漂浮'){
    fb.innerHTML = `ρ物 = ${fx(ro, 2)} < ρ液 = ${fx(rl, 2)} g/cm³ → 物体<b>漂浮</b>。漂浮时 F浮 = G = ${fx(G, 2)} N，浸入液体的体积占总体积的 ρ物/ρ液 = <b>${(subFrac * 100).toFixed(0)}%</b>。密度比越小，露出液面的部分越多。`;
  } else if(state === '悬浮'){
    fb.innerHTML = `ρ物 = ρ液 = ${fx(ro, 2)} g/cm³ → 物体<b>悬浮</b>在液体中，F浮 = G = ${fx(G, 2)} N。悬浮时物体全部浸没，可以停在液体内部任意深度。`;
  } else {
    fb.innerHTML = `ρ物 = ${fx(ro, 2)} > ρ液 = ${fx(rl, 2)} g/cm³ → 物体<b>下沉</b>到底部。全部浸没时 F浮 = ρ液gV排 = ${fx(Fmax, 2)} N，小于重力 G = ${fx(G, 2)} N，所以还受到支持力 ${fx(G - Fmax, 2)} N。`;
  }
  fb.innerHTML += ` 阿基米德原理：F浮 = ρ液gV排。`;
}

[roSl, rlSl, vSl].forEach(s => s.addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => {
  roSl.value = '0.6'; rlSl.value = '1.0'; vSl.value = '64'; draw();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 5. 串并联电路实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/串并联电路实验室.html',
    title='串并联电路实验室',
    subject='物理', grade='初中', topic='电流和电路', difficulty='中', priority='A', cognitive='比较',
    desc='切换串联与并联，调节电源电压和两个电阻，比较电流、电压、总电阻的分配规律',
    sub='切换串联和并联两种接法，比较电流、电压和总电阻有什么不同',
    pedagogy='''V1 动态跃迁: 接法切换与参数变化→电路图、电流、电压实时联动
// PEDAGOGY V2 表征桥接: 电路结构、电流电压数值、反馈文字同步更新
// PEDAGOGY V5 操作先于符号: 先切换接法观察规律，再由反馈总结公式
// PEDAGOGY V7 单一认知动作: 比较（比较串联与并联的电流、电压、电阻规律）
// PEDAGOGY V8 概念反馈: 揭示"串联分压、并联分流"的本质''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='I = U/R 中，电阻一定时电流与电压成正比'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">总电阻 R</div><div class="stat-val" id="rStat" style="color:var(--blue)">18 Ω</div></div>
    <div class="stat"><div class="stat-lbl">干路电流 I</div><div class="stat-val" id="iStat" style="color:var(--teal)">0.33 A</div></div>
    <div class="stat"><div class="stat-lbl">R₁：电流 / 电压</div><div class="stat-val" id="r1Stat" style="font-size:14px">0.33 A / 2.0 V</div></div>
    <div class="stat"><div class="stat-lbl">R₂：电流 / 电压</div><div class="stat-val" id="r2Stat" style="font-size:14px">0.33 A / 4.0 V</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" data-mode="series">串联</button>
        <button class="btn" data-mode="parallel">并联</button>
        <span class="note" id="modeNote">串联：电流只有一条路径</span>
      </div>
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">电源电压 U</span><span class="ctrl-val" id="uLbl">6.0 V</span></div>
      <input type="range" id="uSl" min="1" max="12" step="0.5" value="6">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">电阻 R₁</span><span class="ctrl-val" id="r1Lbl">6 Ω</span></div>
      <input type="range" id="r1Sl" min="2" max="30" step="1" value="6">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">电阻 R₂</span><span class="ctrl-val" id="r2Lbl">12 Ω</span></div>
      <input type="range" id="r2Sl" min="2" max="30" step="1" value="12">
    </div>
    <div class="ctrl" style="align-self:end">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
let mode = 'series';
const uSl = document.getElementById('uSl'), r1Sl = document.getElementById('r1Sl'), r2Sl = document.getElementById('r2Sl');

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const U = +uSl.value, R1 = +r1Sl.value, R2 = +r2Sl.value;
  let Req, I, I1, I2, U1, U2;
  if(mode === 'series'){
    Req = R1 + R2; I = U / Req; I1 = I2 = I; U1 = I * R1; U2 = I * R2;
  } else {
    Req = (R1 * R2) / (R1 + R2); U1 = U2 = U; I1 = U / R1; I2 = U / R2; I = I1 + I2;
  }

  const x0 = 78, x1 = W - 78, yTop = 118, yBot = 312;
  const wire = (x1_, y1_, x2_, y2_) => { ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x1_, y1_); ctx.lineTo(x2_, y2_); ctx.stroke(); };

  function battery(x, y){
    ctx.fillStyle = C.surface;
    ctx.fillRect(x - 22, y - 26, 44, 52);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(x - 14, y - 16); ctx.lineTo(x + 14, y - 16); ctx.stroke();
    ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(x - 7, y + 14); ctx.lineTo(x + 7, y + 14); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('U=' + fx(U, 1) + 'V', x, y);
  }
  function resistor(cx, cy, label, color){
    ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineWidth = 2;
    rr(ctx, cx - 36, cy - 18, 72, 36, 8); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(label, cx, cy + 1);
  }
  function ammeter(cx, cy, val){
    ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.arc(cx, cy, 24, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    const ang = -Math.PI * 0.75 + Math.min(1, val / 6) * Math.PI * 0.5;
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx, cy + 4); ctx.lineTo(cx + 17 * Math.cos(ang), cy + 4 + 17 * Math.sin(ang)); ctx.stroke();
    ctx.fillStyle = C.blue; ctx.font = "bold 10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(fx(val, 2) + 'A', cx, cy + 15);
  }

  if(mode === 'series'){
    // 单回路
    wire(x0, yTop, x1, yTop); wire(x1, yTop, x1, yBot); wire(x1, yBot, x0, yBot); wire(x0, yBot, x0, yTop);
    battery(x0, (yTop + yBot) / 2);
    resistor(W * 0.36, yTop, 'R₁=' + R1 + 'Ω', C.blue);
    resistor(W * 0.66, yTop, 'R₂=' + R2 + 'Ω', C.blue);
    ammeter(W * 0.5, yBot, I);
    // 电压标注
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('U₁=' + fx(U1, 1) + 'V', W * 0.36, yTop - 26);
    ctx.fillText('U₂=' + fx(U2, 1) + 'V', W * 0.66, yTop - 26);
    ctx.fillStyle = C.teal; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('I=' + fx(I, 2) + 'A（处处相等）', W * 0.5, yBot + 32);
    // 电流方向箭头
    arrow(ctx, W * 0.5 - 40, yBot, W * 0.5 - 70, yBot, C.teal, 2, 7);
    arrow(ctx, W * 0.5 + 40, yTop, W * 0.5 + 70, yTop, C.teal, 2, 7);
  } else {
    // 并联：电池在左，两条竖直支路
    wire(x0, yTop, x1, yTop); wire(x1, yTop, x1, yBot); wire(x1, yBot, x0, yBot); wire(x0, yBot, x0, yTop);
    battery(x0, (yTop + yBot) / 2);
    const bx1 = W * 0.46, bx2 = W * 0.76;
    wire(bx1, yTop, bx1, yBot); wire(bx2, yTop, bx2, yBot);
    resistor(bx1, (yTop + yBot) / 2, 'R₁=' + R1 + 'Ω', C.blue);
    resistor(bx2, (yTop + yBot) / 2, 'R₂=' + R2 + 'Ω', C.blue);
    ammeter(W * 0.24, yBot, I);
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('U=' + fx(U, 1) + 'V', bx1, yTop - 10);
    ctx.fillText('U=' + fx(U, 1) + 'V', bx2, yTop - 10);
    ctx.fillStyle = C.teal; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('I₁=' + fx(I1, 2) + 'A', bx1, (yTop + yBot) / 2 + 26);
    ctx.fillText('I₂=' + fx(I2, 2) + 'A', bx2, (yTop + yBot) / 2 + 26);
    ctx.fillText('干路 I=' + fx(I, 2) + 'A', W * 0.5, yBot + 30);
  }
  // 电源标签
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('电源', x0, yBot + 8);

  // 面板
  document.getElementById('rStat').textContent = fx(Req, 1) + ' Ω';
  document.getElementById('iStat').textContent = fx(I, 2) + ' A';
  document.getElementById('r1Stat').textContent = fx(I1, 2) + ' A / ' + fx(U1, 1) + ' V';
  document.getElementById('r2Stat').textContent = fx(I2, 2) + ' A / ' + fx(U2, 1) + ' V';
  document.getElementById('uLbl').textContent = fx(U, 1) + ' V';
  document.getElementById('r1Lbl').textContent = R1 + ' Ω';
  document.getElementById('r2Lbl').textContent = R2 + ' Ω';
  document.getElementById('modeNote').textContent = mode === 'series' ? '串联：电流只有一条路径' : '并联：电流有多条支路';

  const fb = document.getElementById('fb');
  if(mode === 'series'){
    fb.innerHTML = `串联：I = I₁ = I₂ = <b>${fx(I, 2)} A</b>（电流处处相等）；U = U₁ + U₂ = ${fx(U1, 1)} + ${fx(U2, 1)} = ${fx(U, 1)} V（电压按电阻分配，电阻越大分得电压越多）；R = R₁ + R₂ = <b>${fx(Req, 1)} Ω</b>。串联总电阻大于任何一个分电阻。`;
  } else {
    fb.innerHTML = `并联：U = U₁ = U₂ = <b>${fx(U, 1)} V</b>（各支路电压相等）；I = I₁ + I₂ = ${fx(I1, 2)} + ${fx(I2, 2)} = ${fx(I, 2)} A（电流与电阻成反比，电阻小的支路电流大）；1/R = 1/R₁ + 1/R₂ → R = <b>${fx(Req, 1)} Ω</b>。并联总电阻小于任何一个分电阻。`;
  }
}

document.querySelectorAll('.btn[data-mode]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-mode]').forEach(x => x.classList.remove('active'));
  b.classList.add('active');
  mode = b.dataset.mode;
  draw();
}));
[uSl, r1Sl, r2Sl].forEach(s => s.addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => {
  uSl.value = '6'; r1Sl.value = '6'; r2Sl.value = '12';
  mode = 'series';
  document.querySelectorAll('.btn[data-mode]').forEach(x => x.classList.toggle('active', x.dataset.mode === 'series'));
  draw();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 6. 光的反射与折射实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/光的反射与折射实验室.html',
    title='光的反射与折射实验室',
    subject='物理', grade='初中', topic='光现象', difficulty='中', priority='A', cognitive='变换',
    desc='拖动入射光线或滑杆改变入射角，观察反射角等于入射角、折射角随介质变化的规律',
    sub='拖动光线改变入射角，看反射光线和折射光线怎样跟着变化',
    pedagogy='''V1 动态跃迁: 入射角变化→反射角、折射角连续变化，静态图只能给出特例
// PEDAGOGY V2 表征桥接: 光线、角度弧线、角度数值同步更新
// PEDAGOGY V5 操作先于符号: 先拖动光线观察，再由反馈归纳反射定律与折射规律
// PEDAGOGY V6 动作-数学一致: 鼠标/滑杆方向直接对应入射角大小
// PEDAGOGY V7 单一认知动作: 变换（入射角与介质如何控制光线方向）
// PEDAGOGY V8 概念反馈: 揭示"反射角=入射角、光密介质中折射角小于入射角"''',
    mathlink=dict(href='../../数学/初中/三角函数坡度.html', name='三角函数坡度实验室',
                  note='折射定律 sin i / sin r = n，本质是正弦值的比例关系'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">入射角 i</div><div class="stat-val" id="iStat" style="color:var(--blue)">45°</div></div>
    <div class="stat"><div class="stat-lbl">反射角 i′</div><div class="stat-val" id="irStat" style="color:var(--teal)">45°</div></div>
    <div class="stat"><div class="stat-lbl">折射角 r</div><div class="stat-val" id="rStat" style="color:var(--amber)">32.1°</div></div>
    <div class="stat"><div class="stat-lbl">介质折射率 n</div><div class="stat-val" id="nStat" style="color:var(--ink)">1.33</div></div>
  </div>
  <canvas id="cvs" style="cursor:crosshair"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">入射角 i（也可在画布上拖动）</span><span class="ctrl-val" id="iLbl">45°</span></div>
      <input type="range" id="iSl" min="0" max="80" step="1" value="45">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">下方介质折射率 n</span><span class="ctrl-val" id="nLbl">1.33</span></div>
      <input type="range" id="nSl" min="1.0" max="2.0" step="0.01" value="1.33">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">上方为空气（n≈1.00）；n=1.00 时介质与空气相同，光线不发生偏折</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const iSl = document.getElementById('iSl'), nSl = document.getElementById('nSl');
let drag = false;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const iDeg = +iSl.value, n = +nSl.value;
  const i = iDeg * Math.PI / 180;
  const rDeg = Math.asin(Math.min(1, Math.sin(i) / n)) * 180 / Math.PI;
  const r = rDeg * Math.PI / 180;

  const O = {x: W / 2, y: 215};
  // 介质区域
  ctx.fillStyle = 'rgba(42,92,143,0.10)';
  ctx.fillRect(0, O.y, W, H - O.y);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(0, O.y); ctx.lineTo(W, O.y); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('空气 n ≈ 1.00', 14, O.y - 22);
  ctx.textBaseline = 'top';
  ctx.fillText('介质 n = ' + fx(n, 2), 14, O.y + 10);
  // 法线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2; ctx.setLineDash([6, 5]);
  ctx.beginPath(); ctx.moveTo(O.x, 20); ctx.lineTo(O.x, H - 10); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('法线', O.x + 5, 24);

  const L = Math.min(190, H * 0.44);
  const incStart = {x: O.x - L * Math.sin(i), y: O.y - L * Math.cos(i)};
  const refEnd = {x: O.x + L * Math.sin(i), y: O.y - L * Math.cos(i)};
  const refrEnd = {x: O.x + L * Math.sin(r), y: O.y + L * Math.cos(r)};

  // 光线
  arrow(ctx, incStart.x, incStart.y, O.x, O.y, C.blue, 3, 9);
  arrow(ctx, O.x, O.y, refEnd.x, refEnd.y, C.teal, 3, 9);
  arrow(ctx, O.x, O.y, refrEnd.x, refrEnd.y, C.amber, 3, 9);
  // 入射点
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(O.x, O.y, 4, 0, Math.PI * 2); ctx.fill();
  // 标签
  ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blue; ctx.textAlign = 'right'; ctx.fillText('入射光线', incStart.x - 4, incStart.y + 14);
  ctx.fillStyle = C.teal; ctx.textAlign = 'left'; ctx.fillText('反射光线', refEnd.x + 6, refEnd.y + 14);
  ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.fillText('折射光线', refrEnd.x + 6, refrEnd.y + 8);

  // 角度弧
  function arc(angFrom, angTo, radius, color, label){
    ctx.strokeStyle = color; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(O.x, O.y, radius, angFrom, angTo, angFrom > angTo); ctx.stroke();
    const mid = (angFrom + angTo) / 2;
    ctx.fillStyle = color; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(label, O.x + (radius + 14) * Math.cos(mid), O.y + (radius + 14) * Math.sin(mid));
  }
  const up = -Math.PI / 2, down = Math.PI / 2;
  // 入射角：法线向上到入射光线方向（左上）
  const incDir = Math.atan2(-Math.cos(i), -Math.sin(i));
  arc(incDir, up, 52, C.blue, iDeg + '°');
  // 反射角
  const refDir = Math.atan2(-Math.cos(i), Math.sin(i));
  arc(up, refDir, 52, C.teal, iDeg + '°');
  // 折射角
  const refrDir = Math.atan2(Math.cos(r), Math.sin(r));
  arc(down, refrDir, 52, C.amber, fx(rDeg, 1) + '°');

  // 面板
  document.getElementById('iStat').textContent = iDeg + '°';
  document.getElementById('irStat').textContent = iDeg + '°';
  document.getElementById('rStat').textContent = fx(rDeg, 1) + '°';
  document.getElementById('nStat').textContent = fx(n, 2);
  document.getElementById('iLbl').textContent = iDeg + '°';
  document.getElementById('nLbl').textContent = fx(n, 2);

  const fb = document.getElementById('fb');
  if(iDeg === 0){
    fb.innerHTML = `入射角 i = 0°：光<b>垂直</b>射到界面，反射光线沿原路返回，折射光线传播方向不改变，反射角和折射角都是 0°。`;
  } else if(Math.abs(n - 1) < 0.005){
    fb.innerHTML = `入射角 i = ${iDeg}°，反射角 = <b>${iDeg}°</b>（反射角总等于入射角）。下方介质折射率 n = 1.00，与空气相同，所以折射角 r = ${fx(rDeg, 1)}° = 入射角，光线沿直线传播，不发生偏折。`;
  } else {
    fb.innerHTML = `入射角 i = ${iDeg}°，反射角 = <b>${iDeg}°</b>，反射角总等于入射角。光从空气斜射入 n = ${fx(n, 2)} 的介质时，折射角 r = <b>${fx(rDeg, 1)}°</b>，小于入射角——折射光线向法线偏折。n 越大，偏折越明显；满足 sin i / sin r = n。`;
  }
}

iSl.addEventListener('input', draw);
nSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => { iSl.value = '45'; nSl.value = '1.33'; draw(); });

function setFromPointer(e){
  const rect = cvs.getBoundingClientRect();
  const x = e.clientX - rect.left, y = e.clientY - rect.top;
  const W = rect.width;
  const ox = W / 2, oy = 215;
  if(y > oy) return;
  const dx = Math.abs(x - ox), dy = Math.max(1, oy - y);
  let deg = Math.atan2(dx, dy) * 180 / Math.PI;
  deg = Math.max(0, Math.min(80, Math.round(deg)));
  iSl.value = deg;
  draw();
}
cvs.addEventListener('pointerdown', e => { drag = true; cvs.setPointerCapture(e.pointerId); setFromPointer(e); });
cvs.addEventListener('pointermove', e => { if(drag) setFromPointer(e); });
cvs.addEventListener('pointerup', () => { drag = false; });
cvs.addEventListener('pointercancel', () => { drag = false; });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 7. 欧姆定律实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/欧姆定律实验室.html',
    title='欧姆定律实验室',
    subject='物理', grade='初中', topic='欧姆定律', difficulty='中', priority='A', cognitive='变换',
    desc='调节电压与电阻，观察电流表读数与 I-U 图像同步变化，理解 I=U/R 的正比与反比关系',
    sub='改变电压和电阻，看电流表指针和 I-U 图像怎样联动',
    pedagogy='''V1 动态跃迁: 电压/电阻变化→电流与 I-U 直线同步变化
// PEDAGOGY V2 表征桥接: 电路、电流表、I-U 图像、数值四层联动
// PEDAGOGY V5 操作先于符号: 先调滑杆观察图像，再由反馈归纳 I=U/R
// PEDAGOGY V6 动作-数学一致: 电压增大→电流增大→图像上的点沿直线上升
// PEDAGOGY V7 单一认知动作: 变换（U、R 如何控制电流与图像）
// PEDAGOGY V8 概念反馈: 揭示"I 与 U 成正比、与 R 成反比，斜率=1/R"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='I = (1/R)·U 是一次函数 y=kx，斜率 k=1/R'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">电压 U</div><div class="stat-val" id="uStat" style="color:var(--blue)">6.0 V</div></div>
    <div class="stat"><div class="stat-lbl">电阻 R</div><div class="stat-val" id="rStat" style="color:var(--ink)">6 Ω</div></div>
    <div class="stat"><div class="stat-lbl">电流 I = U/R</div><div class="stat-val" id="iStat" style="color:var(--teal)">1.00 A</div></div>
    <div class="stat"><div class="stat-lbl">I-U 图斜率 1/R</div><div class="stat-val" id="kStat" style="color:var(--amber)">0.167 A/V</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">电压 U</span><span class="ctrl-val" id="uLbl">6.0 V</span></div>
      <input type="range" id="uSl" min="0" max="12" step="0.5" value="6">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">电阻 R</span><span class="ctrl-val" id="rLbl">6 Ω</span></div>
      <input type="range" id="rSl" min="2" max="30" step="1" value="6">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">保持 R 不变，I 与 U 成正比；保持 U 不变，I 与 R 成反比</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const uSl = document.getElementById('uSl'), rSl = document.getElementById('rSl');

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const U = +uSl.value, R = +rSl.value, I = U / R;
  const maxI = 6;

  // ── 左侧电路 ──
  const x0 = 26, x1 = W * 0.50, yTop = 120, yBot = 300;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(x0, yTop); ctx.lineTo(x1, yTop); ctx.lineTo(x1, yBot); ctx.lineTo(x0, yBot); ctx.lineTo(x0, yTop); ctx.stroke();
  // 电池
  const by = (yTop + yBot) / 2;
  ctx.fillStyle = C.surface; ctx.fillRect(x0 - 20, by - 26, 40, 52);
  ctx.strokeStyle = C.ink; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(x0 - 13, by - 14); ctx.lineTo(x0 + 13, by - 14); ctx.stroke();
  ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x0 - 6, by + 14); ctx.lineTo(x0 + 6, by + 14); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('U=' + fx(U, 1) + 'V', x0, by + 40);
  // 电阻
  const rx = (x0 + x1) / 2;
  ctx.fillStyle = C.blue; rr(ctx, rx - 38, yTop - 18, 76, 36, 8); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('R=' + R + 'Ω', rx, yTop + 1);
  // 电流表
  const ax = rx, ay = yBot;
  ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(ax, ay, 30, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const ang = -Math.PI * 0.78 + Math.min(1, I / maxI) * Math.PI * 0.56;
  ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(ax, ay + 6); ctx.lineTo(ax + 22 * Math.cos(ang), ay + 6 + 22 * Math.sin(ang)); ctx.stroke();
  ctx.fillStyle = C.teal; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(fx(I, 2) + 'A', ax, ay + 18);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('电流表', ax, ay + 48);
  // 电流方向箭头
  arrow(ctx, x1 - 30, yTop, x1 - 55, yTop, C.teal, 2, 7);

  // ── 右侧 I-U 图像 ──
  const gx0 = W * 0.60, gx1 = W - 18, gy0 = 80, gy1 = H - 42;
  const xToP = uu => gx0 + uu / 12 * (gx1 - gx0);
  const yToP = ii => gy1 - ii / maxI * (gy1 - gy0);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let uu = 0; uu <= 12; uu += 2){ ctx.beginPath(); ctx.moveTo(xToP(uu), gy0); ctx.lineTo(xToP(uu), gy1); ctx.stroke(); }
  for(let ii = 0; ii <= maxI; ii++){ ctx.beginPath(); ctx.moveTo(gx0, yToP(ii)); ctx.lineTo(gx1, yToP(ii)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let uu = 0; uu <= 12; uu += 2) ctx.fillText(String(uu), xToP(uu), gy1 + 4);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let ii = 0; ii <= maxI; ii++) ctx.fillText(String(ii), gx0 - 5, yToP(ii));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('I/A', gx0 - 2, gy0 - 18);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('U/V', gx1, gy1 + 22);
  // I-U 直线
  ctx.save(); ctx.beginPath(); ctx.rect(gx0, gy0, gx1 - gx0, gy1 - gy0); ctx.clip();
  ctx.strokeStyle = C.teal; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(xToP(0), yToP(0)); ctx.lineTo(xToP(12), yToP(12 / R)); ctx.stroke();
  ctx.restore();
  // 当前点
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(xToP(U), yToP(Math.min(I, maxI)), 5, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(xToP(U), gy1); ctx.lineTo(xToP(U), yToP(Math.min(I, maxI))); ctx.lineTo(gx0, yToP(Math.min(I, maxI))); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('I-U 图像（过原点的直线）', gx0, gy0 - 20);

  // 面板
  document.getElementById('uStat').textContent = fx(U, 1) + ' V';
  document.getElementById('rStat').textContent = R + ' Ω';
  document.getElementById('iStat').textContent = fx(I, 2) + ' A';
  document.getElementById('kStat').textContent = fx(1 / R, 3) + ' A/V';
  document.getElementById('uLbl').textContent = fx(U, 1) + ' V';
  document.getElementById('rLbl').textContent = R + ' Ω';
  document.getElementById('fb').innerHTML =
    `U = ${fx(U, 1)} V，R = ${R} Ω → I = U/R = <b>${fx(I, 2)} A</b>。电阻不变时，电流与电压成<b>正比</b>，I-U 图像是过原点的直线，斜率 = 1/R = ${fx(1 / R, 3)} A/V；` +
    `把 R 调大，直线变平缓、电流变小——电压一定时，电流与电阻成<b>反比</b>。`;
}

uSl.addEventListener('input', draw);
rSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => { uSl.value = '6'; rSl.value = '6'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 8. 压强实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/压强实验室.html',
    title='压强实验室',
    subject='物理', grade='初中', topic='压强', difficulty='低', priority='A', cognitive='变换',
    desc='调节压力与受力面积，观察海绵的凹陷程度，理解 p=F/S 及增大、减小压强的方法',
    sub='改变压力和受力面积，看海绵被压下去多深，理解压强表示压力的作用效果',
    pedagogy='''V1 动态跃迁: 压力或受力面积变化→海绵凹陷深度实时变化
// PEDAGOGY V2 表征桥接: 物块、海绵形变、压强数值同步更新
// PEDAGOGY V5 操作先于符号: 先看凹陷深浅，再由反馈归纳 p=F/S
// PEDAGOGY V6 动作-数学一致: 压力越大压得越深，面积越小压得越深
// PEDAGOGY V7 单一认知动作: 变换（F、S 如何控制压强）
// PEDAGOGY V8 概念反馈: 揭示"压强由压力与受力面积共同决定"''',
    mathlink=dict(href='../../数学/初中/反比例函数.html', name='反比例函数',
                  note='压力 F 一定时，压强 p=F/S 与受力面积 S 成反比例'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">压力 F</div><div class="stat-val" id="fStat" style="color:var(--blue)">100 N</div></div>
    <div class="stat"><div class="stat-lbl">受力面积 S</div><div class="stat-val" id="sStat" style="color:var(--ink)">0.10 m²</div></div>
    <div class="stat"><div class="stat-lbl">压强 p = F/S</div><div class="stat-val" id="pStat" style="color:var(--teal)">1000 Pa</div></div>
    <div class="stat"><div class="stat-lbl">作用效果</div><div class="stat-val" id="eStat" style="font-size:14px;color:var(--amber)">凹陷较浅</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">压力 F</span><span class="ctrl-val" id="fLbl">100 N</span></div>
      <input type="range" id="fSl" min="10" max="200" step="5" value="100">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">受力面积 S</span><span class="ctrl-val" id="sLbl">0.10 m²</span></div>
      <input type="range" id="sSl" min="0.01" max="0.5" step="0.01" value="0.10">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">物块静止在水平海绵上，压力大小等于重力大小</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 400;
let ctx;
const fSl = document.getElementById('fSl'), sSl = document.getElementById('sSl');

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const F = +fSl.value, S = +sSl.value, p = F / S;
  const foamTop = 300;
  const bw = 46 + 190 * Math.sqrt(S / 0.5);
  const bh = 68;
  const depth = 5 + 34 * Math.sqrt(Math.min(1, p / 20000));
  const bx = W / 2 - bw / 2;

  // 海绵
  ctx.fillStyle = '#e9d8b4';
  ctx.beginPath();
  ctx.moveTo(30, H - 20);
  ctx.lineTo(30, foamTop);
  ctx.lineTo(bx - 8, foamTop);
  ctx.quadraticCurveTo(bx + 4, foamTop + depth, bx + bw * 0.25, foamTop + depth);
  ctx.lineTo(bx + bw * 0.75, foamTop + depth);
  ctx.quadraticCurveTo(bx + bw - 4, foamTop + depth, bx + bw + 8, foamTop);
  ctx.lineTo(W - 30, foamTop);
  ctx.lineTo(W - 30, H - 20);
  ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#c9b488'; ctx.lineWidth = 1.5; ctx.stroke();
  // 海绵孔洞纹理
  ctx.fillStyle = 'rgba(160,130,70,0.25)';
  for(let i = 0; i < 40; i++){
    const hx = 40 + (i * 37) % (W - 80), hy = foamTop + 18 + (i * 53) % 55;
    if(hx > bx && hx < bx + bw && hy < foamTop + depth + 10) continue;
    ctx.beginPath(); ctx.arc(hx, hy, 1.6, 0, Math.PI * 2); ctx.fill();
  }
  // 原始表面虚线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.setLineDash([5, 4]);
  ctx.beginPath(); ctx.moveTo(30, foamTop); ctx.lineTo(W - 30, foamTop); ctx.stroke();
  ctx.setLineDash([]);

  // 物块（底部压入 depth）
  const topY = foamTop - bh + depth;
  ctx.fillStyle = C.blue;
  rr(ctx, bx, topY, bw, bh, 6); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('S=' + fx(S, 2) + 'm²', W / 2, topY + bh / 2 - 8);
  ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('F=' + F + 'N', W / 2, topY + bh / 2 + 12);

  // 压力箭头
  for(let k = -1; k <= 1; k++){
    const ax = W / 2 + k * Math.min(bw * 0.28, 44);
    arrow(ctx, ax, topY - 44, ax, topY - 8, C.amber, 3, 8);
  }
  ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('压力 F = ' + F + ' N', W / 2, topY - 50);

  // 凹陷深度标注
  ctx.strokeStyle = C.teal; ctx.lineWidth = 1.5;
  const lx = Math.min(W - 36, bx + bw + 22);
  ctx.beginPath(); ctx.moveTo(lx, foamTop); ctx.lineTo(lx, foamTop + depth); ctx.stroke();
  ctx.fillStyle = C.teal; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('凹陷 ' + fx(depth, 0) + 'px', lx + 5, foamTop + depth / 2);

  // 面板
  document.getElementById('fStat').textContent = F + ' N';
  document.getElementById('sStat').textContent = fx(S, 2) + ' m²';
  document.getElementById('pStat').textContent = p >= 1000 ? fx(p / 1000, 1) + ' kPa' : fx(p, 0) + ' Pa';
  document.getElementById('eStat').textContent = p < 800 ? '凹陷较浅' : p < 4000 ? '凹陷明显' : p < 12000 ? '凹陷很深' : '几乎压穿';
  document.getElementById('fLbl').textContent = F + ' N';
  document.getElementById('sLbl').textContent = fx(S, 2) + ' m²';

  const fb = document.getElementById('fb');
  fb.innerHTML = `F = ${F} N，S = ${fx(S, 2)} m² → p = F/S = <b>${fx(p, 0)} Pa</b>。压力越大、受力面积越小，压强越大，海绵凹陷越深——压强就是表示压力作用效果的物理量。`;
  if(p > 2000) fb.innerHTML += ` 生活中减小压强可以减小压力或增大受力面积（如书包宽带、坦克履带）。`;
  else fb.innerHTML += ` 生活中增大压强可以增大压力或减小受力面积（如刀刃磨薄、图钉尖细）。`;
}

fSl.addEventListener('input', draw);
sSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => { fSl.value = '100'; sSl.value = '0.10'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))
