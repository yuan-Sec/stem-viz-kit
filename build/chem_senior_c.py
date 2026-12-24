# -*- coding: utf-8 -*-
"""化学 · 高中（补）：离子反应、反应热与盖斯定律、钠、铝、铁及其化合物。"""

TOOLS = []

# ───────────────────────── 1. 离子反应与溶液导电性实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/离子反应与溶液导电性实验室.html',
    title='离子反应与溶液导电性实验室',
    subject='化学', grade='高中', topic='离子反应', difficulty='高', priority='A', cognitive='模拟',
    desc='向 Ba(OH)₂ 溶液滴加稀硫酸，观察电导率、离子浓度与灯泡亮度的变化',
    sub='滴入稀硫酸，灯泡为什么先变暗熄灭，又慢慢变亮？',
    pedagogy='''V1 动态跃迁: 滴加过程中离子、沉淀、灯泡亮度连续变化
// PEDAGOGY V2 表征桥接: 烧杯离子、灯泡、电导率曲线与读数同步
// PEDAGOGY V4 信号聚焦: 蓝=离子、青绿=沉淀、亮度只表示导电性
// PEDAGOGY V6 动作-数学一致: 滴入体积增大→离子先减少后增多
// PEDAGOGY V7 单一认知动作: 模拟（离子反应与导电性）
// PEDAGOGY V8 概念反馈: 揭示“恰好完全反应时离子浓度最低，导电性最弱”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">滴入 H₂SO₄ 体积</div><div class="stat-val" id="vS" style="color:var(--blue)">0 mL</div></div>
    <div class="stat"><div class="stat-lbl">主要离子</div><div class="stat-val" id="ionS">Ba²⁺、OH⁻</div></div>
    <div class="stat"><div class="stat-lbl">相对导电性</div><div class="stat-val" id="cS" style="color:var(--teal)">100%</div></div>
    <div class="stat"><div class="stat-lbl">灯泡</div><div class="stat-val" id="bS" style="color:var(--amber)">亮</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">滴入 0.1 mol/L H₂SO₄ 体积（原 20 mL 0.1 mol/L Ba(OH)₂）</span><span class="ctrl-val" id="vV">0 mL</span></div><input type="range" id="vSl" min="0" max="40" step="1" value="0"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, v = 0;
function cond(v){
  // 0~20 mL 线性下降到 2%，20~40 线性上升到 100%
  return v <= 20 ? 100 - (v / 20) * 98 : 2 + ((v - 20) / 20) * 98;
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const c = cond(v);
  // 烧杯
  const bx = 70, by = 100, bw = 180, bh = 180;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
  ctx.fillStyle = 'rgba(42,92,143,.12)'; ctx.fillRect(bx + 3, by + 40, bw - 6, bh - 42);
  // 沉淀
  if(v > 2){
    const prec = Math.min(1, v / 20);
    ctx.fillStyle = 'rgba(15,110,86,.35)';
    ctx.fillRect(bx + 6, by + bh - 6 - prec * 22, bw - 12, prec * 20);
    ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('BaSO₄ 白色沉淀', bx + bw / 2, by + bh - 30);
  }
  // 离子
  const nBa = Math.max(0, 20 - v) / 20, nOH = nBa * 2;
  const nH = Math.max(0, v - 20) / 20 * 2, nSO4 = Math.max(0, v - 20) / 20;
  const ions = [];
  for(let i = 0; i < Math.round(nBa * 6); i++) ions.push(['Ba²⁺', C.blue]);
  for(let i = 0; i < Math.round(nOH * 6); i++) ions.push(['OH⁻', C.teal]);
  for(let i = 0; i < Math.round(nH * 6); i++) ions.push(['H⁺', C.red]);
  for(let i = 0; i < Math.round(nSO4 * 6); i++) ions.push(['SO₄²⁻', C.amber]);
  ions.slice(0, 36).forEach(([t, col], i) => {
    const ix = bx + 22 + (i * 47) % (bw - 40), iy = by + 58 + (i * 31) % (bh - 86);
    ctx.fillStyle = col; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(t, ix, iy);
  });
  // 电极与导线
  ctx.fillStyle = C.ink3; ctx.fillRect(bx + 40, by + 20, 6, 110); ctx.fillRect(bx + bw - 46, by + 20, 6, 110);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(bx + 43, by + 20); ctx.lineTo(bx + 43, 50); ctx.lineTo(W * 0.66, 50); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(bx + bw - 43, by + 20); ctx.lineTo(bx + bw - 43, 50); ctx.lineTo(W * 0.66 - 90, 50); ctx.stroke();
  // 灯泡
  const lx = W * 0.66 - 40, ly = 50;
  const bright = c / 100;
  if(bright > 0.05){
    const grd = ctx.createRadialGradient(lx, ly, 2, lx, ly, 46);
    grd.addColorStop(0, 'rgba(255,210,90,' + (0.25 + bright * 0.65) + ')'); grd.addColorStop(1, 'rgba(255,210,90,0)');
    ctx.fillStyle = grd; ctx.beginPath(); ctx.arc(lx, ly, 46, 0, Math.PI * 2); ctx.fill();
  }
  ctx.fillStyle = bright > 0.05 ? 'rgba(255,215,100,' + (0.25 + bright * 0.7) + ')' : '#eee';
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(lx, ly, 16, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('灯泡', lx, ly + 22);
  // 右：电导率曲线
  const L = W * 0.54, R = W - 24, Tp = 120, B = 290;
  const x = vv => L + (R - L) * vv / 40;
  const y = cc => B - (B - Tp) * cc / 100;
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let q = 0; q <= 4; q++){ ctx.beginPath(); ctx.moveTo(L, y(q * 25)); ctx.lineTo(R, y(q * 25)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('V(H₂SO₄) / mL', (L + R) / 2, B + 8);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle'; ctx.font = "10px 'JetBrains Mono',monospace";
  for(let q = 0; q <= 4; q++) ctx.fillText((q * 25) + '%', L - 4, y(q * 25));
  ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5; ctx.beginPath();
  for(let i = 0; i <= 80; i++){
    const vv = 40 * i / 80, cc = cond(vv);
    if(i === 0) ctx.moveTo(x(vv), y(cc)); else ctx.lineTo(x(vv), y(cc));
  }
  ctx.stroke();
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(x(v), y(c), 5, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(x(v), y(c)); ctx.lineTo(x(v), B); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.amber; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('恰好完全反应 20 mL', x(20), y(2) - 6);
  // 左上标题
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('Ba(OH)₂ 溶液中滴加稀硫酸', 22, 20);
}
function update(){
  const c = cond(v);
  const ionText = v < 20 ? 'Ba²⁺、OH⁻（逐渐减少）' : Math.abs(v - 20) < 0.5 ? '极少（BaSO₄ 沉淀 + 水）' : 'H⁺、SO₄²⁻（过量 H₂SO₄）';
  $('vS').textContent = v + ' mL';
  $('ionS').textContent = ionText;
  $('cS').textContent = c.toFixed(0) + '%';
  $('bS').textContent = c > 55 ? '亮' : c > 15 ? '变暗' : '几乎熄灭';
  $('vV').textContent = v + ' mL';
  $('fb').innerHTML = '向 Ba(OH)₂ 溶液滴加稀硫酸：<b>Ba²⁺ + 2OH⁻ + 2H⁺ + SO₄²⁻ = BaSO₄↓ + 2H₂O</b>。0~20 mL 时 Ba²⁺、OH⁻ 不断被消耗生成沉淀和水，离子浓度减小，灯泡变暗；' +
    '恰好反应（20 mL）时溶液中离子极少，导电性最弱、灯泡几乎熄灭；继续滴加，过量的 H₂SO₄ 电离出 H⁺ 和 SO₄²⁻，导电性又增强、灯泡重新变亮。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('vSl', x => { v = x; update(); });
$('resetBtn').addEventListener('click', () => { v = 0; $('vSl').value = 0; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='电解质在水溶液中电离成离子，溶液导电性取决于离子浓度与离子所带电荷。Ba(OH)₂ 与稀硫酸发生离子反应：Ba²⁺+2OH⁻+2H⁺+SO₄²⁻=BaSO₄↓+2H₂O，恰好完全反应时溶液中离子极少，导电性最弱。',
        howto='拖动滴入稀硫酸体积滑杆（0~40 mL），观察烧杯内离子种类与数量、BaSO₄ 沉淀、灯泡亮度以及右侧电导率曲线的变化。',
        conclusion='滴加过程中导电性先下降（离子被消耗）后上升（过量酸提供 H⁺、SO₄²⁻），呈 V 形曲线；20 mL 时恰好完全反应，灯泡几乎熄灭；离子方程式只保留实际参加反应的离子。',
        pitfall='导电性强弱取决于离子浓度和电荷，不是电解质的强弱；BaSO₄ 难溶但仍是强电解质；写离子方程式时难溶物、气体、水保留化学式，可溶性强电解质拆成离子；H⁺+OH⁻=H₂O 表示强酸强碱中和反应的实质。',
    ),
))

# ───────────────────────── 2. 反应热与盖斯定律实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/反应热与盖斯定律实验室.html',
    title='反应热与盖斯定律实验室',
    subject='化学', grade='高中', topic='化学反应与能量', difficulty='中', priority='A', cognitive='累积',
    desc='比较碳直接燃烧与先变 CO 再燃烧两条路径的反应热，验证盖斯定律',
    sub='碳直接燃烧生成 CO₂，或先变 CO 再变 CO₂，放出的总热量一样吗？',
    pedagogy='''V1 动态跃迁: 切换路径时能量台阶与放热箭头动态切换
