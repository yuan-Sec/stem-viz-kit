# -*- coding: utf-8 -*-
"""化学 · 高中（上）：物质的量、化学平衡、反应速率、原电池。"""

TOOLS = []

# ───────────────────────── 1. 物质的量换算实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/物质的量换算实验室.html',
    title='物质的量换算实验室',
    subject='化学', grade='高中', topic='物质的量', difficulty='中', priority='A', cognitive='变换',
    desc='以物质的量为中心，联动质量、粒子数与标准状况体积，理解 n=m/M、N=nN_A、V=22.4n 的换算关系',
    sub='改变物质的量和物质种类，看质量、粒子数、气体体积怎样跟着变',
    pedagogy='''V1 动态跃迁: 物质的量变化→质量、粒子数、体积同步变化
// PEDAGOGY V2 表征桥接: 中心 n、三个换算量、公式与数值同步更新
// PEDAGOGY V5 操作先于符号: 先拖动 n 看数值变化，再由反馈归纳换算公式
// PEDAGOGY V7 单一认知动作: 变换（以 n 为中心的单位换算）
// PEDAGOGY V8 概念反馈: 揭示"物质的量是连接质量、粒子数和气体体积的桥梁"''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='m = M·n 是正比例函数，斜率就是摩尔质量 M'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物质 / 摩尔质量 M</div><div class="stat-val" id="mStat" style="font-size:13px;color:var(--ink)">H₂O / 18 g·mol⁻¹</div></div>
    <div class="stat"><div class="stat-lbl">物质的量 n</div><div class="stat-val" id="nStat" style="color:var(--blue)">1.0 mol</div></div>
    <div class="stat"><div class="stat-lbl">质量 m = nM</div><div class="stat-val" id="massStat" style="color:var(--teal)">18.0 g</div></div>
    <div class="stat"><div class="stat-lbl">粒子数 N = nN_A</div><div class="stat-val" id="nStat2" style="color:var(--amber)">6.02×10²³</div></div>
    <div class="stat"><div class="stat-lbl">标况体积 V</div><div class="stat-val" id="vStat" style="color:var(--ink)">—</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row" id="subRow">
        <button class="btn active" data-s="0">H₂O</button>
        <button class="btn" data-s="1">CO₂</button>
        <button class="btn" data-s="2">O₂</button>
        <button class="btn" data-s="3">NaCl</button>
        <button class="btn" data-s="4">H₂SO₄</button>
        <button class="btn" data-s="5">Fe</button>
      </div>
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="ctrl-head"><span class="ctrl-lbl">物质的量 n</span><span class="ctrl-val" id="nLbl">1.0 mol</span></div>
      <input type="range" id="nSl" min="0.1" max="5" step="0.1" value="1">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">N_A ≈ 6.02×10²³ mol⁻¹；标准状况下气体摩尔体积 V_m ≈ 22.4 L/mol</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 390;
let ctx;
const nSl = document.getElementById('nSl');
const SUBS = [
  {name:'H₂O', M:18, gas:false}, {name:'CO₂', M:44, gas:true}, {name:'O₂', M:32, gas:true},
  {name:'NaCl', M:58.5, gas:false}, {name:'H₂SO₄', M:98, gas:false}, {name:'Fe', M:56, gas:false}
];
let si = 0;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const s = SUBS[si], n = +nSl.value;
  const m = n * s.M;
  const N = n * 6.02;
  const V = n * 22.4;

  // 中心 n
  const cx = W / 2, cy = 176;
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(cx, cy, 44, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('物质的量 n', cx, cy - 20);
  ctx.font = "bold 19px 'JetBrains Mono',monospace";
  ctx.fillText(fx(n, 1) + ' mol', cx, cy + 6);

  function box(x, y, w, h, title, val, color){
    ctx.fillStyle = C.surface; ctx.strokeStyle = color; ctx.lineWidth = 2;
    rr(ctx, x, y, w, h, 10); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(title, x + w / 2, y + 8);
    ctx.fillStyle = color; ctx.font = "bold 16px 'JetBrains Mono',monospace"; ctx.textBaseline = 'middle';
    ctx.fillText(val, x + w / 2, y + h / 2 + 8);
  }
  const bw = Math.min(190, W * 0.42), bh = 62;
  // 质量（上）
  box(cx - bw / 2, 22, bw, bh, '质量 m（g）', fx(m, 1) + ' g', C.teal);
  // 粒子数（左下）
  const lx = W * 0.04, rx = W * 0.54, by = 282;
  box(lx, by, W * 0.42, bh, '粒子数 N（个）', fx(N, 2) + '×10²³', C.amber);
  box(rx, by, W * 0.42, bh, '标况体积 V（L）', s.gas ? fx(V, 1) + ' L' : '非气体 —', C.blue);

  // 箭头与公式
  arrow(ctx, cx, cy - 46, cx, 88, C.teal, 2.5, 9);
  arrow(ctx, cx, 88, cx, cy - 46, C.teal, 2.5, 9);
  ctx.fillStyle = C.teal; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('×M', cx + 8, 116);
  ctx.fillText('÷M', cx + 8, 140);

  arrow(ctx, cx - 40, cy + 40, lx + W * 0.42 - 24, by - 4, C.amber, 2.5, 9);
  arrow(ctx, cx + 40, cy + 40, rx + 24, by - 4, C.blue, 2.5, 9);
  ctx.fillStyle = C.amber; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  ctx.fillText('×N_A', cx - 66, cy + 66);
  ctx.fillStyle = C.blue; ctx.textAlign = 'left';
  ctx.fillText(s.gas ? '×22.4' : '（气体才适用）', cx + 56, cy + 66);

  // 面板
  document.getElementById('mStat').textContent = s.name + ' / ' + s.M + ' g·mol⁻¹';
  document.getElementById('nStat').textContent = fx(n, 1) + ' mol';
  document.getElementById('massStat').textContent = fx(m, 1) + ' g';
  document.getElementById('nStat2').textContent = fx(N, 2) + '×10²³';
  document.getElementById('vStat').textContent = s.gas ? fx(V, 1) + ' L' : '—（非气体）';
  document.getElementById('nLbl').textContent = fx(n, 1) + ' mol';

  let fb = `n = ${fx(n, 1)} mol ${s.name}：质量 m = n·M = ${fx(n, 1)} × ${s.M} = <b>${fx(m, 1)} g</b>；粒子数 N = n·N_A = ${fx(n, 1)} × 6.02×10²³ = <b>${fx(N, 2)}×10²³ 个</b>；`;
  if(s.gas) fb += `标准状况下体积 V = n × 22.4 = <b>${fx(V, 1)} L</b>。`;
  else fb += `${s.name} 在标准状况下不是气体，不能用 22.4 L/mol 计算体积。`;
  fb += ` 物质的量是连接质量、粒子数和气体体积的<b>桥梁</b>：n = m/M = N/N_A = V/V_m。`;
  document.getElementById('fb').innerHTML = fb;
}

document.querySelectorAll('.btn[data-s]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-s]').forEach(x => x.classList.remove('active'));
  b.classList.add('active'); si = +b.dataset.s; draw();
}));
nSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => {
  nSl.value = '1'; si = 0;
  document.querySelectorAll('.btn[data-s]').forEach(x => x.classList.toggle('active', x.dataset.s === '0'));
  draw();
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 2. 化学平衡移动实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/化学平衡移动实验室.html',
    mathlink=dict(href='../../数学/高中/单调性与极值实验室.html', name='单调性与极值实验室',
                  note='Q 与 K 的大小决定移动方向，像函数在极值点两侧的增减方向'),
    title='化学平衡移动实验室',
    subject='化学', grade='高中', topic='化学平衡', difficulty='高', priority='A', cognitive='模拟',
    desc='调节温度与压强，观察 NO₂ 与 N₂O₄ 平衡体系的颜色与组成变化，理解勒夏特列原理',
    sub='改变温度和压强，看红棕色的 NO₂ 是变多还是变少，平衡向哪边移动',
    pedagogy='''V1 动态跃迁: 温度/压强变化→平衡组成与气体颜色连续变化
