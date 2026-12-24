# -*- coding: utf-8 -*-
"""物理 · 高中（补）：交变电流、理想气体、全反射、光电效应、能级与半衰期。"""

TOOLS = []

# ───────────────────────── 1. 交变电流实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/交变电流实验室.html',
    title='交变电流实验室',
    subject='物理', grade='高中', topic='交变电流', difficulty='中', priority='A', cognitive='模拟',
    desc='让线圈在匀强磁场中匀速转动，观察正弦交流电的峰值、有效值和周期',
    sub='线圈每转一圈，电流方向改变两次——看 e-t 图像怎样画出正弦曲线',
    pedagogy='''V1 动态跃迁: 线圈连续转动，感应电动势按正弦规律变化
// PEDAGOGY V2 表征桥接: 线圈位置、e-t 图像、峰值/有效值读数同步
// PEDAGOGY V6 动作-数学一致: ω 增大→转得更快→周期变短、峰值变大
// PEDAGOGY V7 单一认知动作: 模拟（交流电的产生）
// PEDAGOGY V8 概念反馈: 揭示“e=NBSω·sinωt，有效值=峰值/√2”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">匝数 N</div><div class="stat-val" id="nS" style="color:var(--blue)">100</div></div>
    <div class="stat"><div class="stat-lbl">磁感应强度 B</div><div class="stat-val" id="bS">0.50 T</div></div>
    <div class="stat"><div class="stat-lbl">角速度 ω</div><div class="stat-val" id="wS">100 rad/s</div></div>
    <div class="stat"><div class="stat-lbl">峰值 Em = NBSω</div><div class="stat-val" id="emS" style="color:var(--red)">250 V</div></div>
    <div class="stat"><div class="stat-lbl">有效值 E = Em/√2</div><div class="stat-val" id="eS" style="color:var(--teal)">176.8 V</div></div>
    <div class="stat"><div class="stat-lbl">周期 T = 2π/ω</div><div class="stat-val" id="tS" style="color:var(--amber)">62.8 ms</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">匝数 N</span><span class="ctrl-val" id="nV">100</span></div><input type="range" id="nSl" min="20" max="200" step="10" value="100"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">磁感应强度 B</span><span class="ctrl-val" id="bV">0.50 T</span></div><input type="range" id="bSl" min="0.2" max="1" step="0.05" value="0.5"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">角速度 ω</span><span class="ctrl-val" id="wV">100 rad/s</span></div><input type="range" id="wSl" min="50" max="300" step="10" value="100"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, N = 100, B = 0.5, w = 100, theta = 0, last = 0;
const S = 0.05;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 左：磁场与线圈
  const cx = W * 0.24, cy = H / 2, mw = Math.min(210, W * 0.4), mh = 150;
  ctx.fillStyle = '#f1f5fa'; rr(ctx, 24, cy - mh / 2 - 16, mw, mh + 32, 12); ctx.fill();
  // 磁感线（N→S 水平向右）
  ctx.strokeStyle = 'rgba(42,92,143,.45)'; ctx.lineWidth = 1.5;
  for(let k = -1; k <= 1; k++){
    const yy = cy + k * 46;
    arrow(ctx, 44, yy, 24 + mw - 20, yy, 'rgba(42,92,143,.5)', 1.5, 7);
  }
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('N', 34, cy - mh / 2 - 2);
  ctx.textAlign = 'right'; ctx.fillText('S', 24 + mw - 10, cy - mh / 2 - 2);
  // 线圈（旋转的矩形）
  const coilW = 120, coilH = 42;
  ctx.save(); ctx.translate(cx + 10, cy); ctx.rotate(theta);
  ctx.strokeStyle = C.amber; ctx.lineWidth = 3;
  ctx.strokeRect(-coilW / 2, -coilH / 2, coilW, coilH);
  ctx.fillStyle = 'rgba(133,79,11,.12)'; ctx.fillRect(-coilW / 2, -coilH / 2, coilW, coilH);
  ctx.fillStyle = C.amber; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('线圈 S=0.05m²', 0, 0);
  ctx.restore();
  // 右：e-t 图像
  const L = W * 0.46, R = W - 22, Tp = 54, Bp = 296;
  const mid = (Tp + Bp) / 2;
  const Em = N * B * S * w;
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let q = -2; q <= 2; q++){
    const yy = mid - q * (Bp - Tp) / 4 * 0.9;
    ctx.beginPath(); ctx.moveTo(L, yy); ctx.lineTo(R, yy); ctx.stroke();
  }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, Bp); ctx.lineTo(R, Bp); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(L, mid); ctx.lineTo(R, mid); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('e / V（从中性面开始计时）', L, 24);
  // 显示 2 个周期
  const T = 2 * Math.PI / w;
  const totalT = 2 * T;
  const x = tt => L + (R - L) * tt / totalT;
  const y = ee => mid - (Bp - Tp) / 2 * 0.9 * ee / Em;
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath();
  for(let i = 0; i <= 300; i++){
    const tt = totalT * i / 300, ee = Em * Math.sin(w * tt);
    if(i === 0) ctx.moveTo(x(tt), y(ee)); else ctx.lineTo(x(tt), y(ee));
  }
  ctx.stroke();
  // 峰值/有效值虚线
  ctx.strokeStyle = C.red; ctx.setLineDash([4, 4]); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(L, y(Em)); ctx.lineTo(R, y(Em)); ctx.moveTo(L, y(-Em)); ctx.lineTo(R, y(-Em)); ctx.stroke();
  ctx.strokeStyle = C.teal; ctx.beginPath(); ctx.moveTo(L, y(Em / Math.SQRT2)); ctx.lineTo(R, y(Em / Math.SQRT2)); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.red; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('Em=' + Em.toFixed(0) + 'V', R, y(Em) - 3);
  ctx.fillStyle = C.teal; ctx.textBaseline = 'top'; ctx.fillText('E=' + (Em / Math.SQRT2).toFixed(0) + 'V', R, y(Em / Math.SQRT2) + 2);
  // 当前时刻点（取一个周期内的位置）
  const cur = theta % totalT;
  ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(x(cur), y(Em * Math.sin(theta)), 5, 0, Math.PI * 2); ctx.fill();
}
function update(){
  const Em = N * B * S * w, E = Em / Math.SQRT2, T = 2 * Math.PI / w;
  $('nS').textContent = N;
  $('bS').textContent = B.toFixed(2) + ' T';
  $('wS').textContent = w + ' rad/s';
  $('emS').textContent = Em.toFixed(0) + ' V';
  $('eS').textContent = E.toFixed(1) + ' V';
  $('tS').textContent = (T * 1000).toFixed(1) + ' ms';
  $('nV').textContent = N;
  $('bV').textContent = B.toFixed(2) + ' T';
  $('wV').textContent = w + ' rad/s';
  $('fb').innerHTML = '线圈在匀强磁场中匀速转动产生正弦交流电：<b>e = NBSω·sinωt</b>，峰值 <b>Em = NBSω = ' + Em.toFixed(0) +
    ' V</b>，有效值 <b>E = Em/√2 = ' + E.toFixed(1) + ' V</b>，周期 T = 2π/ω = ' + (T * 1000).toFixed(1) +
    ' ms。线圈每转一圈，电流方向改变两次；从中性面开始计时是正弦，从线圈平面平行磁场开始计时是余弦。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  theta += w * dt * 0.25;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('nSl', v => { N = v; update(); });
bind('bSl', v => { B = v; update(); });
bind('wSl', v => { w = v; update(); });
$('resetBtn').addEventListener('click', () => {
  N = 100; B = 0.5; w = 100; $('nSl').value = 100; $('bSl').value = 0.5; $('wSl').value = 100; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/三角函数参数变化实验室.html', name='三角函数参数变化实验室',
                  note='e = Em·sinωt 是正弦函数：Em 是振幅、ω 决定周期 T=2π/ω'),
    explain=dict(
        principle='矩形线圈在匀强磁场中绕垂直于磁场的轴匀速转动，产生正弦交变电动势 e = NBSω·sinωt（从中性面开始计时）。峰值 Em = NBSω，有效值 E = Em/√2，周期 T = 2π/ω，频率 f = 1/T = ω/(2π)。',
        howto='拖动匝数 N、磁感应强度 B、角速度 ω 滑杆，观察线圈转动与 e-t 正弦曲线、峰值/有效值虚线、周期读数的变化。',
        conclusion='N、B、ω 增大，峰值 Em 都增大（ω 增大同时周期变短、频率变高）；有效值总是峰值的 1/√2≈0.707 倍；线圈每转一圈电流方向改变两次。',
        pitfall='有效值用于计算热量、电功率和交流电表读数，峰值用于判断电容器耐压；线圈位于中性面时磁通量最大但感应电动势为 0；不要混淆“角速度 ω”与“频率 f”（ω=2πf）。',
    ),
))

# ───────────────────────── 2. 理想气体状态方程实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/理想气体状态方程实验室.html',
    title='理想气体状态方程实验室',
    subject='物理', grade='高中', topic='热力学', difficulty='中', priority='A', cognitive='变换',
    desc='改变温度和体积，观察一定质量理想气体的压强与 pV/T 的关系',
    sub='一定质量的气体，温度、体积、压强之间有什么关系？pV/T 会不会变？',
    pedagogy='''V1 动态跃迁: 温度、体积改变时活塞位置与分子运动实时变化
