# -*- coding: utf-8 -*-
"""物理 · 高中（补）：万有引力、机械波、静电场、闭合电路、洛伦兹力。"""

TOOLS = []

# ───────────────────────── 1. 万有引力与卫星轨道实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/万有引力与卫星轨道实验室.html',
    title='万有引力与卫星轨道实验室',
    subject='物理', grade='高中', topic='万有引力', difficulty='中', priority='A', cognitive='变换',
    desc='改变卫星轨道半径，观察线速度、周期和向心加速度怎样变化',
    sub='把卫星推高一点：它飞得更快还是更慢？周期变长还是变短？',
    pedagogy='''V1 动态跃迁: 轨道半径变化时 v、T、a 与卫星运动同步变化
// PEDAGOGY V2 表征桥接: 轨道动画、速度/引力箭头与三个读数联动
// PEDAGOGY V6 动作-数学一致: 轨道越高（r 越大）→ 速度箭头越短、周期越长
// PEDAGOGY V7 单一认知动作: 变换（r → v、T、a）
// PEDAGOGY V8 概念反馈: 揭示“高轨低速长周期，r³/T² 为常量”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">轨道半径 r / R地</div><div class="stat-val" id="rS" style="color:var(--blue)">1.5 R</div></div>
    <div class="stat"><div class="stat-lbl">线速度 v</div><div class="stat-val" id="vS">6.45 km/s</div></div>
    <div class="stat"><div class="stat-lbl">周期 T</div><div class="stat-val" id="tS" style="color:var(--teal)">155 min</div></div>
    <div class="stat"><div class="stat-lbl">向心加速度 a</div><div class="stat-val" id="aS" style="color:var(--amber)">4.36 m/s²</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">轨道半径 r（地球半径 R 的倍数）</span><span class="ctrl-val" id="rV">1.5 R</span></div><input type="range" id="rSl" min="1.1" max="6.6" step="0.1" value="1.5"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">快速定位</span><span class="ctrl-val" id="hintV">近地轨道</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn" data-r="1.1">近地卫星</button>
        <button class="btn" data-r="6.6">同步卫星</button>
        <button class="btn" data-r="3.8">月球轨道</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 380;
let ctx, k = 1.5, ang = 0, last = 0;
const R = 42, V0 = 7.91, T0 = 84.3;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const cx = W / 2, cy = H / 2, scale = 26;
  const rr = k * R;
  // 地球
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('地球', cx, cy);
  // 轨道
  ctx.strokeStyle = C.ink3; ctx.setLineDash([5, 5]); ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.arc(cx, cy, rr, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
  // 同步卫星标记
  const syncR = 6.6 * R;
  if(syncR < H / 2 - 10){
    ctx.strokeStyle = C.teal; ctx.globalAlpha = .35; ctx.beginPath(); ctx.arc(cx, cy, syncR, 0, Math.PI * 2); ctx.stroke(); ctx.globalAlpha = 1;
    ctx.fillStyle = C.teal; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('同步轨道 6.6R', cx, cy - syncR - 4);
  }
  // 卫星
  const sx = cx + Math.cos(ang) * rr, sy = cy + Math.sin(ang) * rr;
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(sx, sy, 7, 0, Math.PI * 2); ctx.fill();
  // 速度（切向）与引力（指向地心）
  const tx = -Math.sin(ang), ty = Math.cos(ang);
  const v = V0 / Math.sqrt(k), len = 14 + v * 4;
  arrow(ctx, sx, sy, sx + tx * len, sy + ty * len, C.blue, 2.5, 8);
  arrow(ctx, sx, sy, sx + (cx - sx) / rr * 46, sy + (cy - sy) / rr * 46, C.red, 2, 7);
  ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('v', sx + tx * len + 4, sy + ty * len);
  ctx.fillStyle = C.red; ctx.fillText('F引', sx + (cx - sx) / rr * 50, sy + (cy - sy) / rr * 50);
  // 半径标注
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(sx, sy); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('r = ' + k.toFixed(1) + 'R', (cx + sx) / 2, (cy + sy) / 2 + 4);
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('万有引力提供向心力：GMm/r² = mv²/r = m(2π/T)²r', 20, 16);
}
function update(){
  const v = V0 / Math.sqrt(k), T = T0 * Math.pow(k, 1.5), a = 9.8 / (k * k);
  $('rS').textContent = k.toFixed(1) + ' R';
  $('vS').textContent = v.toFixed(2) + ' km/s';
  $('tS').textContent = T < 120 ? T.toFixed(0) + ' min' : (T / 60).toFixed(1) + ' h';
  $('aS').textContent = a.toFixed(2) + ' m/s²';
  $('rV').textContent = k.toFixed(1) + ' R';
  $('hintV').textContent = k < 1.3 ? '近地轨道' : Math.abs(k - 6.6) < 0.15 ? '同步轨道' : k > 5 ? '高轨道' : '中轨道';
  $('fb').innerHTML = '由 GMm/r² = mv²/r = m(2π/T)²r 得：v = √(GM/r)，T = 2π√(r³/GM)，a = GM/r²。当前 r = <b>' + k.toFixed(1) +
    'R</b> 时，v = <b>' + v.toFixed(2) + ' km/s</b>，T = <b>' + (T < 120 ? T.toFixed(0) + ' min' : (T / 60).toFixed(1) + ' h') + '</b>，a = <b>' + a.toFixed(2) +
    ' m/s²</b>。轨道越高，<b>v 越小、T 越大、a 越小</b>（高轨低速长周期）；同步卫星周期 24 h，轨道半径约 6.6R。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  ang += dt * 0.5 / Math.pow(k, 1.5);
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('rSl', v => { k = v; update(); });
document.querySelectorAll('[data-r]').forEach(b => b.addEventListener('click', () => {
  k = +b.dataset.r; $('rSl').value = k; update();
}));
$('resetBtn').addEventListener('click', () => { k = 1.5; $('rSl').value = 1.5; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/幂函数同屏比较器.html', name='幂函数同屏比较器',
                  note='v ∝ r^(−1/2)、T ∝ r^(3/2)，都是幂函数：指数正负决定随 r 增大而增还是减'),
    explain=dict(
        principle='天体（卫星）做匀速圆周运动的向心力由万有引力提供：GMm/r² = mv²/r = m(2π/T)²r = ma，由此得 v=√(GM/r)、T=2π√(r³/GM)、a=GM/r²。',
        howto='拖动轨道半径滑杆或点“近地卫星/同步卫星/月球轨道”，观察卫星运动快慢、速度箭头长度与 v、T、a 读数。',
        conclusion='r 越大，v 越小、T 越大、a 越小（高轨低速长周期）；近地卫星 v≈7.9 km/s、T≈84 min；同步卫星 T=24 h、r≈6.6R（高度约 3.6×10⁴ km）。',
        pitfall='卫星的“发射速度”与“环绕速度”不同：发射越高需要的能量越多，但进入高轨后环绕速度反而更小；同步卫星只能位于赤道正上方；r 是到地心的距离，不是离地高度。',
    ),
))

# ───────────────────────── 2. 机械波传播实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/机械波传播实验室.html',
    title='机械波传播实验室',
    subject='物理', grade='高中', topic='机械波', difficulty='中', priority='A', cognitive='模拟',
    desc='改变振幅、波长和频率，观察横波传播时质点只在平衡位置上下振动',
    sub='波向右传，质点会跟着向右跑吗？调一调波长和频率，看 v=λf 怎样变',
    pedagogy='''V1 动态跃迁: 波形连续向右传播，质点做简谐运动