// PEDAGOGY V2 表征桥接: 烧瓶颜色、组成条形图、K 与体积分数同步更新
// PEDAGOGY V5 操作先于符号: 先看颜色变化，再由反馈归纳勒夏特列原理
// PEDAGOGY V7 单一认知动作: 模拟（平衡移动的动态模拟）
// PEDAGOGY V8 概念反馈: 揭示"升温向吸热方向、加压向气体分子数减少方向移动"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tStat" style="color:var(--blue)">298 K</div></div>
    <div class="stat"><div class="stat-lbl">压强 P</div><div class="stat-val" id="pStat" style="color:var(--ink)">1.0 bar</div></div>
    <div class="stat"><div class="stat-lbl">平衡常数 K</div><div class="stat-val" id="kStat" style="color:var(--teal)">6.9</div></div>
    <div class="stat"><div class="stat-lbl">n(NO₂) / n(N₂O₄)</div><div class="stat-val" id="nStat" style="font-size:13px">0.59 / 0.41 mol</div></div>
    <div class="stat"><div class="stat-lbl">NO₂ 体积分数</div><div class="stat-val" id="xStat" style="color:var(--amber)">32%</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">温度 T</span><span class="ctrl-val" id="tLbl">298 K</span></div>
      <input type="range" id="tSl" min="250" max="400" step="5" value="298">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">压强 P</span><span class="ctrl-val" id="pLbl">1.0 bar</span></div>
      <input type="range" id="pSl" min="0.5" max="5" step="0.1" value="1">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">反应：2NO₂(g，红棕色) ⇌ N₂O₄(g，无色)　ΔH = −57.2 kJ/mol（正反应放热、气体分子数减少）</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const tSl = document.getElementById('tSl'), pSl = document.getElementById('pSl');