// PEDAGOGY V2 表征桥接: 活塞高度、分子运动快慢、p/V/T 读数同步
// PEDAGOGY V6 动作-数学一致: 升温分子运动加剧→压强增大；压缩体积→压强增大
// PEDAGOGY V7 单一认知动作: 变换（T、V → p）
// PEDAGOGY V8 概念反馈: 揭示“pV/T = 常量（nR）”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tS" style="color:var(--red)">300 K</div></div>
    <div class="stat"><div class="stat-lbl">体积 V</div><div class="stat-val" id="vS" style="color:var(--blue)">10.0 L</div></div>
    <div class="stat"><div class="stat-lbl">压强 p = nRT/V</div><div class="stat-val" id="pS" style="color:var(--teal)">249 kPa</div></div>
    <div class="stat"><div class="stat-lbl">pV / T</div><div class="stat-val" id="cS" style="color:var(--amber)">8.31 J/K</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">温度 T</span><span class="ctrl-val" id="tV">300 K</span></div><input type="range" id="tSl" min="200" max="600" step="10" value="300"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">体积 V</span><span class="ctrl-val" id="vV">10.0 L</span></div><input type="range" id="vSl" min="5" max="30" step="1" value="10"></div>
  </div>
  <div class="btn-row">
    <button class="btn teal" id="isoTBtn">等温压缩（T 不变）</button>
    <button class="btn" id="isoVBtn">等容升温（V 不变）</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, T = 300, V = 10, last = 0, t0 = 0;