// PEDAGOGY V2 表征桥接: 波形曲线、质点振动箭头、λ/f/v 读数同步
// PEDAGOGY V4 信号聚焦: 高亮一个质点（青色）追踪其上下振动
// PEDAGOGY V7 单一认知动作: 模拟（横波的传播）
// PEDAGOGY V8 概念反馈: 揭示“波传播的是振动形式和能量，质点不随波迁移”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">波长 λ</div><div class="stat-val" id="lS" style="color:var(--blue)">2.0 m</div></div>
    <div class="stat"><div class="stat-lbl">频率 f</div><div class="stat-val" id="fS">1.0 Hz</div></div>
    <div class="stat"><div class="stat-lbl">波速 v = λf</div><div class="stat-val" id="vS" style="color:var(--teal)">2.0 m/s</div></div>
    <div class="stat"><div class="stat-lbl">周期 T = 1/f</div><div class="stat-val" id="tS" style="color:var(--amber)">1.00 s</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">振幅 A</span><span class="ctrl-val" id="aV">0.8</span></div><input type="range" id="aSl" min="0.2" max="1.4" step="0.1" value="0.8"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">波长 λ</span><span class="ctrl-val" id="lV">2.0 m</span></div><input type="range" id="lSl" min="0.6" max="4" step="0.2" value="2"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">频率 f</span><span class="ctrl-val" id="fV">1.0 Hz</span></div><input type="range" id="fSl" min="0.3" max="3" step="0.1" value="1"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, A = 0.8, lam = 2, f = 1, phase = 0, last = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const x0 = 36, x1 = W - 30, cy = 170, ampPx = 52;
  const pxPerM = (x1 - x0) / 10; // 画布显示 10 m
  // 平衡位置
  ctx.strokeStyle = C.border; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x0, cy); ctx.lineTo(x1, cy); ctx.stroke();
  // 刻度
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let m = 0; m <= 10; m += 1){
    const x = x0 + m * pxPerM;
    ctx.beginPath(); ctx.strokeStyle = C.border; ctx.moveTo(x, cy - 6); ctx.lineTo(x, cy + 6); ctx.stroke();
    ctx.fillText(m + 'm', x, cy + 76);
  }
  // 波形
  const k = 2 * Math.PI / (lam * pxPerM);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath();
  for(let x = x0; x <= x1; x += 2){
    const y = cy - A * ampPx * Math.sin(k * (x - x0) - phase);
    if(x === x0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
  }
  ctx.stroke();
  // 质点（每个 0.5 m 一个）
  for(let m = 0; m <= 10; m += 0.5){
    const x = x0 + m * pxPerM;
    const y = cy - A * ampPx * Math.sin(k * (x - x0) - phase);
    ctx.fillStyle = C.blue; ctx.globalAlpha = .55;
    ctx.beginPath(); ctx.arc(x, y, 3, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 1;
  }
  // 高亮一个质点（x = 3 m），显示它只在竖直方向振动
  const hx = x0 + 3 * pxPerM, hy = cy - A * ampPx * Math.sin(k * (hx - x0) - phase);
  ctx.strokeStyle = C.teal; ctx.lineWidth = 1.5; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(hx, cy - ampPx - 8); ctx.lineTo(hx, cy + ampPx + 8); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(hx, hy, 6, 0, Math.PI * 2); ctx.fill();
  arrow(ctx, hx, cy, hx, hy, C.teal, 2, 7);
  ctx.fillStyle = C.teal; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('这个质点只上下振动，不向右移动', hx, cy - ampPx - 14);
  // 传播方向
  arrow(ctx, x1 - 120, 46, x1 - 40, 46, C.blue, 2.5, 9);
  ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('波传播方向 →', x1 - 40, 42);
  // 波长标注
  const lpx = lam * pxPerM;
  if(lpx < x1 - x0 - 20){
    ctx.strokeStyle = C.amber; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x0 + 10, cy + 52); ctx.lineTo(x0 + 10 + lpx, cy + 52); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x0 + 10, cy + 46); ctx.lineTo(x0 + 10, cy + 58); ctx.moveTo(x0 + 10 + lpx, cy + 46); ctx.lineTo(x0 + 10 + lpx, cy + 58); ctx.stroke();
    ctx.fillStyle = C.amber; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('λ=' + lam.toFixed(1) + 'm', x0 + 10 + lpx / 2, cy + 48);
  }
}
function update(){
  const v = lam * f, T = 1 / f;
  $('lS').textContent = lam.toFixed(1) + ' m';
  $('fS').textContent = f.toFixed(1) + ' Hz';
  $('vS').textContent = v.toFixed(2) + ' m/s';
  $('tS').textContent = T.toFixed(2) + ' s';
  $('aV').textContent = A.toFixed(1);
  $('lV').textContent = lam.toFixed(1) + ' m';
  $('fV').textContent = f.toFixed(1) + ' Hz';
  $('fb').innerHTML = '横波向右传播时，每个质点只在平衡位置附近<b>上下振动</b>，并不随波向右迁移；波传播的是<b>振动形式和能量</b>。波速 <b>v = λf = ' +
    lam.toFixed(1) + '×' + f.toFixed(1) + ' = ' + v.toFixed(2) + ' m/s</b>，周期 T = 1/f = ' + T.toFixed(2) + ' s。频率由波源决定，波速由介质决定。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  phase += 2 * Math.PI * f * dt;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('aSl', v => { A = v; update(); });
bind('lSl', v => { lam = v; update(); });
bind('fSl', v => { f = v; update(); });
$('resetBtn').addEventListener('click', () => { A = 0.8; lam = 2; f = 1; $('aSl').value = 0.8; $('lSl').value = 2; $('fSl').value = 1; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/三角函数参数变化实验室.html', name='三角函数参数变化实验室',
                  note='波形 y = A·sin(kx − ωt) 就是正弦函数：A 是振幅、k 与 λ 对应、ω 与 f 对应'),
    explain=dict(
        principle='机械波是振动形式在介质中的传播。横波中质点振动方向与传播方向垂直，波形满足 y = A sin[2π(x/λ − ft)]；波速 v = λf = λ/T，由介质决定；频率由波源决定。',
        howto='拖动振幅 A、波长 λ、频率 f 滑杆，观察波形传播、被高亮的质点上下振动，以及 v、T 读数的变化。',
        conclusion='增大 f，波形变密、波速 v=λf 变大（λ 不变时）；增大 λ，波长变长；无论怎样变，质点都不随波迁移，只在自己的平衡位置附近振动。',
        pitfall='质点振动速度与波速是两回事；波从一种介质进入另一种介质时 f 不变、v 与 λ 改变；一个周期内质点路程是 4A，不是 λ。',
    ),
))