// PEDAGOGY V2 表征桥接: 能量图、热化学方程式与 ΔH 读数同步
// PEDAGOGY V4 信号聚焦: 蓝色=一步路径、青绿=两步路径、红色=ΔH 标注
// PEDAGOGY V7 单一认知动作: 累积（分步反应热相加）
// PEDAGOGY V8 概念反馈: 揭示“反应热只与始态、终态有关，与途径无关”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">路径一：C→CO₂</div><div class="stat-val" id="h1" style="color:var(--blue)">−393.5 kJ/mol</div></div>
    <div class="stat"><div class="stat-lbl">路径二：C→CO</div><div class="stat-val" id="h2" style="color:var(--teal)">−110.5 kJ/mol</div></div>
    <div class="stat"><div class="stat-lbl">CO→CO₂</div><div class="stat-val" id="h3" style="color:var(--teal)">−283.0 kJ/mol</div></div>
    <div class="stat"><div class="stat-lbl">两步之和</div><div class="stat-val" id="hs" style="color:var(--amber)">−393.5 kJ/mol</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">展示路径</span><span class="ctrl-val" id="pV">两条路径对比</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-p="both">两条路径对比</button>
        <button class="btn" data-p="one">只看一步</button>
        <button class="btn" data-p="two">只看两步</button>
      </div>
    </div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, path = 'both';
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const L = 70, R = W - 40, top = 56, bot = 310;
  // 能量轴
  const y = e => bot - (bot - top) * e / 420; // 能量 0~420 kJ/mol 放热向下
  const eStart = 393.5, eCO = 283.0, eEnd = 0;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(40, top); ctx.lineTo(40, bot); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.save(); ctx.translate(22, (top + bot) / 2); ctx.rotate(-Math.PI / 2); ctx.textAlign = 'center'; ctx.fillText('能量（相对值）', 0, 0); ctx.restore();
  // 三条能级平台
  const levels = [
    {e: eStart, label: 'C(s) + O₂(g)', x0: L, x1: L + 150},
    {e: eCO, label: 'CO(g) + ½O₂(g)', x0: L + 190, x1: L + 340},
    {e: eEnd, label: 'CO₂(g)', x0: R - 150, x1: R}
  ];
  levels.forEach((lv, i) => {
    ctx.strokeStyle = i === 0 ? C.blue : i === 1 ? C.amber : C.teal; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(lv.x0, y(lv.e)); ctx.lineTo(lv.x1, y(lv.e)); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText(lv.label, (lv.x0 + lv.x1) / 2, y(lv.e) - 6);
  });
  // 一步路径（C+O₂ → CO₂）
  if(path === 'both' || path === 'one'){
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.setLineDash(path === 'both' ? [6, 4] : []);
    ctx.beginPath(); ctx.moveTo(L + 100, y(eStart)); ctx.lineTo(L + 100, y(eEnd)); ctx.lineTo(R - 80, y(eEnd)); ctx.stroke(); ctx.setLineDash([]);
    arrow(ctx, L + 100, y(eStart), L + 100, y(eEnd), C.blue, 2.5, 9);
    ctx.fillStyle = C.blue; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('ΔH₁ = −393.5 kJ/mol', L + 112, (y(eStart) + y(eEnd)) / 2);
  }
  // 两步路径（C→CO→CO₂）
  if(path === 'both' || path === 'two'){
    const x2 = L + 250;
    arrow(ctx, L + 220, y(eStart), L + 220, y(eCO), C.teal, 2.5, 9);
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('ΔH₂ = −110.5', L + 230, (y(eStart) + y(eCO)) / 2 - 8);
    arrow(ctx, L + 300, y(eCO), L + 300, y(eEnd), C.teal, 2.5, 9);
    ctx.fillText('ΔH₃ = −283.0', L + 310, (y(eCO) + y(eEnd)) / 2);
  }
  // 结论条
  ctx.fillStyle = C.tealL; rr(ctx, 60, 16, W - 120, 30, 8); ctx.fill();
  ctx.fillStyle = C.teal; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('ΔH₁ = ΔH₂ + ΔH₃ = −110.5 + (−283.0) = −393.5 kJ/mol', W / 2, 31);
}
function update(){
  const h1 = -393.5, h2 = -110.5, h3 = -283.0;
  $('h1').textContent = '−393.5 kJ/mol';
  $('h2').textContent = '−110.5 kJ/mol';
  $('h3').textContent = '−283.0 kJ/mol';
  $('hs').textContent = (h2 + h3).toFixed(1) + ' kJ/mol';
  $('pV').textContent = path === 'both' ? '两条路径对比' : path === 'one' ? '只看一步' : '只看两步';
  $('fb').innerHTML = '热化学方程式：① C(s)+O₂(g)=CO₂(g) ΔH₁=−393.5 kJ/mol；② C(s)+½O₂(g)=CO(g) ΔH₂=−110.5 kJ/mol；③ CO(g)+½O₂(g)=CO₂(g) ΔH₃=−283.0 kJ/mol。' +
    ' <b>盖斯定律</b>：反应热只与始态和终态有关，与反应途径无关，所以 <b>ΔH₁ = ΔH₂ + ΔH₃ = −393.5 kJ/mol</b>。ΔH 为负表示放热，为正表示吸热。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
document.querySelectorAll('[data-p]').forEach(b => b.addEventListener('click', () => {
  path = b.dataset.p; document.querySelectorAll('[data-p]').forEach(x => x.classList.toggle('active', x === b)); update(); draw();
}));
$('resetBtn').addEventListener('click', () => {
  path = 'both'; document.querySelectorAll('[data-p]').forEach(x => x.classList.toggle('active', x.dataset.p === 'both')); update(); draw();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/合并同类项归类器.html', name='合并同类项归类器',
                  note='盖斯定律就是把热化学方程式当“等式”相加减、合并同类项，ΔH 也跟着相加减'),
    explain=dict(
        principle='反应热（焓变）ΔH 只与反应体系的始态和终态有关，与反应途径无关（盖斯定律）。放热反应 ΔH<0，吸热反应 ΔH>0。热化学方程式可以像代数式一样相加减。',
        howto='切换“两条路径对比 / 只看一步 / 只看两步”，观察能量台阶与 ΔH 箭头，核对 ΔH₂+ΔH₃ 是否等于 ΔH₁。',
        conclusion='C 直接燃烧生成 CO₂ 放热 393.5 kJ/mol；先变 CO 放热 110.5 kJ/mol，CO 再燃烧放热 283.0 kJ/mol，两步之和也是 393.5 kJ/mol，始态与终态相同，总反应热相同。',
        pitfall='热化学方程式的化学计量数改变，ΔH 数值同比例改变；ΔH 与反应条件（温度、压强）有关，与是否用催化剂无关；ΔH 的正负不能漏写，单位 kJ/mol 是指按方程式计量数反应的能量变化。',
    ),
))