const DH = -57200, Rg = 8.314, K298 = 6.9;

function Kof(T){ return K298 * Math.exp(-DH / Rg * (1 / T - 1 / 298)); }
function solveXi(K, P){
  function f(xi){
    const xNO2 = (1 - 2 * xi) / (1 - xi);
    const xN2O4 = xi / (1 - xi);
    return xN2O4 / (xNO2 * xNO2 * P) - K;
  }
  let lo = 1e-9, hi = 0.499999;
  for(let i = 0; i < 80; i++){
    const mid = (lo + hi) / 2;
    if(f(mid) < 0) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const T = +tSl.value, P = +pSl.value;
  const K = Kof(T);
  const xi = solveXi(K, P);
  const nNO2 = 1 - 2 * xi, nN2O4 = xi, total = 1 - xi;
  const xNO2 = nNO2 / total;

  // 烧瓶
  const fx0 = W * 0.30, fy0 = 196, fr = Math.min(72, W * 0.17);
  // 瓶颈
  ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(fx0 - 18, 68); ctx.lineTo(fx0 - 18, fy0 - fr + 8);
  ctx.lineTo(fx0 + 18, fy0 - fr + 8); ctx.lineTo(fx0 + 18, 68);
  ctx.stroke();
  // 瓶身气体
  const alpha = 0.06 + 0.66 * xNO2;
  ctx.fillStyle = `rgba(150,62,32,${alpha})`;
  ctx.beginPath(); ctx.arc(fx0, fy0, fr, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(fx0, fy0, fr, 0, Math.PI * 2); ctx.stroke();
  // 瓶塞
  ctx.fillStyle = C.amber; rr(ctx, fx0 - 22, 58, 44, 12, 4); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('2NO₂ ⇌ N₂O₄', fx0, fy0 + fr + 10);
  // 颜色说明
  ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif";
  ctx.fillText('气体颜色随 NO₂ 含量变化', fx0, fy0 + fr + 28);

  // 组成条形图
  const gx = W * 0.60, gw = Math.min(150, W * 0.32), gy = 110;
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('平衡组成（mol）', gx, 70);
  const bars = [
    {label: 'NO₂', val: nNO2, color: '#96512e'},
    {label: 'N₂O₄', val: nN2O4, color: C.teal}
  ];
  bars.forEach((b, i) => {
    const y = gy + i * 54;
    ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
    ctx.fillText(b.label, gx, y - 4);
    ctx.fillStyle = C.border; rr(ctx, gx, y, gw, 20, 5); ctx.fill();
    ctx.fillStyle = b.color; rr(ctx, gx, y, Math.max(3, gw * b.val), 20, 5); ctx.fill();
    ctx.fillStyle = C.ink; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    ctx.fillText(fx(b.val, 2), gx + gw, y + 32);
  });
  // 体积分数
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('NO₂ 体积分数 ' + (xNO2 * 100).toFixed(0) + '%', gx, gy + 124);

  // 面板
  document.getElementById('tStat').textContent = T + ' K';
  document.getElementById('pStat').textContent = fx(P, 1) + ' bar';
  document.getElementById('kStat').textContent = K >= 100 ? fx(K, 0) : fx(K, 2);
  document.getElementById('nStat').textContent = fx(nNO2, 2) + ' / ' + fx(nN2O4, 2) + ' mol';
  document.getElementById('xStat').textContent = (xNO2 * 100).toFixed(0) + '%';
  document.getElementById('tLbl').textContent = T + ' K';
  document.getElementById('pLbl').textContent = fx(P, 1) + ' bar';

  const shifts = [];
  if(T > 298) shifts.push('升温：平衡向<b>吸热</b>方向（逆反应）移动，NO₂ 增多，颜色变深');
  else if(T < 298) shifts.push('降温：平衡向<b>放热</b>方向（正反应）移动，NO₂ 减少，颜色变浅');
  if(P > 1.01) shifts.push('加压：平衡向<b>气体分子数减少</b>方向（正反应）移动，NO₂ 减少，颜色变浅');
  else if(P < 0.99) shifts.push('减压：平衡向<b>气体分子数增多</b>方向（逆反应）移动，NO₂ 增多，颜色变深');
  const shiftText = shifts.length ? shifts.join('；') + '。' : '当前处于 298 K、1 bar 的基准状态。';
  document.getElementById('fb').innerHTML =
    `2NO₂（红棕色）⇌ N₂O₄（无色），正反应放热且气体分子数减少。当前 T = ${T} K、P = ${fx(P, 1)} bar，K = <b>${K >= 100 ? fx(K, 0) : fx(K, 2)}</b>，平衡时 NO₂ 占 ${(xNO2 * 100).toFixed(0)}%。${shiftText} 这就是<b>勒夏特列原理</b>：改变条件，平衡向减弱这种改变的方向移动。`;
}

[tSl, pSl].forEach(s => s.addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => { tSl.value = '298'; pSl.value = '1'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 3. 反应速率实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/反应速率实验室.html',
    title='化学反应速率实验室',
    subject='化学', grade='高中', topic='化学反应速率', difficulty='中', priority='A', cognitive='比较',
    desc='调节过氧化氢浓度、温度与催化剂，观察气泡快慢与 V-t 曲线，理解浓度、温度、催化剂对速率的影响',
    sub='改变浓度、温度和催化剂，看气泡冒得快不快、收集到的氧气曲线怎样变化',
    pedagogy='''V1 动态跃迁: 速率随条件变化，静态图无法展示"快慢"
// PEDAGOGY V2 表征桥接: 气泡、V-t 曲线、速率倍数同步更新
// PEDAGOGY V5 操作先于符号: 先看气泡快慢，再由反馈归纳影响速率的因素
// PEDAGOGY V7 单一认知动作: 比较（比较不同条件对速率的影响）
// PEDAGOGY V8 概念反馈: 揭示"浓度大、温度高、有催化剂，速率更快；催化剂不改变平衡"''',
    mathlink=dict(href='../../数学/高中/指数增长衰减模拟器.html', name='指数增长衰减模拟器',
                  note='V(t)=Vmax(1−e^(−kt)) 是趋于上限的指数曲线，k 越大越快接近 Vmax'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">H₂O₂ 浓度 c</div><div class="stat-val" id="cStat" style="color:var(--blue)">1.0 mol/L</div></div>
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tStat" style="color:var(--ink)">25 °C</div></div>
    <div class="stat"><div class="stat-lbl">催化剂</div><div class="stat-val" id="catStat" style="font-size:15px;color:var(--ink2)">无</div></div>
    <div class="stat"><div class="stat-lbl">速率倍数</div><div class="stat-val" id="multStat" style="color:var(--amber)">1.0×</div></div>
    <div class="stat"><div class="stat-lbl">已收集 O₂</div><div class="stat-val" id="vStat" style="color:var(--teal)">0.0 mL</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">H₂O₂ 浓度 c</span><span class="ctrl-val" id="cLbl">1.0 mol/L</span></div>
      <input type="range" id="cSl" min="0.5" max="2" step="0.1" value="1">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">温度 T</span><span class="ctrl-val" id="tLbl">25 °C</span></div>
      <input type="range" id="tSl" min="20" max="60" step="1" value="25">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="catBtn">加入 MnO₂ 催化剂</button>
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
const cSl = document.getElementById('cSl'), tSl = document.getElementById('tSl');
const catBtn = document.getElementById('catBtn'), playBtn = document.getElementById('playBtn');
const VMAX = 50;
let cat = false, t = 0, playing = true, lastTs = 0, raf = null;
let bubbles = [];

function params(){
  const c = +cSl.value, T = +tSl.value;
  const tempFactor = Math.pow(2, (T - 25) / 10);
  const concFactor = c / 1.0;
  const catFactor = cat ? 4 : 1;
  const mult = tempFactor * concFactor * catFactor;
  const k = 0.12 * mult;
  return {c, T, tempFactor, concFactor, catFactor, mult, k};
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const p = params();
  const V = VMAX * (1 - Math.exp(-p.k * t));

  // 左侧烧杯
  const bx0 = W * 0.10, bx1 = W * 0.44, bTop = 80, bBot = 330;
  const surf = 140;
  ctx.fillStyle = 'rgba(42,92,143,0.10)';
  ctx.fillRect(bx0 + 4, surf, bx1 - bx0 - 8, bBot - surf - 4);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('H₂O₂ 溶液', (bx0 + bx1) / 2, bBot + 8);
  // 催化剂粉末
  if(cat){
    ctx.fillStyle = '#3a3a3a';
    for(let i = 0; i < 26; i++){
      const px = (bx0 + bx1) / 2 - 34 + (i * 37) % 68;
      const py = bBot - 8 - (i % 3) * 4;
      ctx.beginPath(); ctx.arc(px, py, 2.6, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 气泡
  bubbles.forEach(b => {
    ctx.strokeStyle = 'rgba(42,92,143,0.6)'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2); ctx.stroke();
  });

  // 右侧 V-t 曲线
  const gx0 = W * 0.55, gx1 = W - 20, gy0 = 78, gy1 = H - 44;
  const xToP = tt => gx0 + Math.min(30, tt) / 30 * (gx1 - gx0);
  const yToP = vv => gy1 - vv / VMAX * (gy1 - gy0);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let tt = 0; tt <= 30; tt += 5){ ctx.beginPath(); ctx.moveTo(xToP(tt), gy0); ctx.lineTo(xToP(tt), gy1); ctx.stroke(); }
  for(let vv = 0; vv <= VMAX; vv += 10){ ctx.beginPath(); ctx.moveTo(gx0, yToP(vv)); ctx.lineTo(gx1, yToP(vv)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let tt = 0; tt <= 30; tt += 5) ctx.fillText(String(tt), xToP(tt), gy1 + 4);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let vv = 0; vv <= VMAX; vv += 10) ctx.fillText(String(vv), gx0 - 5, yToP(vv));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('V(O₂)/mL', gx0 - 6, gy0 - 18);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('t/s', gx1, gy1 + 22);
  // 曲线（浅色完整 30s + 已走部分）
  ctx.strokeStyle = 'rgba(42,92,143,0.25)'; ctx.lineWidth = 2;
  ctx.beginPath();
  for(let i = 0; i <= 200; i++){
    const tt = 30 * i / 200;
    const vv = VMAX * (1 - Math.exp(-p.k * tt));
    i === 0 ? ctx.moveTo(xToP(tt), yToP(vv)) : ctx.lineTo(xToP(tt), yToP(vv));
  }
  ctx.stroke();
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  ctx.beginPath();
  for(let i = 0; i <= 200; i++){
    const tt = Math.min(t, 30) * i / 200;
    const vv = VMAX * (1 - Math.exp(-p.k * tt));
    i === 0 ? ctx.moveTo(xToP(tt), yToP(vv)) : ctx.lineTo(xToP(tt), yToP(vv));
  }
  ctx.stroke();
  ctx.fillStyle = C.teal;
  ctx.beginPath(); ctx.arc(xToP(Math.min(t, 30)), yToP(V), 5.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('V-t 曲线（斜率 = 反应速率）', gx0, gy0 - 20);

  // 面板
  document.getElementById('cStat').textContent = fx(p.c, 1) + ' mol/L';
  document.getElementById('tStat').textContent = p.T + ' °C';
  document.getElementById('catStat').textContent = cat ? 'MnO₂' : '无';
  document.getElementById('catStat').style.color = cat ? C.teal : C.ink2;
  document.getElementById('multStat').textContent = fx(p.mult, 1) + '×';
  document.getElementById('vStat').textContent = fx(V, 1) + ' mL';
  document.getElementById('cLbl').textContent = fx(p.c, 1) + ' mol/L';
  document.getElementById('tLbl').textContent = p.T + ' °C';
  catBtn.textContent = cat ? '移除 MnO₂ 催化剂' : '加入 MnO₂ 催化剂';
  catBtn.classList.toggle('active', cat);

  document.getElementById('fb').innerHTML =
    `2H₂O₂ —MnO₂→ 2H₂O + O₂↑。当前浓度 ${fx(p.c, 1)} mol/L（速率 ×${fx(p.concFactor, 1)}）、温度 ${p.T}°C（约 ×${fx(p.tempFactor, 1)}）、${cat ? '加入催化剂（×4）' : '无催化剂'} → 速率约为基准的 <b>${fx(p.mult, 1)} 倍</b>。浓度越大、温度越高、使用催化剂，反应速率越快：温度每升高 10°C 速率约增大到 2~4 倍，催化剂降低活化能但不改变反应前后质量。`;
}

function loop(ts){
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  const p = params();
  if(playing && t < 30){
    t = Math.min(30, t + dt);
    // 生成气泡
    if(Math.random() < Math.min(1, p.k * 0.22)){
      const W = cvs.getBoundingClientRect().width;
      const bx0 = W * 0.10, bx1 = W * 0.44;
      bubbles.push({x: bx0 + 14 + Math.random() * (bx1 - bx0 - 28), y: 320, r: 2 + Math.random() * 3, vy: 30 + p.k * 30 + Math.random() * 20});
    }
  }
  bubbles.forEach(b => { b.y -= b.vy * dt; });
  bubbles = bubbles.filter(b => b.y > 140);
  const W = cvs.getBoundingClientRect().width;
  draw();
  raf = requestAnimationFrame(loop);
}

cSl.addEventListener('input', () => { t = 0; bubbles = []; });
tSl.addEventListener('input', () => { t = 0; bubbles = []; });
catBtn.addEventListener('click', () => { cat = !cat; t = 0; bubbles = []; });
playBtn.addEventListener('click', () => {
  playing = !playing;
  playBtn.textContent = playing ? '⏸ 暂停' : '▶ 播放';
});
document.getElementById('resetBtn').addEventListener('click', () => {
  cSl.value = '1'; tSl.value = '25'; cat = false; t = 0; bubbles = [];
  playing = true; playBtn.textContent = '⏸ 暂停';
});

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 4. 原电池实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/原电池实验室.html',
    title='原电池实验室',
    subject='化学', grade='高中', topic='原电池', difficulty='中', priority='A', cognitive='模拟',
    desc='观察锌铜稀硫酸原电池中电子流向、离子移动与电极反应，理解化学能如何转化为电能',
    sub='闭合开关，看电子从锌片经导线流向铜片，铜片上冒出氢气',
    pedagogy='''V1 动态跃迁: 电子定向移动与气泡产生只有动画能直观展示
// PEDAGOGY V2 表征桥接: 电子流、离子移动、电表偏转、电极反应同步更新
// PEDAGOGY V5 操作先于符号: 先闭合开关看现象，再由反馈归纳电极反应
// PEDAGOGY V7 单一认知动作: 模拟（原电池工作的动态模拟）
// PEDAGOGY V8 概念反馈: 揭示"负极失电子氧化、正极得电子还原，电子经外电路流向正极"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">负极（氧化反应）</div><div class="stat-val" id="negStat" style="color:var(--blue);font-size:15px">Zn</div></div>
    <div class="stat"><div class="stat-lbl">正极（还原反应）</div><div class="stat-val" id="posStat" style="color:var(--amber);font-size:15px">Cu</div></div>
    <div class="stat"><div class="stat-lbl">电子流向</div><div class="stat-val" id="eStat" style="font-size:13px">Zn → Cu</div></div>
    <div class="stat"><div class="stat-lbl">电流方向</div><div class="stat-val" id="iStat" style="font-size:13px">Cu → Zn</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phStat" style="font-size:13px;color:var(--teal)">Cu 表面冒气泡</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" id="closeBtn">闭合开关</button>
        <button class="btn" id="openBtn">断开开关</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">Zn 比 Cu 活泼；稀硫酸中 H⁺ 在 Cu 表面得电子生成 H₂</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
let closed = true, time = 0, lastTs = 0, raf = null, lastW = 0;

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const yTop = 58, yBot = 344, surf = 168;
  const bx0 = W * 0.16, bx1 = W * 0.84, bTop = 116;
  const znX = W * 0.34, cuX = W * 0.66;

  // 烧杯与溶液
  ctx.fillStyle = 'rgba(42,92,143,0.10)';
  ctx.fillRect(bx0 + 4, surf, bx1 - bx0 - 8, yBot - surf - 4);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(bx0 + 4, surf); ctx.lineTo(bx1 - 4, surf); ctx.stroke();
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, yBot); ctx.lineTo(bx1, yBot); ctx.lineTo(bx1, bTop); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('稀硫酸', W / 2, yBot + 8);

  // 电极
  ctx.fillStyle = '#9aa3ad'; rr(ctx, znX - 13, 84, 26, 220, 4); ctx.fill();
  ctx.fillStyle = C.amber; rr(ctx, cuX - 13, 84, 26, 220, 4); ctx.fill();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('Zn（负极）', znX, 78);
  ctx.fillText('Cu（正极）', cuX, 78);

  // 导线
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(znX, 84); ctx.lineTo(znX, yTop); ctx.lineTo(W / 2 - 26, yTop); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(W / 2 + 26, yTop); ctx.lineTo(cuX, yTop); ctx.lineTo(cuX, 84); ctx.stroke();
  // 开关（断开时在右侧导线留缺口）
  if(closed){
    ctx.beginPath(); ctx.moveTo(W / 2 + 26, yTop); ctx.lineTo(cuX, yTop); ctx.stroke();
  } else {
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(W / 2 + 26, yTop); ctx.lineTo(W * 0.62, yTop); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(W * 0.62, yTop); ctx.lineTo(W * 0.66, yTop - 14); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(W * 0.68, yTop); ctx.lineTo(cuX, yTop); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('开关断开', W * 0.66, yTop + 8);
  }
  // 电表
  const mx = W / 2, my = yTop;
  ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.arc(mx, my, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const ang = closed ? -Math.PI * 0.78 + 0.55 * Math.PI * 0.5 : -Math.PI * 0.78;
  ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(mx, my + 5); ctx.lineTo(mx + 15 * Math.cos(ang), my + 5 + 15 * Math.sin(ang)); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('电流表', mx, my - 26);

  if(closed){
    // 电子沿导线：Zn → 上 → 右 → Cu
    const path = [
      [znX, 84], [znX, yTop], [mx - 22, yTop], [mx + 22, yTop], [cuX, yTop], [cuX, 84]
    ];
    // 简化为沿折线等距取点
    const segs = [];
    let totalLen = 0;
    for(let i = 0; i < path.length - 1; i++){
      const l = Math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]);
      segs.push({a: path[i], b: path[i + 1], l, start: totalLen});
      totalLen += l;
    }
    for(let k = 0; k < 12; k++){
      let d = ((time * 90 + k * totalLen / 12) % totalLen);
      const seg = segs.find(s => d >= s.start && d <= s.start + s.l) || segs[0];
      const f = (d - seg.start) / seg.l;
      const ex = seg.a[0] + (seg.b[0] - seg.a[0]) * f;
      const ey = seg.a[1] + (seg.b[1] - seg.a[1]) * f;
      ctx.fillStyle = C.blue;
      ctx.beginPath(); ctx.arc(ex, ey, 4, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = "bold 6px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('−', ex, ey);
    }
    // 溶液中的 H⁺ 向 Cu 移动
    for(let k = 0; k < 10; k++){
      const ph = (time * 0.18 + k * 0.1) % 1;
      const startX = znX + 30 + (k % 3) * 20;
      const hx = startX + (cuX - 40 - startX) * ph;
      const hy = 200 + (k % 5) * 26 + Math.sin(time * 2 + k) * 4;
      ctx.fillStyle = C.amber;
      ctx.beginPath(); ctx.arc(hx, hy, 5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = "bold 7px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('+', hx, hy);
    }
    // Cu 表面气泡
    for(let k = 0; k < 12; k++){
      const ph = (time * 0.5 + k * 0.13) % 1;
      const bxp = cuX + 10 + (k % 3) * 5;
      const byp = 290 - ph * 120;
      ctx.strokeStyle = 'rgba(15,110,86,0.7)'; ctx.lineWidth = 1.3;
      ctx.beginPath(); ctx.arc(bxp, byp, 2 + (k % 3), 0, Math.PI * 2); ctx.stroke();
    }
    ctx.fillStyle = C.teal; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('H₂↑', cuX + 24, 196);
    ctx.fillStyle = C.blue; ctx.textAlign = 'right';
    ctx.fillText('Zn²⁺', znX - 24, 210);
  }

  // 面板
  document.getElementById('negStat').textContent = 'Zn';
  document.getElementById('posStat').textContent = 'Cu';
  document.getElementById('eStat').textContent = closed ? 'Zn → Cu' : '无电流';
  document.getElementById('iStat').textContent = closed ? 'Cu → Zn' : '无电流';
  document.getElementById('phStat').textContent = closed ? 'Cu 表面冒气泡' : '无明显现象';

  document.getElementById('fb').innerHTML = closed
    ? `闭合开关：Zn 比 Cu 活泼，Zn 作<b>负极</b>失去电子（Zn − 2e⁻ = Zn²⁺，氧化反应）；Cu 作<b>正极</b>，溶液中的 H⁺ 在 Cu 表面得到电子（2H⁺ + 2e⁻ = H₂↑，还原反应）。电子由 Zn 经导线流向 Cu，电流方向与电子流向相反（Cu → Zn）；化学能转化为<b>电能</b>。`
    : `开关断开，外电路没有形成闭合回路，电子不能定向移动，电流表指针不偏转，Cu 表面没有气泡。闭合开关后才构成原电池。`;
}

function loop(ts){
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  time += dt;
  const W = cvs.getBoundingClientRect().width;
  if(Math.abs(W - lastW) > 1){ lastW = W; ctx = fitCanvas(cvs, H); }
  draw();
  raf = requestAnimationFrame(loop);
}

document.getElementById('closeBtn').addEventListener('click', () => {
  closed = true;
  document.getElementById('closeBtn').classList.add('active');
  document.getElementById('openBtn').classList.remove('active');
});
document.getElementById('openBtn').addEventListener('click', () => {
  closed = false;
  document.getElementById('openBtn').classList.add('active');
  document.getElementById('closeBtn').classList.remove('active');
});
document.getElementById('resetBtn').addEventListener('click', () => {
  closed = true;
  document.getElementById('closeBtn').classList.add('active');
  document.getElementById('openBtn').classList.remove('active');
});

function setup(){ lastW = cvs.getBoundingClientRect().width; ctx = fitCanvas(cvs, H); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))