const n = 1, Rg = 8.31;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const p = n * Rg * T / (V / 1000); // Pa
  // 气缸
  const cx = W * 0.5, cw = 170, ctop = 60, cbot = 280;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(cx - cw / 2, ctop); ctx.lineTo(cx - cw / 2, cbot); ctx.lineTo(cx + cw / 2, cbot); ctx.lineTo(cx + cw / 2, ctop); ctx.stroke();
  // 活塞位置（体积 5~30 L 对应高度 40~190）
  const gasH = 40 + (V - 5) / 25 * 150;
  const pistonY = cbot - gasH;
  ctx.fillStyle = 'rgba(42,92,143,.12)'; ctx.fillRect(cx - cw / 2 + 3, pistonY, cw - 6, gasH - 2);
  // 气体分子（速度随温度）
  const t = performance.now() / 1000;
  const cnt = 26;
  for(let i = 0; i < cnt; i++){
    const seed = i * 97.13;
    const speed = 0.4 + T / 500;
    const xx = cx - cw / 2 + 14 + ((seed * 13.7 + t * 90 * speed * (0.5 + (i % 5) * 0.2)) % (cw - 28));
    const yy = pistonY + 12 + ((seed * 7.3 + t * 70 * speed * (0.5 + (i % 3) * 0.3)) % Math.max(10, gasH - 24));
    ctx.fillStyle = i % 2 ? C.blue : C.teal; ctx.globalAlpha = .8;
    ctx.beginPath(); ctx.arc(xx, yy, 4, 0, Math.PI * 2); ctx.fill();
  }
  ctx.globalAlpha = 1;
  // 活塞
  ctx.fillStyle = C.ink2; rr(ctx, cx - cw / 2 - 8, pistonY - 12, cw + 16, 14, 4); ctx.fill();
  // 弹簧/拉杆
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(cx, pistonY - 12); ctx.lineTo(cx, ctop - 18); ctx.stroke();
  // 右侧压强表
  const gx = W * 0.78, gy = 130;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(gx, gy, 42, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const a = -Math.PI * 0.75 + Math.min(1, p / 1.5e6) * Math.PI * 1.5;
  ctx.strokeStyle = C.red; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + Math.cos(a) * 30, gy + Math.sin(a) * 30); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('压强表', gx, gy + 48);
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textBaseline = 'middle';
  ctx.fillText((p / 1000).toFixed(0) + ' kPa', gx, gy);
  // 左侧文字
  ctx.fillStyle = C.ink2; ctx.font = "12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('pV/T = ' + (p * (V / 1000) / T).toFixed(2) + ' J/K', 22, 70);
  ctx.fillText('V = ' + V.toFixed(0) + ' L', 22, 94);
  ctx.fillText('T = ' + T.toFixed(0) + ' K', 22, 118);
  ctx.fillText('分子运动：T 越高越剧烈', 22, 270);
}
function update(){
  const p = n * Rg * T / (V / 1000);
  $('tS').textContent = T + ' K';
  $('vS').textContent = V.toFixed(1) + ' L';
  $('pS').textContent = (p / 1000).toFixed(0) + ' kPa';
  $('cS').textContent = (p * (V / 1000) / T).toFixed(2) + ' J/K';
  $('tV').textContent = T + ' K';
  $('vV').textContent = V.toFixed(1) + ' L';
  $('fb').innerHTML = '一定质量的理想气体满足 <b>pV/T = 常量（nR）</b>，当前 pV/T = <b>' + (p * (V / 1000) / T).toFixed(2) +
    ' J/K</b>，压强 <b>p = nRT/V = ' + (p / 1000).toFixed(0) + ' kPa</b>。等温压缩（T 不变）：V 减小 p 增大，pV 不变；等容升温（V 不变）：T 升高 p 增大，p/T 不变；等压膨胀：V/T 不变。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('tSl', v => { T = v; update(); });
bind('vSl', v => { V = v; update(); });
$('isoTBtn').addEventListener('click', () => {
  // 等温：V 减小到 6 L
  V = 6; $('vSl').value = V; update();
});
$('isoVBtn').addEventListener('click', () => {
  // 等容：T 升到 500 K
  T = 500; $('tSl').value = T; update();
});
$('resetBtn').addEventListener('click', () => {
  T = 300; V = 10; $('tSl').value = 300; $('vSl').value = 10; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/反比例函数.html', name='反比例函数',
                  note='等温过程 pV = 常量，p 与 V 成反比例，p-V 图像是双曲线'),
    explain=dict(
        principle='一定质量的理想气体状态方程：pV/T = 常量（或 pV = nRT，R=8.31 J/(mol·K)）。等温时 pV 不变（p 与 V 反比）；等容时 p/T 不变；等压时 V/T 不变。',
        howto='拖动温度 T 与体积 V 滑杆，或点“等温压缩”“等容升温”，观察活塞位置、分子运动快慢、压强表与 pV/T 读数。',
        conclusion='无论 T、V 怎样变，pV/T 始终约为 8.31 J/K（1 mol 气体）；T 升高或 V 减小，压强 p 增大；p-V 图上等温线是双曲线。',
        pitfall='温度必须用热力学温度（K），不能直接用摄氏度；pV/T 常量只对“一定质量”的气体成立；气体压强是大量分子频繁碰撞器壁产生的，单个分子的运动不能代表压强。',
    ),
))