# ───────────────────────── 3. 静电场与电场线实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/静电场与电场线实验室.html',
    title='静电场与电场线实验室',
    subject='物理', grade='高中', topic='静电场', difficulty='中', priority='A', cognitive='模拟',
    desc='改变场源电荷与距离，观察电场强度、电势和电场线的变化',
    sub='改变场源电荷的正负与大小，看电场线方向、疏密和试探点的场强怎样变',
    pedagogy='''V1 动态跃迁: 场源电荷或距离变化，电场线、场强箭头实时重绘
// PEDAGOGY V2 表征桥接: 电场线、试探点、E 与 φ 读数同步
// PEDAGOGY V4 信号聚焦: 红色=正电荷、蓝色=负电荷，青色=试探点与场强
// PEDAGOGY V7 单一认知动作: 模拟（点电荷的电场分布）
// PEDAGOGY V8 概念反馈: 揭示“E=kQ/r²，电场线越密场强越大”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">场源电荷 Q</div><div class="stat-val" id="qS" style="color:var(--red)">+4 μC</div></div>
    <div class="stat"><div class="stat-lbl">距离 r</div><div class="stat-val" id="rS" style="color:var(--blue)">1.5 m</div></div>
    <div class="stat"><div class="stat-lbl">电场强度 E</div><div class="stat-val" id="eS" style="color:var(--teal)">16.0 kN/C</div></div>
    <div class="stat"><div class="stat-lbl">电势 φ</div><div class="stat-val" id="pS" style="color:var(--amber)">+24.0 kV</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">场源电荷 Q（μC）</span><span class="ctrl-val" id="qV">+4 μC</span></div><input type="range" id="qSl" min="-8" max="8" step="1" value="4"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">试探点到场源的距离 r</span><span class="ctrl-val" id="rV">1.5 m</span></div><input type="range" id="rSl" min="0.5" max="4" step="0.1" value="1.5"></div>
  </div>
  <div class="btn-row">
    <button class="btn" id="signBtn">⇄ 电荷变号</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 380;
let ctx, Q = 4, r = 1.5;
const kE = 9e3; // k=9e9, Q 以 μC 计 → E = 9e3*Q/r²
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const cx = W / 2, cy = H / 2, scale = 52;
  const pos = Q >= 0;
  // 电场线（径向 12 条）
  const n = 12;
  for(let i = 0; i < n; i++){
    const a = i * 2 * Math.PI / n;
    const r0 = 26, r1 = Math.min(W, H) / 2 - 14;
    ctx.strokeStyle = pos ? 'rgba(184,64,64,.5)' : 'rgba(42,92,143,.5)';
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); ctx.lineTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); ctx.stroke();
    // 箭头（场强方向：正电荷向外、负电荷向内）
    for(const rd of [70, 130, 190]){
      if(rd > r1 - 8) break;
      const ax = cx + Math.cos(a) * rd, ay = cy + Math.sin(a) * rd;
      if(pos) arrow(ctx, ax - Math.cos(a) * 8, ay - Math.sin(a) * 8, ax + Math.cos(a) * 4, ay + Math.sin(a) * 4, pos ? C.red : C.blue, 1.8, 6);
      else arrow(ctx, ax + Math.cos(a) * 8, ay + Math.sin(a) * 8, ax - Math.cos(a) * 4, ay - Math.sin(a) * 4, C.blue, 1.8, 6);
    }
  }
  // 等势面（同心圆）
  ctx.strokeStyle = C.amber; ctx.globalAlpha = .35; ctx.lineWidth = 1;
  for(const rr of [scale, scale * 2, scale * 3]){
    ctx.setLineDash([4, 5]); ctx.beginPath(); ctx.arc(cx, cy, rr, 0, Math.PI * 2); ctx.stroke();
  }
  ctx.setLineDash([]); ctx.globalAlpha = 1;
  // 场源电荷
  ctx.fillStyle = pos ? C.red : C.blue;
  ctx.beginPath(); ctx.arc(cx, cy, 22, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 20px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(pos ? '+' : '−', cx, cy);
  ctx.fillStyle = pos ? C.red : C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('场源电荷 Q=' + (Q > 0 ? '+' : '') + Q + ' μC', cx, cy + 30);
  // 试探点
  const px = cx + r * scale, py = cy;
  ctx.strokeStyle = C.teal; ctx.lineWidth = 1.5; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
  // 场强方向箭头
  const dir = Q === 0 ? 0 : (Q > 0 ? 1 : -1);
  const E = Math.abs(Q) === 0 ? 0 : kE * Math.abs(Q) / (r * r);
  const len = Math.min(70, 16 + E / 500);
  if(dir !== 0) arrow(ctx, px, py, px + dir * len, py, C.teal, 3, 9);
  ctx.fillStyle = C.teal; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('试探点 P（r=' + r.toFixed(1) + 'm）', px + 8, py - 8);
  // 图例
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('红色/蓝色箭头：电场线方向（正电荷向外、负电荷向内）；虚线圆：等势面', 18, 16);
  ctx.fillText('E = kQ/r²，方向沿半径；φ = kQ/r', 18, 36);
}
function update(){
  const E = Q === 0 ? 0 : kE * Math.abs(Q) / (r * r), phi = Q === 0 ? 0 : kE * Q / r;
  $('qS').textContent = (Q > 0 ? '+' : '') + Q + ' μC';
  $('rS').textContent = r.toFixed(1) + ' m';
  $('eS').textContent = E >= 1000 ? (E / 1000).toFixed(1) + ' kN/C' : E.toFixed(0) + ' N/C';
  $('pS').textContent = (phi >= 0 ? '+' : '') + (Math.abs(phi) >= 1000 ? (phi / 1000).toFixed(1) + ' kV' : phi.toFixed(0) + ' V');
  $('qV').textContent = (Q > 0 ? '+' : '') + Q + ' μC';
  $('rV').textContent = r.toFixed(1) + ' m';
  let fb;
  if(Q === 0) fb = '场源电荷为 0，周围没有电场，E=0、φ=0。';
  else fb = '点电荷场强 <b>E = kQ/r²</b>，方向：正电荷<b>背离</b>电荷、负电荷<b>指向</b>电荷；电势 <b>φ = kQ/r</b>。' +
    (Q > 0 ? '正电荷周围电场线向外辐射，离电荷越远 E 越小、φ 越低。' : '负电荷周围电场线向内汇聚，离电荷越远 E 越小、φ 越高（负值绝对值减小）。') +
    ' 电场线越密的地方场强越大，等势面与电场线垂直。';
  $('fb').innerHTML = fb;
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('qSl', v => { Q = v; update(); });
bind('rSl', v => { r = v; update(); });
$('signBtn').addEventListener('click', () => { Q = -Q; $('qSl').value = Q; update(); });
$('resetBtn').addEventListener('click', () => { Q = 4; r = 1.5; $('qSl').value = 4; $('rSl').value = 1.5; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/幂函数同屏比较器.html', name='幂函数同屏比较器',
                  note='E = kQ/r² 是 r 的 −2 次幂函数，φ = kQ/r 是 −1 次幂函数，衰减快慢不同'),
    explain=dict(
        principle='真空中点电荷的电场强度 E = kQ/r²（k=9.0×10⁹ N·m²/C²），方向沿 Q 与 P 的连线：正电荷向外、负电荷向内；电势 φ = kQ/r（取无穷远为 0）。',
        howto='拖动 Q 与 r 滑杆，或点“电荷变号”，观察电场线方向、等势面、试探点场强箭头与 E、φ 读数的变化。',
        conclusion='Q 越大、r 越小，E 越大；r 变为 2 倍，E 变为 1/4；场强方向由电荷正负决定；电场线越密场强越大，沿电场线方向电势降低。',
        pitfall='E 是矢量，比较大小要看绝对值、方向要单独说明；φ 是标量但有正负；E=0 的地方 φ 不一定为 0（如等量异种电荷连线中点）；电场线不是电荷的运动轨迹。',
    ),
))

# ───────────────────────── 4. 闭合电路欧姆定律实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/闭合电路欧姆定律实验室.html',
    title='闭合电路欧姆定律实验室',
    subject='物理', grade='高中', topic='恒定电流', difficulty='中', priority='A', cognitive='变换',
    desc='改变电动势、内阻和外电阻，观察电流、路端电压与输出功率的变化',
    sub='改变外电阻 R，看电流表、电压表和 U-I 图像上的工作点怎样移动',
    pedagogy='''V1 动态跃迁: R 改变时电流、路端电压与工作点沿 U-I 图线移动