# ───────────────────────── 3. 钠及其化合物实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/钠及其化合物实验室.html',
    title='钠及其化合物实验室',
    subject='化学', grade='高中', topic='钠及其化合物', difficulty='中', priority='A', cognitive='模拟',
    desc='观察钠与水、氧气反应及过氧化钠的性质，认识钠的活泼性',
    sub='一小块钠投入滴有酚酞的水中，为什么会浮、熔、游、响、红？',
    pedagogy='''V1 动态跃迁: 钠球在水面游动、熔化成球、溶液变红的过程动态呈现
// PEDAGOGY V2 表征桥接: 实验现象、方程式与性质结论同步
// PEDAGOGY V4 信号聚焦: 钠（银白）、氢气气泡（蓝）、酚酞变红（红）
// PEDAGOGY V7 单一认知动作: 模拟（钠及其化合物的性质）
// PEDAGOGY V8 概念反馈: 揭示“浮、熔、游、响、红”对应的性质''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">实验</div><div class="stat-val" id="expS" style="color:var(--blue)">钠与水</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phS">浮、熔、游、响、红</div></div>
    <div class="stat"><div class="stat-lbl">化学方程式</div><div class="stat-val" id="eqS" style="color:var(--teal)">2Na+2H₂O=2NaOH+H₂↑</div></div>
    <div class="stat"><div class="stat-lbl">结论</div><div class="stat-val" id="ccS" style="color:var(--amber)">钠很活泼</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn active" data-e="water">钠与水</button>
    <button class="btn" data-e="o2">钠在空气中燃烧</button>
    <button class="btn" data-e="na2o2h2o">Na₂O₂ 与水</button>
    <button class="btn" data-e="na2o2co2">Na₂O₂ 与 CO₂</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, exp = 'water', t = 0, last = 0;
const EXPS = {
  water: {name: '钠与水', phen: '浮、熔、游、响、红', eq: '2Na + 2H₂O = 2NaOH + H₂↑', cc: '钠很活泼，密度比水小、熔点低', color: '#fff'},
  o2: {name: '钠在空气中燃烧', phen: '剧烈燃烧，黄色火焰，生成淡黄色固体', eq: '2Na + O₂ --△--> Na₂O₂', cc: '常温生成 Na₂O（白色），点燃生成 Na₂O₂（淡黄色）', color: '#f5e6a8'},
  na2o2h2o: {name: 'Na₂O₂ 与水', phen: '剧烈反应，产生大量气泡，放出热量', eq: '2Na₂O₂ + 2H₂O = 4NaOH + O₂↑', cc: 'Na₂O₂ 与水反应放 O₂，可作供氧剂', color: '#eef4fb'},
  na2o2co2: {name: 'Na₂O₂ 与 CO₂', phen: '淡黄色固体逐渐变白，生成 O₂', eq: '2Na₂O₂ + 2CO₂ = 2Na₂CO₃ + O₂', cc: '用于呼吸面具、潜水艇供氧', color: '#f5e6a8'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const info = EXPS[exp];
  const cx = W / 2;
  if(exp === 'water'){
    // 烧杯 + 水 + 钠球游动
    const bx = cx - 110, by = 110, bw = 220, bh = 150;
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
    ctx.fillStyle = 'rgba(201,74,74,.16)'; ctx.fillRect(bx + 3, by + 36, bw - 6, bh - 38);
    // 钠球
    const sx = cx + Math.sin(t * 2.2) * 46, sy = by + 34 + Math.sin(t * 5) * 3;
    ctx.fillStyle = '#d8d8d8'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(sx, sy, 10, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    // 气泡
    for(let i = 0; i < 12; i++){
      const ph = (t * 0.9 + i * 0.29) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.55)';
      ctx.beginPath(); ctx.arc(sx + Math.sin(i * 2 + t * 4) * 8, sy + 8 + ph * 60, 2 + (i % 2), 0, Math.PI * 2); ctx.fill();
    }
    // 酚酞红晕
    ctx.fillStyle = 'rgba(201,74,74,.35)'; ctx.beginPath(); ctx.arc(sx, sy + 6, 22 + Math.sin(t * 3) * 3, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('滴有酚酞的水（变红）', cx, by + bh + 12);
    ctx.fillText('浮 · 熔 · 游 · 响 · 红', cx, by + bh + 32);
  } else if(exp === 'o2'){
    // 坩埚 + 黄色火焰 + 淡黄色固体
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - 70, 190); ctx.lineTo(cx - 50, 250); ctx.lineTo(cx + 50, 250); ctx.lineTo(cx + 70, 190); ctx.stroke();
    ctx.fillStyle = '#f5e6a8'; ctx.beginPath(); ctx.ellipse(cx, 236, 34, 10, 0, 0, Math.PI * 2); ctx.fill();
    const fl = 0.7 + Math.sin(t * 8) * 0.25;
    ctx.fillStyle = 'rgba(255,200,60,.9)'; ctx.beginPath(); ctx.ellipse(cx, 190, 26, 46 * fl, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(255,240,180,.9)'; ctx.beginPath(); ctx.ellipse(cx, 196, 12, 24 * fl, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('黄色火焰，生成淡黄色 Na₂O₂', cx, 270);
  } else {
    // 集气瓶/烧杯 + 气泡
    const bx = cx - 80, by = 100, bw = 160, bh = 150;
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
    ctx.fillStyle = exp === 'na2o2h2o' ? 'rgba(42,92,143,.14)' : 'rgba(42,92,143,.08)';
    ctx.fillRect(bx + 3, by + 40, bw - 6, bh - 42);
    // 固体
    ctx.fillStyle = exp === 'na2o2co2' ? '#f5e6a8' : '#f0e2a0';
    ctx.beginPath(); ctx.ellipse(cx, by + bh - 16, 40, 12, 0, 0, Math.PI * 2); ctx.fill();
    for(let i = 0; i < 16; i++){
      const ph = (t * 0.9 + i * 0.23) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.55)';
      ctx.beginPath(); ctx.arc(cx - 44 + (i * 17) % 88, by + bh - 18 - ph * 100, 2.5 + (i % 3), 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(exp === 'na2o2h2o' ? 'Na₂O₂ 与水：产生大量气泡（O₂）' : 'Na₂O₂ 与 CO₂：淡黄色固体变白，放出 O₂', cx, by + bh + 14);
  }
}
function update(){
  const info = EXPS[exp];
  $('expS').textContent = info.name;
  $('phS').textContent = info.phen;
  $('eqS').textContent = info.eq;
  $('ccS').textContent = info.cc.split('，')[0];
  let extra = {
    water: '“浮”说明钠密度比水小；“熔”说明反应放热且钠熔点低；“游、响”说明产生气体 H₂ 并推动钠球游动；“红”说明生成了碱 NaOH 使酚酞变红。',
    o2: '钠在常温下与 O₂ 反应生成白色 Na₂O：4Na+O₂=2Na₂O；点燃时生成淡黄色 Na₂O₂：2Na+O₂→Na₂O₂（条件点燃）。',
    na2o2h2o: 'Na₂O₂ 中氧为 −1 价，与水反应时一部分升为 0 价（O₂）、一部分降为 −2 价（NaOH），是歧化反应；每生成 1 mol O₂ 转移 2 mol 电子。',
    na2o2co2: 'Na₂O₂ 与 CO₂ 反应生成 Na₂CO₃ 和 O₂，相同条件下消耗 CO₂ 与生成 O₂ 的体积比为 2:1，因此可用于供氧。'
  }[exp];
  $('fb').innerHTML = '<b>' + info.name + '</b>：' + info.phen + '。方程式：<b>' + info.eq + '</b>。' + extra;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-e]').forEach(b => b.addEventListener('click', () => {
  exp = b.dataset.e; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  exp = 'water'; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x.dataset.e === 'water')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='钠是活泼金属，原子最外层只有 1 个电子，易失去电子表现强还原性：与水反应 2Na+2H₂O=2NaOH+H₂↑；常温与 O₂ 生成 Na₂O（4Na+O₂=2Na₂O），点燃生成 Na₂O₂（2Na+O₂→Na₂O₂）；Na₂O₂ 与 H₂O、CO₂ 反应均放出 O₂。',
        howto='依次选择“钠与水”“钠在空气中燃烧”“Na₂O₂ 与水”“Na₂O₂ 与 CO₂”，观察实验现象、方程式与结论；钠与水实验注意看钠球浮熔游响与酚酞变红。',
        conclusion='钠与水“浮、熔、游、响、红”；Na₂O₂ 是淡黄色固体，与 H₂O 反应 2Na₂O₂+2H₂O=4NaOH+O₂↑，与 CO₂ 反应 2Na₂O₂+2CO₂=2Na₂CO₃+O₂，可作供氧剂。',
        pitfall='钠着火不能用水或 CO₂ 灭火（会生成 H₂/O₂ 加剧燃烧），应用干燥沙土扑灭；Na₂O₂ 中氧元素为 −1 价，不是 −2 价；Na₂O₂ 与 H₂O 反应中 Na₂O₂ 既是氧化剂又是还原剂；钠保存在煤油中。',
    ),
))

# ───────────────────────── 4. 铝及其化合物实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/铝及其化合物实验室.html',
    title='铝及其化合物实验室',
    subject='化学', grade='高中', topic='铝及其化合物', difficulty='中', priority='A', cognitive='模拟',
    desc='观察铝与酸、碱反应以及氢氧化铝的两性溶解',
    sub='铝既能溶于盐酸又能溶于氢氧化钠溶液？氢氧化铝也是这样吗？',
    pedagogy='''V1 动态跃迁: 固体溶解与气泡产生的过程动态呈现