# ───────────────────────── 3. 全反射与临界角实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/全反射与临界角实验室.html',
    title='全反射与临界角实验室',
    subject='物理', grade='高中', topic='光学', difficulty='中', priority='A', cognitive='变换',
    desc='改变介质折射率与入射角，观察折射光消失、发生全反射的临界条件',
    sub='光从水中射向空气，入射角越来越大，折射光什么时候会“消失”？',
    pedagogy='''V1 动态跃迁: 入射角增大，折射角增大直至消失，只剩反射光
// PEDAGOGY V2 表征桥接: 光线路径、角度标注、临界角读数同步
// PEDAGOGY V4 信号聚焦: 入射/反射（蓝）、折射（青绿），全反射时折射光消失
// PEDAGOGY V6 动作-数学一致: 入射角增大→折射角更快增大→先达到 90°
// PEDAGOGY V7 单一认知动作: 变换（入射角 → 折射/全反射）
// PEDAGOGY V8 概念反馈: 揭示“sinC = 1/n，光从光密射向光疏且 i≥C 时全反射”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">介质折射率 n</div><div class="stat-val" id="nS" style="color:var(--blue)">1.33（水）</div></div>
    <div class="stat"><div class="stat-lbl">入射角 i</div><div class="stat-val" id="iS">30°</div></div>
    <div class="stat"><div class="stat-lbl">折射角 r</div><div class="stat-val" id="rS" style="color:var(--teal)">41.7°</div></div>
    <div class="stat"><div class="stat-lbl">临界角 C = arcsin(1/n)</div><div class="stat-val" id="cS" style="color:var(--amber)">48.8°</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="stS">折射 + 反射</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">介质折射率 n</span><span class="ctrl-val" id="nV">1.33</span></div><input type="range" id="nSl" min="1.1" max="2" step="0.01" value="1.33"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">入射角 i</span><span class="ctrl-val" id="iV">30°</span></div><input type="range" id="iSl" min="0" max="89" step="1" value="30"></div>
  </div>
  <div class="btn-row">
    <button class="btn" data-n="1.33">水 1.33</button>
    <button class="btn" data-n="1.50">玻璃 1.50</button>
    <button class="btn" data-n="2.42">钻石 2.42</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, n = 1.33, inc = 30;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const ox = W / 2, oy = H / 2 + 20;
  // 上半：空气；下半：介质
  ctx.fillStyle = '#f4f8fc'; ctx.fillRect(0, 0, W, oy);
  ctx.fillStyle = 'rgba(42,92,143,.14)'; ctx.fillRect(0, oy, W, H - oy);
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, oy); ctx.lineTo(W, oy); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('空气 n=1', 16, oy - 8);
  ctx.textBaseline = 'top'; ctx.fillText('介质 n=' + n.toFixed(2), 16, oy + 8);
  // 法线
  ctx.strokeStyle = C.ink3; ctx.setLineDash([5, 5]); ctx.lineWidth = 1.2;
  ctx.beginPath(); ctx.moveTo(ox, 30); ctx.lineTo(ox, H - 20); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('法线', ox, 18);
  const rad = d => d * Math.PI / 180;
  const sinr = n * Math.sin(rad(inc));
  const tir = sinr >= 1;
  const rdeg = tir ? null : Math.asin(sinr) * 180 / Math.PI;
  const Cdeg = Math.asin(1 / n) * 180 / Math.PI;
  // 入射光（从左下射向 O）
  const len = 190;
  const ix = ox - Math.sin(rad(inc)) * len, iy = oy + Math.cos(rad(inc)) * len;
  arrow(ctx, ix, iy, ox, oy, C.blue, 3, 9);
  ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('入射光 i=' + inc + '°', ix - 10, iy + 14);
  // 反射光（从 O 向右下）
  const rx = ox + Math.sin(rad(inc)) * len, ry = oy + Math.cos(rad(inc)) * len;
  arrow(ctx, ox, oy, rx, ry, C.blue, 2.5, 9);
  ctx.fillStyle = C.blue; ctx.fillText('反射光', rx + 16, ry - 6);
  // 折射光（从 O 向右上）
  if(!tir){
    const tx = ox + Math.sin(rad(rdeg)) * len, ty = oy - Math.cos(rad(rdeg)) * len;
    arrow(ctx, ox, oy, tx, ty, C.teal, 3, 9);
    ctx.fillStyle = C.teal; ctx.fillText('折射光 r=' + rdeg.toFixed(1) + '°', tx + 6, ty - 10);
  } else {
    ctx.fillStyle = C.red; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('发生全反射：没有折射光', ox, 74);
  }
  // 角度弧
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2;
  ctx.beginPath(); ctx.arc(ox, oy, 54, Math.PI / 2, Math.PI / 2 + rad(inc)); ctx.stroke();
  if(!tir){ ctx.strokeStyle = C.teal; ctx.beginPath(); ctx.arc(ox, oy, 54, -Math.PI / 2, -Math.PI / 2 + rad(rdeg)); ctx.stroke(); }
  // 临界角提示
  ctx.fillStyle = C.amber; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('临界角 C = ' + Cdeg.toFixed(1) + '°（i ≥ C 时全反射）', 16, 16);
}
function update(){
  const Cdeg = Math.asin(1 / n) * 180 / Math.PI;
  const sinr = n * Math.sin(inc * Math.PI / 180);
  const tir = sinr >= 1;
  const rdeg = tir ? null : Math.asin(sinr) * 180 / Math.PI;
  $('nS').textContent = n.toFixed(2);
  $('iS').textContent = inc + '°';
  $('rS').textContent = tir ? '—' : rdeg.toFixed(1) + '°';
  $('cS').textContent = Cdeg.toFixed(1) + '°';
  $('stS').textContent = tir ? '全反射' : '折射 + 反射';
  $('stS').style.color = tir ? 'var(--red)' : 'var(--teal)';
  $('nV').textContent = n.toFixed(2);
  $('iV').textContent = inc + '°';
  $('fb').innerHTML = '光从介质（光密）射向空气（光疏）：<b>sin r = n·sin i</b>，所以折射角 r 大于入射角 i。临界角满足 <b>sin C = 1/n = ' +
    (1 / n).toFixed(3) + '，C = ' + Cdeg.toFixed(1) + '°</b>。' +
    (tir ? ' 当前 i=' + inc + '° ≥ C，折射光消失，只剩反射光——<b>发生全反射</b>。' : ' 当前 i=' + inc + '° < C，既有折射光又有反射光，折射角 r=' + rdeg.toFixed(1) + '°。') +
    ' 全反射条件：①光从光密介质射向光疏介质；②入射角≥临界角。n 越大，临界角越小，越容易全反射。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('nSl', v => { n = v; update(); });
bind('iSl', v => { inc = v; update(); });
document.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => {
  n = +b.dataset.n; $('nSl').value = n; update();
}));
$('resetBtn').addEventListener('click', () => {
  n = 1.33; inc = 30; $('nSl').value = 1.33; $('iSl').value = 30; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/三角函数坡度实验室.html', name='三角函数坡度实验室',
                  note='折射定律 sin i / sin r = n 与临界角 sinC = 1/n，核心都是正弦值的比'),
    explain=dict(
        principle='光从光密介质射入光疏介质时，折射角大于入射角；入射角增大到某一角度 C 时折射角达到 90°，再增大就没有折射光，只剩反射光，这种现象叫全反射。临界角满足 sinC = 1/n。',
        howto='拖动入射角 i 与折射率 n 滑杆，观察折射光线的偏折与消失；点“水/玻璃/钻石”看临界角变化。',
        conclusion='全反射条件：①光从光密介质射向光疏介质；②入射角 i ≥ 临界角 C。n 越大，临界角越小（水 48.8°、玻璃 41.8°、钻石约 24.4°），越容易发生全反射。',
        pitfall='光从空气射入介质时不会发生全反射；临界角是“折射角等于 90°”时的入射角；全反射时光线全部返回原介质，反射角仍等于入射角；光纤通信、钻石闪光、水中气泡发亮都是全反射的应用。',
    ),
))

# ───────────────────────── 4. 光电效应实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/光电效应实验室.html',
    title='光电效应实验室',
    subject='物理', grade='高中', topic='近代物理', difficulty='高', priority='A', cognitive='变换',
    desc='改变入射光频率、光强和材料，观察光电子能否逸出及最大初动能的变化',
    sub='频率不够高，光再强也打不出电子？看 Ek-ν 图像怎样验证光电效应方程',
    pedagogy='''V1 动态跃迁: 频率变化时电子逸出与速度实时变化