// PEDAGOGY V2 表征桥接: 电路电流点、电表读数、U-I 图线同步
// PEDAGOGY V6 动作-数学一致: R 增大→电流减小→路端电压升高
// PEDAGOGY V7 单一认知动作: 变换（R → I、U、P）
// PEDAGOGY V8 概念反馈: 揭示“U = E − Ir，路端电压随电流增大而降低”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">电动势 E</div><div class="stat-val" id="eS" style="color:var(--blue)">12 V</div></div>
    <div class="stat"><div class="stat-lbl">内阻 r</div><div class="stat-val" id="rS">1.0 Ω</div></div>
    <div class="stat"><div class="stat-lbl">外电阻 R</div><div class="stat-val" id="rsS">5.0 Ω</div></div>
    <div class="stat"><div class="stat-lbl">电流 I</div><div class="stat-val" id="iS" style="color:var(--amber)">2.00 A</div></div>
    <div class="stat"><div class="stat-lbl">路端电压 U</div><div class="stat-val" id="uS" style="color:var(--teal)">10.0 V</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">电动势 E</span><span class="ctrl-val" id="eV">12 V</span></div><input type="range" id="eSl" min="6" max="24" step="1" value="12"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">内阻 r</span><span class="ctrl-val" id="rV">1.0 Ω</span></div><input type="range" id="rSl" min="0.5" max="5" step="0.5" value="1"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">外电阻 R</span><span class="ctrl-val" id="rsV">5.0 Ω</span></div><input type="range" id="rsSl" min="1" max="20" step="0.5" value="5"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, E = 12, r = 1, R = 5;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const I = E / (R + r), U = E - I * r;
  // 左：电路图
  const lx = 36, rx = W * 0.48, ty = 70, by = 270;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.strokeRect(lx, ty, rx - lx, by - ty);
  // 电源（E, r）
  ctx.fillStyle = C.blue; ctx.fillRect(lx - 8, 150, 16, 4); ctx.fillRect(lx - 4, 158, 8, 14);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('E=' + E + 'V', lx + 12, 160);
  ctx.fillText('r=' + r.toFixed(1) + 'Ω', lx + 12, 178);
  // 外电阻
  ctx.fillStyle = C.amberL; ctx.strokeStyle = C.amber; ctx.lineWidth = 2;
  rr(ctx, rx - 26, 120, 26, 80, 4); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.amber; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('R=' + R.toFixed(1) + 'Ω', rx - 13, 206);
  // 电流方向箭头
  ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  if(I > 0.01) arrow(ctx, lx + 40, ty, lx + 80, ty, C.blue, 2, 8);
  ctx.fillText('I=' + I.toFixed(2) + 'A', (lx + rx) / 2, ty - 8);
  // 电压表（并在外电阻两端）
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.teal; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.arc(rx - 13, ty + 30, 20, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.teal; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('V', rx - 13, ty + 30);
  // 右：U-I 图
  const gx0 = W * 0.58, gx1 = W - 26, gy0 = 50, gy1 = 280;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('I / A', gx1 - 16, gy1 + 8);
  ctx.save(); ctx.translate(gx0 - 8, gy0 + 30); ctx.rotate(-Math.PI / 2); ctx.textBaseline = 'bottom'; ctx.fillText('U / V', 0, 0); ctx.restore();
  const Imax = E / r;
  const xI = i => gx0 + (gx1 - gx0) * i / Imax;
  const yU = u => gy1 - (gy1 - gy0) * u / E;
  // 网格
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let q = 1; q <= 4; q++){ const yy = gy1 - (gy1 - gy0) * q / 4; ctx.beginPath(); ctx.moveTo(gx0, yy); ctx.lineTo(gx1, yy); ctx.stroke(); }
  // U = E - Ir 图线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(xI(0), yU(E)); ctx.lineTo(xI(Imax), yU(0)); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('U = E − Ir', gx0 + 10, yU(E) - 6);
  // 工作点
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(xI(I), yU(U), 6, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.teal; ctx.setLineDash([4, 4]); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(xI(I), yU(U)); ctx.lineTo(xI(I), gy1); ctx.moveTo(xI(I), yU(U)); ctx.lineTo(gx0, yU(U)); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('(' + I.toFixed(2) + ', ' + U.toFixed(1) + ')', xI(I), yU(U) + 10);
}
function update(){
  const I = E / (R + r), U = E - I * r, P = I * I * R, eta = U / E * 100;
  $('eS').textContent = E + ' V';
  $('rS').textContent = r.toFixed(1) + ' Ω';
  $('rsS').textContent = R.toFixed(1) + ' Ω';
  $('iS').textContent = I.toFixed(2) + ' A';
  $('uS').textContent = U.toFixed(1) + ' V';
  $('eV').textContent = E + ' V';
  $('rV').textContent = r.toFixed(1) + ' Ω';
  $('rsV').textContent = R.toFixed(1) + ' Ω';
  $('fb').innerHTML = '闭合电路欧姆定律：<b>I = E/(R+r) = ' + E + '/' + (R + r).toFixed(1) + ' = ' + I.toFixed(2) +
    ' A</b>；路端电压 <b>U = E − Ir = ' + U.toFixed(1) + ' V</b>。U-I 图线是一条直线，纵截距为 E、斜率绝对值为 r。外电阻 R 增大时 I 减小、U 增大；R = r 时输出功率最大（当前 R=' +
    R.toFixed(1) + 'Ω、r=' + r.toFixed(1) + 'Ω）。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('eSl', v => { E = v; update(); });
bind('rSl', v => { r = v; update(); });
bind('rsSl', v => { R = v; update(); });
$('resetBtn').addEventListener('click', () => { E = 12; r = 1; R = 5; $('eSl').value = 12; $('rSl').value = 1; $('rsSl').value = 5; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='U = E − Ir 是一次函数：纵截距是电动势 E，斜率是 −r'),
    explain=dict(
        principle='闭合电路欧姆定律：I = E/(R+r)，路端电压 U = E − Ir；U-I 图像是一条直线，纵截距为 E、斜率绝对值为内阻 r。外电路输出功率 P = I²R，当 R = r 时输出功率最大。',
        howto='拖动电动势 E、内阻 r、外电阻 R，观察电路中电流箭头、电压表读数与 U-I 图线上工作点的移动。',
        conclusion='R 增大时 I 减小、路端电压 U 增大（趋近 E）；R 减小时 I 增大、U 减小；短路时 R=0，I=E/r 最大、U=0；断路时 I=0、U=E。',
        pitfall='路端电压不等于电动势（只有断路时才相等）；U-I 图线斜率的绝对值是内阻 r，不是 R；电源的效率 η=U/E=R/(R+r)，R=r 时效率只有 50%。',
    ),
))