// PEDAGOGY V2 表征桥接: 试管现象、方程式与“两性”结论同步
// PEDAGOGY V4 信号聚焦: 白色 Al(OH)₃ 溶解、蓝色气泡（H₂）
// PEDAGOGY V7 单一认知动作: 模拟（铝及氢氧化铝的两性）
// PEDAGOGY V8 概念反馈: 揭示“Al 和 Al(OH)₃ 都能与强酸、强碱反应”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">实验</div><div class="stat-val" id="expS" style="color:var(--blue)">Al + 盐酸</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phS">固体溶解，产生大量气泡</div></div>
    <div class="stat"><div class="stat-lbl">化学方程式</div><div class="stat-val" id="eqS" style="color:var(--teal)">2Al+6HCl=2AlCl₃+3H₂↑</div></div>
    <div class="stat"><div class="stat-lbl">体现性质</div><div class="stat-val" id="ccS" style="color:var(--amber)">铝与酸反应</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn active" data-e="alhcl">Al + 盐酸</button>
    <button class="btn" data-e="alnaoh">Al + NaOH 溶液</button>
    <button class="btn" data-e="alohhcl">Al(OH)₃ + 盐酸</button>
    <button class="btn" data-e="alohnaoh">Al(OH)₃ + NaOH</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, exp = 'alhcl', t = 0, last = 0;