// PEDAGOGY V2 表征桥接: 光电子、Ek-ν 图线、逸出功与频率读数同步
// PEDAGOGY V4 信号聚焦: 蓝=入射光、红=光电子、青绿=Ek-ν 图线
// PEDAGOGY V6 动作-数学一致: 频率升高→电子动能增大；光强只改变电子数目
// PEDAGOGY V7 单一认知动作: 变换（ν → Ek）
// PEDAGOGY V8 概念反馈: 揭示“Ek = hν − W₀，斜率是普朗克常量 h”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">材料 / 逸出功 W₀</div><div class="stat-val" id="wS" style="color:var(--blue)">钠 2.29 eV</div></div>
    <div class="stat"><div class="stat-lbl">入射光频率 ν</div><div class="stat-val" id="nS">6.0×10¹⁴ Hz</div></div>
    <div class="stat"><div class="stat-lbl">光子能量 hν</div><div class="stat-val" id="hS">2.48 eV</div></div>
    <div class="stat"><div class="stat-lbl">最大初动能 Ek</div><div class="stat-val" id="eS" style="color:var(--teal)">0.19 eV</div></div>
    <div class="stat"><div class="stat-lbl">光电子</div><div class="stat-val" id="stS" style="color:var(--teal)">有</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">入射光频率 ν（×10¹⁴ Hz）</span><span class="ctrl-val" id="nV">6.0</span></div><input type="range" id="nSl" min="3" max="15" step="0.1" value="6"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">光强（相对值）</span><span class="ctrl-val" id="iV">5</span></div><input type="range" id="iSl" min="1" max="10" step="1" value="5"></div>
  </div>
  <div class="btn-row">
    <button class="btn active" data-m="钠" data-w="2.29">钠 2.29 eV</button>
    <button class="btn" data-m="锌" data-w="3.34">锌 3.34 eV</button>
    <button class="btn" data-m="铜" data-w="4.65">铜 4.65 eV</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 350;