# ───────────────────────── 5. 磁场与洛伦兹力实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/磁场与洛伦兹力实验室.html',
    title='磁场与洛伦兹力实验室',
    subject='物理', grade='高中', topic='磁场', difficulty='高', priority='A', cognitive='模拟',
    desc='改变速度、磁感应强度和比荷，观察带电粒子在匀强磁场中的圆周运动',
    sub='带电粒子垂直射入匀强磁场，会画出一个怎样的圆？半径和周期由什么决定？',
    pedagogy='''V1 动态跃迁: 粒子沿圆周运动，速度方向不断变化
// PEDAGOGY V2 表征桥接: 粒子轨迹、速度箭头、洛伦兹力箭头与 r、T 读数同步
// PEDAGOGY V4 信号聚焦: 粒子与轨迹（蓝）、洛伦兹力（红）、速度（青）
// PEDAGOGY V7 单一认知动作: 模拟（洛伦兹力提供向心力的圆周运动）
// PEDAGOGY V8 概念反馈: 揭示“r=mv/(qB)、T=2πm/(qB)，周期与速度无关”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">速度 v</div><div class="stat-val" id="vS" style="color:var(--blue)">5.0×10⁶ m/s</div></div>
    <div class="stat"><div class="stat-lbl">磁感应强度 B</div><div class="stat-val" id="bS">1.0 T</div></div>
    <div class="stat"><div class="stat-lbl">比荷 q/m</div><div class="stat-val" id="qmS">1.0×10⁸ C/kg</div></div>
    <div class="stat"><div class="stat-lbl">轨道半径 r</div><div class="stat-val" id="rS" style="color:var(--teal)">5.0 cm</div></div>
    <div class="stat"><div class="stat-lbl">周期 T</div><div class="stat-val" id="tS" style="color:var(--amber)">62.8 ns</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">速度 v（×10⁶ m/s）</span><span class="ctrl-val" id="vV">5.0</span></div><input type="range" id="vSl" min="1" max="10" step="0.5" value="5"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">磁感应强度 B</span><span class="ctrl-val" id="bV">1.0 T</span></div><input type="range" id="bSl" min="0.2" max="2" step="0.1" value="1"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">比荷 q/m（×10⁸ C/kg）</span><span class="ctrl-val" id="qmV">1.0</span></div><input type="range" id="qmSl" min="0.5" max="2" step="0.1" value="1"></div>
    <div class="ctrl" style="justify-content:flex-end"><div class="btn-row"><button class="btn teal" id="signBtn">电荷：正</button><button class="btn" id="resetBtn">↺ 重置</button></div></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, v = 5, B = 1, qm = 1, sign = 1, ang = 0, last = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 磁场区域（× 表示垂直纸面向里）
  ctx.fillStyle = '#f1f5fa'; rr(ctx, 20, 20, W - 40, H - 40, 12); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2;
  for(let x = 44; x < W - 36; x += 46){
    for(let y = 44; y < H - 36; y += 46){
      ctx.beginPath(); ctx.moveTo(x - 4, y - 4); ctx.lineTo(x + 4, y + 4); ctx.moveTo(x + 4, y - 4); ctx.lineTo(x - 4, y + 4); ctx.stroke();
    }
  }
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('匀强磁场 B 垂直纸面向里（×）', 34, 30);
  // 轨道半径（像素）：按 r 缩放
  const rCm = v / (qm * B) * 10; // v in 1e6, qm in 1e8 → r = v*1e6/(qm*1e8*B) = v/(10*qm*B) m = v/(qm*B)*10 cm
  const rPx = Math.max(26, Math.min(120, 16 + rCm * 5.5));
  const cx = W / 2, cy = H / 2 + 12;
  // 轨迹圆
  ctx.strokeStyle = 'rgba(42,92,143,.25)'; ctx.setLineDash([5, 5]); ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.arc(cx, cy, rPx, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
  // 粒子位置（角速度随 sign）
  const px = cx + Math.cos(ang) * rPx, py = cy + Math.sin(ang) * rPx;
  // 速度（切向）
  const tx = -Math.sin(ang) * sign, ty = Math.cos(ang) * sign;
  arrow(ctx, px, py, px + tx * 46, py + ty * 46, C.teal, 3, 9);
  ctx.fillStyle = C.teal; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('v', px + tx * 50, py + ty * 50);
  // 洛伦兹力（指向圆心）
  const fx = (cx - px) / rPx, fy = (cy - py) / rPx;
  arrow(ctx, px, py, px + fx * 40, py + fy * 40, C.red, 2.5, 8);
  ctx.fillStyle = C.red; ctx.fillText('F', px + fx * 44, py + fy * 44);
  // 粒子
  ctx.fillStyle = sign > 0 ? C.red : C.blue;
  ctx.beginPath(); ctx.arc(px, py, 8, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(sign > 0 ? '+' : '−', px, py);
  // 圆心与半径
  ctx.fillStyle = C.ink3; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('r=' + rCm.toFixed(1) + 'cm', (cx + px) / 2, (cy + py) / 2 - 4);
}
function update(){
  const rCm = v / (qm * B) * 10, Tns = 2 * Math.PI / (qm * 1e8 * B) * 1e9;
  $('vS').textContent = v.toFixed(1) + '×10⁶ m/s';
  $('bS').textContent = B.toFixed(1) + ' T';
  $('qmS').textContent = qm.toFixed(1) + '×10⁸ C/kg';
  $('rS').textContent = rCm.toFixed(1) + ' cm';
  $('tS').textContent = Tns.toFixed(1) + ' ns';
  $('vV').textContent = v.toFixed(1);
  $('bV').textContent = B.toFixed(1) + ' T';
  $('qmV').textContent = qm.toFixed(1);
  $('signBtn').textContent = '电荷：' + (sign > 0 ? '正' : '负');
  $('fb').innerHTML = '洛伦兹力 F = qvB 提供向心力：qvB = mv²/r，得 <b>r = mv/(qB) = v/((q/m)B) = ' + rCm.toFixed(1) +
    ' cm</b>，<b>T = 2πm/(qB) = 2π/((q/m)B) = ' + Tns.toFixed(1) + ' ns</b>。半径与速度成正比、与 B 成反比；周期与速度、半径无关；只改变电荷正负，旋转方向相反（左手定则判断）。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  const T = 2 * Math.PI / (qm * B);
  ang += dt * sign * 1.2 / Math.max(0.3, Math.min(2.5, T));
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('vSl', x => { v = x; update(); });
bind('bSl', x => { B = x; update(); });
bind('qmSl', x => { qm = x; update(); });
$('signBtn').addEventListener('click', () => { sign = -sign; update(); });
$('resetBtn').addEventListener('click', () => {
  v = 5; B = 1; qm = 1; sign = 1; $('vSl').value = 5; $('bSl').value = 1; $('qmSl').value = 1; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/单位圆三角函数联动器.html', name='单位圆三角函数联动器',
                  note='圆周运动的坐标 x = r·cosθ、y = r·sinθ 正好用单位圆的三角函数描述'),
    explain=dict(
        principle='带电粒子垂直射入匀强磁场时，洛伦兹力 F = qvB 总与速度垂直、提供向心力：qvB = mv²/r，得轨道半径 r = mv/(qB)，周期 T = 2πm/(qB)。洛伦兹力不做功，速度大小不变。',
        howto='拖动速度 v、磁感应强度 B、比荷 q/m 滑杆，观察粒子轨迹圆的大小、旋转快慢与 r、T 读数；点“电荷”切换正负看旋转方向。',
        conclusion='r 与 v 成正比、与 B 成反比；T 只与 m、q、B 有关，与速度无关；正负电荷旋转方向相反；洛伦兹力方向用左手定则判断（四指指向正电荷运动方向或负电荷反方向）。',
        pitfall='洛伦兹力永远不做功，不能改变速度大小；左手定则用于洛伦兹力/安培力，安培定则用于电流的磁场；只有 v 与 B 垂直时才是完整的圆周运动，平行时不受力做匀速直线运动。',
    ),
))