const EXPS = {
  alhcl: {name: 'Al + 盐酸', phen: '铝片表面产生大量气泡，固体逐渐溶解', eq: '2Al + 6HCl = 2AlCl₃ + 3H₂↑', cc: '铝与酸反应放出 H₂', solid: '#c9c9c9', gas: true, dissolve: true, col: 'rgba(42,92,143,.15)'},
  alnaoh: {name: 'Al + NaOH 溶液', phen: '铝片溶解，产生大量气泡', eq: '2Al + 2NaOH + 2H₂O = 2NaAlO₂ + 3H₂↑', cc: '铝也能与强碱反应放出 H₂', solid: '#c9c9c9', gas: true, dissolve: true, col: 'rgba(42,92,143,.15)'},
  alohhcl: {name: 'Al(OH)₃ + 盐酸', phen: '白色固体逐渐溶解，溶液变澄清', eq: 'Al(OH)₃ + 3HCl = AlCl₃ + 3H₂O', cc: 'Al(OH)₃ 溶于强酸', solid: '#ffffff', gas: false, dissolve: true, col: 'rgba(42,92,143,.12)'},
  alohnaoh: {name: 'Al(OH)₃ + NaOH', phen: '白色固体逐渐溶解，溶液变澄清', eq: 'Al(OH)₃ + NaOH = NaAlO₂ + 2H₂O', cc: 'Al(OH)₃ 溶于强碱（两性）', solid: '#ffffff', gas: false, dissolve: true, col: 'rgba(42,92,143,.12)'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const info = EXPS[exp], cx = W / 2, ty = 56, tw = 130, th = 180;
  // 试管
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(cx - tw / 2, ty); ctx.lineTo(cx - tw / 2, ty + th); ctx.quadraticCurveTo(cx - tw / 2, ty + th + 22, cx - tw / 2 + 22, ty + th + 22);
  ctx.lineTo(cx + tw / 2 - 22, ty + th + 22); ctx.quadraticCurveTo(cx + tw / 2, ty + th + 22, cx + tw / 2, ty + th); ctx.lineTo(cx + tw / 2, ty); ctx.stroke();
  // 液体
  ctx.fillStyle = info.col; ctx.fillRect(cx - tw / 2 + 3, ty + 50, tw - 6, th + 18 - 50);
  // 固体（逐渐溶解）
  const remain = Math.max(0.05, 1 - (t % 6) / 5);
  ctx.fillStyle = info.solid; ctx.strokeStyle = info.solid === '#ffffff' ? C.ink3 : 'transparent'; ctx.lineWidth = 1;
  if(exp.startsWith('aloh')) ctx.fillStyle = 'rgba(255,255,255,' + (0.4 + remain * 0.6) + ')';
  for(let i = 0; i < 14; i++){
    const bx = cx - 40 + (i * 13) % 80, by = ty + th - 10 - (i % 4) * 7;
    ctx.beginPath(); ctx.arc(bx, by, 4 * remain + 1.5, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  }
  // 气泡
  if(info.gas){
    for(let i = 0; i < 18; i++){
      const ph = (t * 0.8 + i * 0.27) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.55)';
      ctx.beginPath(); ctx.arc(cx - 46 + (i * 17) % 92, ty + th - 6 - ph * 120, 2.5 + (i % 3), 0, Math.PI * 2); ctx.fill();
    }
  }
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(info.name, cx, ty + th + 36);
  // 两性示意
  ctx.fillStyle = C.blue; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('Al(OH)₃ + 强酸 → 盐 + 水', 24, 120);
  ctx.fillText('Al(OH)₃ + 强碱 → 偏铝酸盐 + 水', 24, 148);
  ctx.fillStyle = C.teal; ctx.fillText('两性氢氧化物', 24, 190);
}
function update(){
  const info = EXPS[exp];
  $('expS').textContent = info.name;
  $('phS').textContent = info.phen;
  $('eqS').textContent = info.eq;
  $('ccS').textContent = info.cc;
  $('fb').innerHTML = '<b>' + info.name + '</b>：' + info.phen + '。方程式：<b>' + info.eq + '</b>。' +
    (exp === 'alhcl' || exp === 'alnaoh'
      ? ' 铝既能与强酸反应又能与强碱反应放出 H₂，说明铝具有两性；铝表面致密氧化膜 Al₂O₃ 也既能溶于酸又能溶于强碱。'
      : ' Al(OH)₃ 是<b>两性氢氧化物</b>：既能溶于强酸生成 Al³⁺，又能溶于强碱生成 AlO₂⁻，但不溶于弱酸（如碳酸）和弱碱（如氨水）。实验室制 Al(OH)₃ 用铝盐与氨水：Al³⁺+3NH₃·H₂O=Al(OH)₃↓+3NH₄⁺。');
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-e]').forEach(b => b.addEventListener('click', () => {
  exp = b.dataset.e; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  exp = 'alhcl'; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x.dataset.e === 'alhcl')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='铝既能与强酸反应（2Al+6HCl=2AlCl₃+3H₂↑），又能与强碱溶液反应（2Al+2NaOH+2H₂O=2NaAlO₂+3H₂↑）；Al(OH)₃ 是两性氢氧化物：溶于强酸 Al(OH)₃+3HCl=AlCl₃+3H₂O，溶于强碱 Al(OH)₃+NaOH=NaAlO₂+2H₂O。',
        howto='依次点 Al+盐酸、Al+NaOH 溶液、Al(OH)₃+盐酸、Al(OH)₃+NaOH，观察试管内固体溶解、气泡与方程式。',
        conclusion='铝和 Al(OH)₃ 都能与强酸、强碱反应；Al(OH)₃ 是两性氢氧化物，不溶于弱酸（碳酸）和弱碱（氨水）；Al₂O₃ 也是两性氧化物。',
        pitfall='铝与 NaOH 溶液反应中，氧化剂是 H₂O 而不是 NaOH（电子转移：Al 失电子，H₂O 中 H 得电子）；Al(OH)₃ 不溶于氨水，所以实验室用铝盐+氨水制取；铝制餐具不宜长期存放酸性或碱性食物。',
    ),
))