let ctx, mat = '钠', W0 = 2.29, nu = 6, inten = 5, last = 0, tAnim = 0;
const h = 4.1357; // eV / (10^14 Hz)
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const E = h * nu, Ek = Math.max(0, E - W0);
  // 左：金属板与光电子
  const px = W * 0.22, py = 110, pw = 26, ph = 160;
  ctx.fillStyle = '#d9d4c8'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, px, py, pw, ph, 4); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(mat + '板', px + pw / 2, py + ph + 8);
  // 入射光（蓝色波浪线从左射向金属板）
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
  for(let k = 0; k < inten; k++){
    const yy = py + 16 + k * 14;
    ctx.beginPath();
    for(let x = 20; x <= px - 6; x += 2){
      const y = yy + Math.sin((x + tAnim * 60) * 0.25) * 3;
      if(x === 20) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }
  ctx.fillStyle = C.blue; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('入射光（光强=' + inten + '）', 20, 78);
  // 光电子（数量随光强，速度随 Ek）
  const nEl = Ek > 0 ? Math.min(10, 2 + inten) : 0;
  for(let i = 0; i < nEl; i++){
    const phase = ((tAnim * (0.4 + Math.sqrt(Ek) * 0.35) + i * 0.37) % 1);
    const ex = px + pw + 8 + phase * (W * 0.22);
    const ey = py + 20 + (i * 37) % (ph - 30) - phase * 20;
    ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(ex, ey, 4, 0, Math.PI * 2); ctx.fill();
  }
  if(Ek > 0){
    ctx.fillStyle = C.red; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('光电子最大初动能 ' + Ek.toFixed(2) + ' eV', px + pw + 14, py + ph + 8);
  } else {
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('频率低于截止频率，没有光电子逸出', px + pw + 14, py + ph + 8);
  }
  // 右：Ek-ν 图像
  const L = W * 0.5, R = W - 26, Tp = 46, B = 290;
  const nuMax = 15, EkMax = 5;
  const x = v => L + (R - L) * v / nuMax;
  const y = e => B - (B - Tp) * Math.max(0, Math.min(EkMax, e)) / EkMax;
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let q = 0; q <= 5; q++){ ctx.beginPath(); ctx.moveTo(L, y(q)); ctx.lineTo(R, y(q)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('ν / 10¹⁴ Hz', R - 30, B + 8);
  ctx.save(); ctx.translate(L - 8, Tp + 40); ctx.rotate(-Math.PI / 2); ctx.textBaseline = 'bottom'; ctx.fillText('Ek / eV', 0, 0); ctx.restore();
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.ink2; ctx.font = "10px 'JetBrains Mono',monospace";
  for(let q = 0; q <= 5; q++) ctx.fillText(q + '', L - 4, y(q));
  ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let q = 0; q <= 15; q += 3) ctx.fillText(q + '', x(q), B + 4);
  // 截止频率与直线
  const nu0 = W0 / h;
  ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5; ctx.beginPath();
  ctx.moveTo(x(nu0), y(0)); ctx.lineTo(x(nuMax), y(h * nuMax - W0)); ctx.stroke();
  ctx.strokeStyle = C.ink3; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(x(nu0), y(0)); ctx.lineTo(x(nu0), Tp); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.amber; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('ν₀=' + nu0.toFixed(1), x(nu0), B - 6);
  // 当前点
  ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(x(nu), y(Ek), 6, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.red; ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(x(nu), y(Ek)); ctx.lineTo(x(nu), B); ctx.moveTo(x(nu), y(Ek)); ctx.lineTo(L, y(Ek)); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('斜率 = h = 4.14×10⁻¹⁵ eV·s', L + 10, Tp + 14);
}
function update(){
  const E = h * nu, Ek = Math.max(0, E - W0), nu0 = W0 / h;
  $('wS').textContent = mat + ' ' + W0.toFixed(2) + ' eV';
  $('nS').textContent = nu.toFixed(1) + '×10¹⁴ Hz';
  $('hS').textContent = E.toFixed(2) + ' eV';
  $('eS').textContent = Ek.toFixed(2) + ' eV';
  $('stS').textContent = Ek > 0 ? '有' : '无';
  $('stS').style.color = Ek > 0 ? 'var(--teal)' : 'var(--red)';
  $('nV').textContent = nu.toFixed(1);
  $('iV').textContent = inten;
  $('fb').innerHTML = '爱因斯坦光电效应方程：<b>Ek = hν − W₀</b>，截止频率 <b>ν₀ = W₀/h = ' + nu0.toFixed(1) + '×10¹⁴ Hz</b>。' +
    (Ek > 0 ? ' 当前 hν = ' + E.toFixed(2) + ' eV > W₀ = ' + W0.toFixed(2) + ' eV，有光电子逸出，最大初动能 <b>' + Ek.toFixed(2) + ' eV</b>。' : ' 当前 hν = ' + E.toFixed(2) + ' eV ≤ W₀，无论光多强都没有光电子逸出。') +
    ' 光强只影响光电子数目（光电流），不改变最大初动能；Ek-ν 图线斜率是普朗克常量 h，横截距是截止频率。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  tAnim += dt;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('nSl', v => { nu = v; update(); });
bind('iSl', v => { inten = v; update(); });
document.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => {
  mat = b.dataset.m; W0 = +b.dataset.w;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  mat = '钠'; W0 = 2.29; nu = 6; inten = 5; $('nSl').value = 6; $('iSl').value = 5;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x.dataset.m === '钠')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='Ek = hν − W₀ 是一次函数：横轴 ν，斜率是普朗克常量 h，截距是 −W₀'),
    explain=dict(
        principle='光电效应：照射光的频率大于截止频率时，金属中的电子吸收一个光子逸出，最大初动能 Ek = hν − W₀（爱因斯坦方程）。h = 6.63×10⁻³⁴ J·s，W₀ 是金属的逸出功，ν₀ = W₀/h 是截止频率。',
        howto='选材料（钠/锌/铜），拖动入射光频率 ν 与光强，观察光电子是否逸出、动能与 Ek-ν 图线上红点的位置。',
        conclusion='只有 hν > W₀（ν > ν₀）才有光电子逸出，与光强无关；ν 越大，Ek 越大；光强只改变逸出电子的数目；Ek-ν 图线斜率是 h，横截距是 ν₀。',
        pitfall='光电效应具有瞬时性（几乎不需要积累能量），不能用波动说解释；电子吸收光子是“一对一”的；最大初动能不是光电子动能，有些电子需要克服更多束缚，动能更小。',
    ),
))

# ───────────────────────── 5. 原子能级与半衰期实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/高中/原子能级与半衰期实验室.html',
    title='原子能级与半衰期实验室',
    subject='物理', grade='高中', topic='近代物理', difficulty='高', priority='A', cognitive='模拟',
    desc='观察氢原子能级跃迁发出光子的能量，以及放射性核素按半衰期指数衰减',
    sub='电子从高能级跳到低能级会放出什么？原子核为什么越来越少？',
    pedagogy='''V1 动态跃迁: 电子跃迁放光子、原子核逐个衰变的过程动态呈现
// PEDAGOGY V2 表征桥接: 能级图/核衰变图、公式与读数同步
// PEDAGOGY V4 信号聚焦: 能级线（蓝）、跃迁箭头（红）、剩余核（青绿）
// PEDAGOGY V7 单一认知动作: 模拟（能级跃迁与衰变）
// PEDAGOGY V8 概念反馈: 揭示“hν = Em − En，N = N₀(1/2)^(t/T)”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl" id="l1">跃迁：初态 → 末态</div><div class="stat-val" id="s1" style="color:var(--blue)">n=3 → n=2</div></div>
    <div class="stat"><div class="stat-lbl" id="l2">光子能量 ΔE</div><div class="stat-val" id="s2" style="color:var(--red)">1.89 eV</div></div>
    <div class="stat"><div class="stat-lbl" id="l3">波长 λ</div><div class="stat-val" id="s3" style="color:var(--teal)">656 nm</div></div>
    <div class="stat"><div class="stat-lbl" id="l4">光子种类</div><div class="stat-val" id="s4" style="color:var(--amber)">可见光</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">模式</span><span class="ctrl-val" id="modeV">能级跃迁</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-mode="level">能级跃迁</button>
        <button class="btn" data-mode="half">半衰期</button>
      </div>
    </div>
    <div class="ctrl" id="levelCtrl"><div class="ctrl-head"><span class="ctrl-lbl">选择跃迁</span><span class="ctrl-val" id="trV">3 → 2</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn" data-tr="2,1">2→1</button>
        <button class="btn" data-tr="3,1">3→1</button>
        <button class="btn active" data-tr="3,2">3→2</button>
        <button class="btn" data-tr="4,2">4→2</button>
      </div>
    </div>
    <div class="ctrl" id="halfCtrl" style="display:none"><div class="ctrl-head"><span class="ctrl-lbl">经过时间（半衰期个数）</span><span class="ctrl-val" id="tV">1.0 T</span></div><input type="range" id="tSl" min="0" max="5" step="0.1" value="1"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, mode = 'level', from = 3, to = 2, tHalf = 1;
const E = {1: -13.6, 2: -3.4, 3: -1.51, 4: -0.85};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  if(mode === 'level'){
    // 能级图
    const L = 110, R = W - 40, top = 40, bot = 300;
    const y = e => top + (0 - e) / 13.6 * (bot - top);
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(70, top); ctx.lineTo(70, bot); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    ctx.fillText('E / eV', 64, top - 4);
    [1, 2, 3, 4].forEach(n => {
      const yy = y(E[n]);
      ctx.strokeStyle = n === from || n === to ? C.blue : C.ink3; ctx.lineWidth = n === from || n === to ? 3 : 1.5;
      ctx.beginPath(); ctx.moveTo(L, yy); ctx.lineTo(R, yy); ctx.stroke();
      ctx.fillStyle = C.blue; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
      ctx.fillText('n=' + n + '  ' + E[n].toFixed(2) + ' eV', L + 6, yy - 4);
    });
    // 跃迁箭头
    const y1 = y(E[from]), y2 = y(E[to]), mx = (L + R) / 2;
    arrow(ctx, mx, y1, mx, y2, C.red, 3, 10);
    const dE = E[to] - E[from];
    ctx.fillStyle = C.red; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('放出光子 hν = ' + dE.toFixed(2) + ' eV', mx + 16, (y1 + y2) / 2);
    // 光子波浪线
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.beginPath();
    for(let i = 0; i <= 60; i++){
      const xx = mx + 20 + i * 2.4, yy = (y1 + y2) / 2 + 26 + Math.sin(i * 0.6) * 5;
      if(i === 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy);
    }
    ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('氢原子能级 En = −13.6/n² eV；高能级向低能级跃迁放出光子', 20, 16);
  } else {
    // 半衰期：核衰变格点 + 指数衰减曲线
    const N0 = 64, remain = N0 * Math.pow(0.5, tHalf);
    // 左：核格点
    const gx = 34, gy = 70, cols = 8, cell = 24;
    let n = 0;
    for(let i = 0; i < N0; i++){
      const cx = gx + (i % cols) * cell, cy = gy + Math.floor(i / cols) * cell;
      const alive = i < Math.round(remain);
      ctx.fillStyle = alive ? C.red : C.border;
      ctx.beginPath(); ctx.arc(cx, cy, 7, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('红色：未衰变的核  灰色：已衰变的核', gx, 300);
    // 右：N/N0 - t 曲线
    const L = W * 0.48, R = W - 24, Tp = 54, B = 286;
    const x = tt => L + (R - L) * tt / 5;
    const y = v => B - (B - Tp) * v;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1;
    for(let q = 0; q <= 4; q++){ ctx.beginPath(); ctx.moveTo(L, y(q / 4)); ctx.lineTo(R, y(q / 4)); ctx.stroke(); }
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('t / T（半衰期个数）', (L + R) / 2, B + 8);
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    ctx.font = "10px 'JetBrains Mono',monospace";
    [1, .75, .5, .25, 0].forEach(v => ctx.fillText(v.toFixed(2), L - 5, y(v)));
    ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5; ctx.beginPath();
    for(let i = 0; i <= 200; i++){
      const tt = 5 * i / 200, vv = Math.pow(0.5, tt);
      if(i === 0) ctx.moveTo(x(tt), y(vv)); else ctx.lineTo(x(tt), y(vv));
    }
    ctx.stroke();
    ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(x(tHalf), y(Math.pow(0.5, tHalf)), 6, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = C.red; ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(x(tHalf), y(Math.pow(0.5, tHalf))); ctx.lineTo(x(tHalf), B); ctx.moveTo(x(tHalf), y(Math.pow(0.5, tHalf))); ctx.lineTo(L, y(Math.pow(0.5, tHalf))); ctx.stroke(); ctx.setLineDash([]);
  }
}
function update(){
  if(mode === 'level'){
    const dE = E[to] - E[from], lam = 1240 / dE;
    $('l1').textContent = '跃迁：初态 → 末态';
    $('l2').textContent = '光子能量 ΔE';
    $('l3').textContent = '波长 λ';
    $('l4').textContent = '光子种类';
    $('s1').textContent = 'n=' + from + ' → n=' + to;
    $('s2').textContent = dE.toFixed(2) + ' eV';
    $('s3').textContent = lam.toFixed(0) + ' nm';
    $('s4').textContent = lam > 700 ? '红外线' : lam < 400 ? '紫外线' : '可见光';
    $('trV').textContent = from + ' → ' + to;
    $('fb').innerHTML = '电子从高能级（n=' + from + '，E=' + E[from].toFixed(2) + ' eV）跃迁到低能级（n=' + to + '，E=' + E[to].toFixed(2) +
      ' eV），放出光子能量 <b>hν = E' + from + ' − E' + to + ' = ' + dE.toFixed(2) + ' eV</b>，波长 λ = hc/ΔE ≈ 1240/ΔE = <b>' + lam.toFixed(0) +
      ' nm</b>（' + (lam > 700 ? '红外线' : lam < 400 ? '紫外线' : '可见光') + '）。能级差越大，光子频率越高、波长越短。';
  } else {
    const remain = Math.pow(0.5, tHalf), N0 = 64, left = Math.round(N0 * remain);
    $('l1').textContent = '经过时间';
    $('l2').textContent = '剩余比例';
    $('l3').textContent = '剩余核数（共 64）';
    $('l4').textContent = '已衰变';
    $('s1').textContent = tHalf.toFixed(1) + ' T';
    $('s2').textContent = (remain * 100).toFixed(1) + '%';
    $('s3').textContent = left + ' 个';
    $('s4').textContent = (N0 - left) + ' 个';
    $('tV').textContent = tHalf.toFixed(1) + ' T';
    $('fb').innerHTML = '放射性元素的衰变遵循指数规律：<b>N = N₀·(1/2)^(t/T)</b>。经过 ' + tHalf.toFixed(1) + ' 个半衰期，剩余 <b>' +
      (remain * 100).toFixed(1) + '%</b>（约 ' + left + '/64）。每过一个半衰期，未衰变的核数减半；半衰期由原子核本身决定，与温度、压强、化学状态无关。';
  }
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
document.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => {
  mode = b.dataset.mode;
  document.querySelectorAll('[data-mode]').forEach(x => x.classList.toggle('active', x === b));
  $('modeV').textContent = mode === 'level' ? '能级跃迁' : '半衰期';
  $('levelCtrl').style.display = mode === 'level' ? '' : 'none';
  $('halfCtrl').style.display = mode === 'half' ? '' : 'none';
  draw(); update();
}));
document.querySelectorAll('[data-tr]').forEach(b => b.addEventListener('click', () => {
  const [f, t] = b.dataset.tr.split(',').map(Number); from = f; to = t;
  document.querySelectorAll('[data-tr]').forEach(x => x.classList.toggle('active', x === b)); update(); draw();
}));
bind('tSl', v => { tHalf = v; update(); draw(); });
$('resetBtn').addEventListener('click', () => {
  mode = 'level'; from = 3; to = 2; tHalf = 1;
  document.querySelectorAll('[data-mode]').forEach(x => x.classList.toggle('active', x.dataset.mode === 'level'));
  document.querySelectorAll('[data-tr]').forEach(x => x.classList.toggle('active', x.dataset.tr === '3,2'));
  $('modeV').textContent = '能级跃迁'; $('levelCtrl').style.display = ''; $('halfCtrl').style.display = 'none';
  $('tSl').value = 1; update(); draw();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/指数增长衰减模拟器.html', name='指数增长衰减模拟器',
                  note='半衰期公式 N = N₀·(1/2)^(t/T) 就是底数为 1/2 的指数衰减函数'),
    explain=dict(
        principle='氢原子能级 En = −13.6/n² eV（n=1,2,3…）；电子从高能级向低能级跃迁放出光子，hν = Em − En，波长 λ = hc/ΔE。放射性衰变遵循 N = N₀(1/2)^(t/T)，T 为半衰期。',
        howto='选“能级跃迁”并点 2→1、3→1、3→2、4→2，观察能级图上的箭头与光子能量、波长；切到“半衰期”，拖时间滑杆看剩余核数与衰减曲线。',
        conclusion='能级差越大，放出光子能量越大、频率越高、波长越短（3→2 对应 656 nm 红光，属可见光）；每经过一个半衰期，剩余核数减半（1/2、1/4、1/8…）。',
        pitfall='光子能量等于能级差，不是某一能级的能量；电子跃迁到低能级才放光子，吸收光子则跃迁到高能级且能量必须恰好等于能级差；半衰期是统计规律，对大量核适用，不能预测单个核何时衰变；半衰期不随外界条件改变。',
    ),
))