# ───────────────────────── 5. 铁及其化合物实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/铁及其化合物实验室.html',
    title='铁及其化合物实验室',
    subject='化学', grade='高中', topic='铁及其化合物', difficulty='中', priority='A', cognitive='变换',
    desc='观察 Fe²⁺ 与 Fe³⁺ 的相互转化与检验，认识铁的变价',
    sub='向 FeCl₂ 溶液滴加氯水，再滴 KSCN，颜色会怎样变？',
    pedagogy='''V1 动态跃迁: 溶液颜色随试剂加入连续变化（浅绿→棕黄→血红）
// PEDAGOGY V2 表征桥接: 溶液颜色、离子方程式与检验结论同步
// PEDAGOGY V4 信号聚焦: 浅绿（Fe²⁺）、棕黄（Fe³⁺）、血红（Fe(SCN)₃）
// PEDAGOGY V7 单一认知动作: 变换（Fe²⁺ ⇌ Fe³⁺ 的相互转化）
// PEDAGOGY V8 概念反馈: 揭示“Fe²⁺ 有还原性、Fe³⁺ 有氧化性，KSCN 检验 Fe³⁺”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">实验</div><div class="stat-val" id="expS" style="color:var(--blue)">FeCl₂ + 氯水</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phS">浅绿色变为棕黄色</div></div>
    <div class="stat"><div class="stat-lbl">离子方程式</div><div class="stat-val" id="eqS" style="color:var(--teal)">2Fe²⁺+Cl₂=2Fe³⁺+2Cl⁻</div></div>
    <div class="stat"><div class="stat-lbl">结论</div><div class="stat-val" id="ccS" style="color:var(--amber)">Fe²⁺ 被氧化</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn active" data-e="ox">FeCl₂ + 氯水</button>
    <button class="btn" data-e="red">FeCl₃ + 铁粉</button>
    <button class="btn" data-e="scn">FeCl₃ + KSCN</button>
    <button class="btn" data-e="oh">FeSO₄ + NaOH</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, exp = 'ox', t = 0, last = 0;
const EXPS = {
  ox: {name: 'FeCl₂ + 氯水', phen: '浅绿色溶液变为棕黄色', from: 'rgba(155,196,160,.55)', to: 'rgba(196,150,70,.65)', eq: '2Fe²⁺ + Cl₂ = 2Fe³⁺ + 2Cl⁻', cc: 'Fe²⁺ 有还原性，被 Cl₂ 氧化为 Fe³⁺'},
  red: {name: 'FeCl₃ + 铁粉', phen: '棕黄色溶液变为浅绿色', from: 'rgba(196,150,70,.65)', to: 'rgba(155,196,160,.55)', eq: '2Fe³⁺ + Fe = 3Fe²⁺', cc: 'Fe³⁺ 有氧化性，被 Fe 还原为 Fe²⁺'},
  scn: {name: 'FeCl₃ + KSCN', phen: '溶液变为血红色', from: 'rgba(196,150,70,.65)', to: 'rgba(190,40,40,.75)', eq: 'Fe³⁺ + 3SCN⁻ = Fe(SCN)₃（红色）', cc: 'KSCN 遇 Fe³⁺ 变红，用于检验 Fe³⁺'},
  oh: {name: 'FeSO₄ + NaOH', phen: '白色沉淀迅速变灰绿，最后变红褐色', from: 'rgba(155,196,160,.55)', to: 'rgba(160,70,35,.85)', eq: 'Fe²⁺+2OH⁻=Fe(OH)₂↓；4Fe(OH)₂+O₂+2H₂O=4Fe(OH)₃', cc: 'Fe(OH)₂ 易被 O₂ 氧化为红褐色 Fe(OH)₃'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const info = EXPS[exp], cx = W / 2, ty = 56, tw = 130, th = 180;
  // 试管
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(cx - tw / 2, ty); ctx.lineTo(cx - tw / 2, ty + th); ctx.quadraticCurveTo(cx - tw / 2, ty + th + 22, cx - tw / 2 + 22, ty + th + 22);
  ctx.lineTo(cx + tw / 2 - 22, ty + th + 22); ctx.quadraticCurveTo(cx + tw / 2, ty + th + 22, cx + tw / 2, ty + th); ctx.lineTo(cx + tw / 2, ty); ctx.stroke();
  // 溶液颜色插值
  const k = (t % 6) / 5;
  const mix = (a, b, kk) => {
    const pa = a.match(/[\d.]+/g).map(Number), pb = b.match(/[\d.]+/g).map(Number);
    return 'rgba(' + pa.slice(0, 3).map((x, i) => x + (pb[i] - x) * kk).join(',') + ',' + (pa[3] + (pb[3] - pa[3]) * kk).toFixed(2) + ')';
  };
  ctx.fillStyle = mix(info.from, info.to, Math.min(1, k * 1.4));
  ctx.fillRect(cx - tw / 2 + 3, ty + 46, tw - 6, th + 18 - 46);
  if(exp === 'oh'){
    // 沉淀（白→灰绿→红褐）
    const pc = k < 0.25 ? 'rgba(255,255,255,.95)' : k < 0.55 ? 'rgba(140,160,130,.9)' : 'rgba(160,70,35,.9)';
    ctx.fillStyle = pc;
    for(let i = 0; i < 18; i++){
      ctx.beginPath(); ctx.arc(cx - 40 + (i * 13) % 80, ty + th - 6 - (i % 3) * 5, 4.5, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 滴管
  ctx.fillStyle = C.ink3; rr(ctx, cx - 5, 14, 10, 34, 4); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.beginPath(); ctx.arc(cx, ty + 30, 3, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(info.name, cx, ty + th + 36);
  // 左侧颜色说明
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('Fe²⁺：浅绿色', 24, 100);
  ctx.fillText('Fe³⁺：棕黄色', 24, 124);
  ctx.fillText('Fe(SCN)₃：血红色', 24, 148);
  ctx.fillText('Fe(OH)₂：白色 → 灰绿 → 红褐', 24, 172);
}
function update(){
  const info = EXPS[exp];
  $('expS').textContent = info.name;
  $('phS').textContent = info.phen;
  $('eqS').textContent = info.eq;
  $('ccS').textContent = info.cc;
  $('fb').innerHTML = '<b>' + info.name + '</b>：' + info.phen + '。' + (exp === 'oh' ? '反应：' : '离子方程式：') + '<b>' + info.eq + '</b>。' + info.cc +
    '。Fe²⁺ 与 Fe³⁺ 的转化：Fe²⁺ 遇强氧化剂（Cl₂、H₂O₂、HNO₃）变 Fe³⁺；Fe³⁺ 遇还原剂（Fe、Cu、I⁻）变 Fe²⁺。检验 Fe²⁺：先加 KSCN 不变红，再加氯水（或 H₂O₂）变红。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-e]').forEach(b => b.addEventListener('click', () => {
  exp = b.dataset.e; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  exp = 'ox'; t = 0;
  document.querySelectorAll('[data-e]').forEach(x => x.classList.toggle('active', x.dataset.e === 'ox')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='铁有 +2、+3 两种常见价态：Fe²⁺ 有还原性，易被 Cl₂、H₂O₂、O₂ 等氧化为 Fe³⁺（2Fe²⁺+Cl₂=2Fe³⁺+2Cl⁻）；Fe³⁺ 有氧化性，可被 Fe、Cu 等还原为 Fe²⁺（2Fe³⁺+Fe=3Fe²⁺、2Fe³⁺+Cu=2Fe²⁺+Cu²⁺）。Fe³⁺ 遇 KSCN 变血红色，用于检验 Fe³⁺。',
        howto='依次点四个实验，观察溶液颜色变化（浅绿→棕黄→血红→红褐色沉淀）与离子方程式。',
        conclusion='Fe²⁺ 浅绿色、Fe³⁺ 棕黄色；氯水把 Fe²⁺ 氧化成 Fe³⁺；铁粉把 Fe³⁺ 还原成 Fe²⁺；KSCN 检验 Fe³⁺ 变红；Fe(OH)₂ 白色沉淀迅速被氧化为灰绿最终红褐色 Fe(OH)₃。',
        pitfall='Fe³⁺ 与 KSCN 生成的是配合物 Fe(SCN)₃ 不是沉淀；Fe²⁺ 检验不能直接加 KSCN（不变红），要先加 KSCN 不变红再加氧化剂变红；Fe 与 Cl₂ 反应生成 FeCl₃（不是 FeCl₂），Fe 与盐酸反应生成 FeCl₂；保存 FeSO₄ 溶液要加少量铁粉防氧化。',
    ),
))
