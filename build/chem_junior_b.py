# -*- coding: utf-8 -*-
"""化学 · 初中（下）：溶液浓度、酸碱性与 pH、金属活动性顺序。"""

TOOLS = []

# ───────────────────────── 5. 溶液浓度实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/溶液浓度实验室.html',
    title='溶液浓度实验室',
    subject='化学', grade='初中', topic='溶液', difficulty='中', priority='A', cognitive='比较',
    desc='调节水的质量与加入溶质的质量，观察溶解、饱和与溶质质量分数的变化，理解饱和溶液与质量分数',
    sub='往水里加盐，看溶液颜色、溶质质量分数和饱和状态怎样变化',
    pedagogy='''V1 动态跃迁: 溶质质量变化→质量分数与饱和状态实时变化
// PEDAGOGY V2 表征桥接: 烧杯、溶质颗粒、质量分数数值同步更新
// PEDAGOGY V5 操作先于符号: 先加溶质观察，再由反馈归纳 w=m质/m液×100%
// PEDAGOGY V7 单一认知动作: 比较（比较不饱和与饱和溶液）
// PEDAGOGY V8 概念反馈: 揭示"饱和后继续加溶质，质量分数不再增大"''',
    mathlink=dict(href='../../数学/小学/百分数折扣模拟器.html', name='百分数折扣模拟器',
                  note='溶质质量分数就是百分数：部分量 ÷ 总量 × 100%'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">溶解的溶质</div><div class="stat-val" id="msStat" style="color:var(--blue)">20 g</div></div>
    <div class="stat"><div class="stat-lbl">溶剂（水）</div><div class="stat-val" id="mwStat" style="color:var(--ink)">100 g</div></div>
    <div class="stat"><div class="stat-lbl">溶液质量</div><div class="stat-val" id="mtStat" style="color:var(--ink)">120 g</div></div>
    <div class="stat"><div class="stat-lbl">溶质质量分数</div><div class="stat-val" id="wStat" style="color:var(--teal)">16.7%</div></div>
    <div class="stat"><div class="stat-lbl">状态</div><div class="stat-val" id="stStat" style="font-size:15px;color:var(--teal)">不饱和</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">水的质量</span><span class="ctrl-val" id="mwLbl">100 g</span></div>
      <input type="range" id="mwSl" min="50" max="200" step="5" value="100">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">加入溶质的质量</span><span class="ctrl-val" id="msLbl">20 g</span></div>
      <input type="range" id="msSl" min="0" max="80" step="1" value="20">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">20°C 时该物质的溶解度为 36 g / 100 g 水（如氯化钠）；溶液质量 = 溶质 + 溶剂</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const mwSl = document.getElementById('mwSl'), msSl = document.getElementById('msSl');
const S = 36; // g / 100g 水

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const mw = +mwSl.value, ms = +msSl.value;
  const maxDiss = S * mw / 100;
  const dissolved = Math.min(ms, maxDiss);
  const extra = ms - dissolved;
  const total = mw + dissolved;
  const w = dissolved / total * 100;
  const sat = ms >= maxDiss - 1e-6 && ms > 0;

  const bx0 = W * 0.26, bx1 = W * 0.74, bTop = 66, bBot = 360;
  const volH = Math.min(250, 60 + total * 0.95);
  const surface = bBot - volH;
  const alpha = 0.08 + Math.min(0.32, w / 100 * 1.3);
  ctx.fillStyle = `rgba(42,92,143,${alpha})`;
  ctx.fillRect(bx0 + 5, surface, bx1 - bx0 - 10, bBot - surface - 4);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(bx0 + 5, surface); ctx.lineTo(bx1 - 5, surface); ctx.stroke();
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();

  const dots = Math.round(dissolved * 1.1);
  for(let i = 0; i < dots; i++){
    const px = bx0 + 14 + ((i * 73) % 1000) / 1000 * (bx1 - bx0 - 28);
    const py = surface + 12 + ((i * 137) % 1000) / 1000 * (bBot - surface - 26);
    ctx.fillStyle = 'rgba(255,255,255,0.85)';
    ctx.beginPath(); ctx.arc(px, py, 2.4, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(42,92,143,0.55)';
    ctx.beginPath(); ctx.arc(px, py, 1.2, 0, Math.PI * 2); ctx.fill();
  }
  if(extra > 0.5){
    const n = Math.min(40, Math.ceil(extra * 0.7));
    for(let i = 0; i < n; i++){
      const row = Math.floor(i / 12), col = i % 12;
      const px = W / 2 - 55 + col * 10 + (row % 2) * 5;
      const py = bBot - 8 - row * 7;
      ctx.fillStyle = C.amber;
      ctx.beginPath(); ctx.arc(px, py, 4.2, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = C.amber; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('未溶解 ' + fx(extra, 0) + ' g', bx1 + 8, bBot - 14);
  }
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('溶液（' + fx(w, 1) + '%）', W / 2, surface - 6);

  document.getElementById('msStat').textContent = fx(dissolved, 0) + ' g';
  document.getElementById('mwStat').textContent = mw + ' g';
  document.getElementById('mtStat').textContent = fx(total, 0) + ' g';
  document.getElementById('wStat').textContent = fx(w, 1) + '%';
  document.getElementById('stStat').textContent = sat ? '饱和' : '不饱和';
  document.getElementById('stStat').style.color = sat ? C.amber : C.teal;
  document.getElementById('mwLbl').textContent = mw + ' g';
  document.getElementById('msLbl').textContent = ms + ' g';

  const fb = document.getElementById('fb');
  if(sat){
    fb.innerHTML = `溶液质量 = 溶质 + 溶剂 = ${fx(dissolved, 0)} + ${mw} = <b>${fx(total, 0)} g</b>，溶质质量分数 = ${fx(dissolved, 0)}/${fx(total, 0)} × 100% = <b>${fx(w, 1)}%</b>。已达到<b>饱和</b>：20°C 时 100 g 水最多溶解 ${S} g 该物质，多加的 ${fx(extra, 0)} g 不再溶解，质量分数不再增大。`;
  } else {
    fb.innerHTML = `溶液质量 = 溶质 + 溶剂 = ${fx(dissolved, 0)} + ${mw} = <b>${fx(total, 0)} g</b>，溶质质量分数 = ${fx(dissolved, 0)}/${fx(total, 0)} × 100% = <b>${fx(w, 1)}%</b>。还能继续溶解溶质，是不饱和溶液；溶质质量分数 = 溶质质量 ÷ 溶液质量 × 100%，溶液质量 = 溶质 + 溶剂。`;
  }
}

[mwSl, msSl].forEach(s => s.addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => { mwSl.value = '100'; msSl.value = '20'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 6. 酸碱性与 pH 实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/酸碱性与pH实验室.html',
    title='酸碱性与 pH 实验室',
    subject='化学', grade='初中', topic='酸和碱', difficulty='中', priority='A', cognitive='变换',
    desc='向氢氧化钠溶液中逐滴加入盐酸，观察 pH 变化曲线与指示剂颜色，理解中和反应与 pH 的含义',
    sub='一滴一滴加盐酸，看 pH 曲线怎样从碱性跳变到酸性，指示剂又怎样变色',
    pedagogy='''V1 动态跃迁: pH 在恰好中和时发生突变，静态表难以呈现
// PEDAGOGY V2 表征桥接: pH 刻度、烧杯颜色、滴定曲线、数值同步更新
// PEDAGOGY V5 操作先于符号: 先滴加观察变色，再由反馈归纳中和反应
// PEDAGOGY V7 单一认知动作: 变换（加入酸的体积如何控制 pH）
// PEDAGOGY V8 概念反馈: 揭示"恰好中和 pH=7，酚酞在碱性中变红"''',
    mathlink=dict(href='../../数学/高中/对数指数函数比较.html', name='对数与指数函数',
                  note='pH = −lg[H⁺]，用对数把 10⁻¹⁴ 的浓度范围压缩到 0~14'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">滴入盐酸体积</div><div class="stat-val" id="vStat" style="color:var(--blue)">0.0 mL</div></div>
    <div class="stat"><div class="stat-lbl">pH</div><div class="stat-val" id="phStat" style="color:var(--teal)">13.00</div></div>
    <div class="stat"><div class="stat-lbl">酸碱性</div><div class="stat-val" id="acidStat" style="font-size:15px">碱性</div></div>
    <div class="stat"><div class="stat-lbl">指示剂颜色</div><div class="stat-val" id="indStat" style="font-size:14px">红色</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="ctrl-head"><span class="ctrl-lbl">滴入盐酸的体积（0.1 mol/L，初始 20 mL 0.1 mol/L NaOH）</span><span class="ctrl-val" id="vLbl">0.0 mL</span></div>
      <input type="range" id="vSl" min="0" max="40" step="0.1" value="0">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" data-ind="phenol">酚酞</button>
        <button class="btn" data-ind="litmus">石蕊</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const vSl = document.getElementById('vSl');
let ind = 'phenol';

function pHat(V){
  const nOH = 2.0, nH = 0.1 * V;
  const vol = 20 + V;
  if(Math.abs(nOH - nH) < 1e-9) return 7;
  if(nOH > nH){
    const cOH = (nOH - nH) / vol;
    return 14 + Math.log10(cOH);
  }
  const cH = (nH - nOH) / vol;
  return -Math.log10(cH);
}
function pHColor(ph){
  if(ph <= 2) return '#c0392b';
  if(ph <= 4) return '#e67e22';
  if(ph <= 6) return '#f1c40f';
  if(ph <= 8) return '#27ae60';
  if(ph <= 10) return '#16a085';
  if(ph <= 12) return '#2a5c8f';
  return '#6c3483';
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const V = +vSl.value, ph = pHat(V);

  // pH 色带
  const sx0 = 34, sx1 = W - 34, sy = 38, sh = 20;
  for(let i = 0; i < 14; i++){
    const x0 = sx0 + (sx1 - sx0) * i / 14;
    const x1 = sx0 + (sx1 - sx0) * (i + 1) / 14;
    const g = ctx.createLinearGradient(x0, 0, x1, 0);
    g.addColorStop(0, pHColor(i + 0.01)); g.addColorStop(1, pHColor(i + 0.99));
    ctx.fillStyle = g; ctx.fillRect(x0, sy, x1 - x0 + 1, sh);
  }
  ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.strokeRect(sx0, sy, sx1 - sx0, sh);
  ctx.fillStyle = C.ink2; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let i = 0; i <= 14; i += 2) ctx.fillText(String(i), sx0 + (sx1 - sx0) * i / 14, sy + sh + 4);
  const mx = sx0 + (sx1 - sx0) * ph / 14;
  ctx.fillStyle = C.ink;
  ctx.beginPath(); ctx.moveTo(mx, sy - 2); ctx.lineTo(mx - 6, sy - 12); ctx.lineTo(mx + 6, sy - 12); ctx.closePath(); ctx.fill();
  ctx.fillStyle = C.ink; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('pH=' + fx(ph, 2), Math.min(sx1 - 24, Math.max(sx0 + 24, mx)), sy - 14);

  // 烧杯
  const bx0 = W * 0.33, bx1 = W * 0.67, bTop = 100, bBot = 226;
  let liq, indName;
  if(ind === 'phenol'){
    if(ph > 8.2){ liq = 'rgba(184,64,64,0.42)'; indName = '红色'; }
    else { liq = 'rgba(42,92,143,0.08)'; indName = '无色'; }
  } else {
    if(ph < 5){ liq = 'rgba(184,64,64,0.42)'; indName = '红色'; }
    else if(ph <= 8){ liq = 'rgba(123,63,158,0.32)'; indName = '紫色'; }
    else { liq = 'rgba(42,92,143,0.42)'; indName = '蓝色'; }
  }
  ctx.fillStyle = liq;
  ctx.fillRect(bx0 + 4, 124, bx1 - bx0 - 8, bBot - 124 - 4);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('NaOH 溶液 + ' + (ind === 'phenol' ? '酚酞' : '石蕊') + '（' + indName + '）', W / 2, bBot + 8);

  // 滴定曲线
  const gx0 = 50, gx1 = W - 24, gy0 = 278, gy1 = H - 38;
  const xToP = vv => gx0 + vv / 40 * (gx1 - gx0);
  const yToP = pp => gy1 - pp / 14 * (gy1 - gy0);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let vv = 0; vv <= 40; vv += 10){ ctx.beginPath(); ctx.moveTo(xToP(vv), gy0); ctx.lineTo(xToP(vv), gy1); ctx.stroke(); }
  for(let pp = 0; pp <= 14; pp += 2){ ctx.beginPath(); ctx.moveTo(gx0, yToP(pp)); ctx.lineTo(gx1, yToP(pp)); ctx.stroke(); }
  // pH=7 线
  ctx.strokeStyle = 'rgba(15,110,86,0.5)'; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(gx0, yToP(7)); ctx.lineTo(gx1, yToP(7)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let vv = 0; vv <= 40; vv += 10) ctx.fillText(String(vv), xToP(vv), gy1 + 4);
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let pp = 0; pp <= 14; pp += 2) ctx.fillText(String(pp), gx0 - 5, yToP(pp));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('pH', gx0 - 30, gy0 - 16);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('V(HCl)/mL', gx1, gy1 + 22);
  // 曲线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  ctx.beginPath();
  for(let i = 0; i <= 800; i++){
    const vv = 40 * i / 800;
    const pp = pHat(vv);
    i === 0 ? ctx.moveTo(xToP(vv), yToP(pp)) : ctx.lineTo(xToP(vv), yToP(pp));
  }
  ctx.stroke();
  ctx.fillStyle = C.teal;
  ctx.beginPath(); ctx.arc(xToP(V), yToP(ph), 5.5, 0, Math.PI * 2); ctx.fill();

  // 面板
  const acid = ph < 7 ? '酸性' : ph > 7 ? '碱性' : '中性';
  document.getElementById('vStat').textContent = fx(V, 1) + ' mL';
  document.getElementById('phStat').textContent = fx(ph, 2);
  document.getElementById('acidStat').textContent = acid;
  document.getElementById('acidStat').style.color = acid === '酸性' ? C.amber : acid === '碱性' ? C.blue : C.teal;
  document.getElementById('indStat').textContent = indName;
  document.getElementById('vLbl').textContent = fx(V, 1) + ' mL';

  let stateTip;
  if(V < 20 - 0.05) stateTip = 'NaOH 过量，OH⁻ 有剩余，溶液呈碱性。';
  else if(V > 20 + 0.05) stateTip = '盐酸过量，H⁺ 有剩余，溶液呈酸性。';
  else stateTip = '恰好完全中和，H⁺ 与 OH⁻ 恰好反应完，pH = 7。';
  document.getElementById('fb').innerHTML =
    `滴入 ${fx(V, 1)} mL 盐酸时，pH = <b>${fx(ph, 2)}</b>，溶液呈<b>${acid}</b>。${stateTip} 中和反应的实质是 H⁺ + OH⁻ = H₂O；酚酞在 pH > 8.2 时变红、酸性/中性无色，石蕊在酸性中变红、碱性中变蓝。`;
}

vSl.addEventListener('input', draw);
document.querySelectorAll('.btn[data-ind]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-ind]').forEach(x => x.classList.remove('active'));
  b.classList.add('active'); ind = b.dataset.ind; draw();
}));
document.getElementById('resetBtn').addEventListener('click', () => { vSl.value = '0'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 7. 金属活动性顺序实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/金属活动性顺序实验室.html',
    mathlink=dict(href='../../数学/初中/不等式数轴工具.html', name='不等式数轴工具',
                  note='金属活动性顺序就是按活动性大小排成的一条有序数轴'),
    title='金属活动性顺序实验室',
    subject='化学', grade='初中', topic='金属活动性顺序', difficulty='中', priority='A', cognitive='比较',
    desc='选择金属与溶液，观察能否发生置换反应，比较金属活动性强弱并验证金属活动性顺序',
    sub='把不同金属放进不同溶液里，看谁会把谁置换出来、谁又能冒出气泡',
    pedagogy='''V1 动态跃迁: 更换金属/溶液→反应现象与结论即时变化
// PEDAGOGY V2 表征桥接: 试管现象、活动性顺序表高亮、结论文字同步更新
// PEDAGOGY V5 操作先于符号: 先观察现象，再由反馈归纳活动性顺序
// PEDAGOGY V7 单一认知动作: 比较（比较不同金属的活动性强弱）
// PEDAGOGY V8 概念反馈: 揭示"排在氢前的金属能置换出酸中的氢，活动性强的置换活动性弱的"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">金属</div><div class="stat-val" id="mStat" style="color:var(--blue)">镁 Mg</div></div>
    <div class="stat"><div class="stat-lbl">溶液</div><div class="stat-val" id="sStat" style="font-size:14px">稀盐酸</div></div>
    <div class="stat"><div class="stat-lbl">是否反应</div><div class="stat-val" id="rStat" style="color:var(--teal)">反应</div></div>
    <div class="stat"><div class="stat-lbl">活动性比较</div><div class="stat-val" id="cStat" style="font-size:13px">Mg &gt; H</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <span class="note" style="margin-right:2px">金属：</span>
        <button class="btn active" data-metal="Mg">镁 Mg</button>
        <button class="btn" data-metal="Zn">锌 Zn</button>
        <button class="btn" data-metal="Fe">铁 Fe</button>
        <button class="btn" data-metal="Cu">铜 Cu</button>
        <button class="btn" data-metal="Ag">银 Ag</button>
      </div>
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <span class="note" style="margin-right:2px">溶液：</span>
        <button class="btn active" data-sol="HCl">稀盐酸</button>
        <button class="btn" data-sol="CuSO4">CuSO₄ 溶液</button>
        <button class="btn" data-sol="AgNO3">AgNO₃ 溶液</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const SERIES = ['K','Ca','Na','Mg','Al','Zn','Fe','Sn','Pb','(H)','Cu','Hg','Ag','Pt','Au'];
const META = {
  Mg: {name:'镁 Mg', rank:3, color:'#9aa3ad'},
  Zn: {name:'锌 Zn', rank:5, color:'#9aa3ad'},
  Fe: {name:'铁 Fe', rank:6, color:'#8a8f98'},
  Cu: {name:'铜 Cu', rank:10, color:'#b06a3b'},
  Ag: {name:'银 Ag', rank:12, color:'#c9ccd1'}
};
const SOLS = {
  HCl:   {name:'稀盐酸', target:'H', targetRank:9, color:'rgba(42,92,143,0.08)', eq:{Mg:'Mg + 2HCl → MgCl₂ + H₂↑', Zn:'Zn + 2HCl → ZnCl₂ + H₂↑', Fe:'Fe + 2HCl → FeCl₂ + H₂↑'}},
  CuSO4: {name:'CuSO₄ 溶液', target:'Cu', targetRank:10, color:'rgba(42,92,143,0.38)', eq:{Mg:'Mg + CuSO₄ → MgSO₄ + Cu', Zn:'Zn + CuSO₄ → ZnSO₄ + Cu', Fe:'Fe + CuSO₄ → FeSO₄ + Cu'}},
  AgNO3: {name:'AgNO₃ 溶液', target:'Ag', targetRank:12, color:'rgba(107,104,96,0.10)', eq:{Mg:'Mg + 2AgNO₃ → Mg(NO₃)₂ + 2Ag', Zn:'Zn + 2AgNO₃ → Zn(NO₃)₂ + 2Ag', Fe:'Fe + 2AgNO₃ → Fe(NO₃)₂ + 2Ag', Cu:'Cu + 2AgNO₃ → Cu(NO₃)₂ + 2Ag'}}
};
let metal = 'Mg', sol = 'HCl', progress = 0, time = 0, lastTs = 0, raf = null, lastW = 0;

function reacts(){ return META[metal].rank < SOLS[sol].targetRank; }

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const m = META[metal], s = SOLS[sol];
  const ok = reacts();

  // 烧杯
  const bx0 = W * 0.12, bx1 = W * 0.50, bTop = 84, bBot = 330;
  const surf = 138;
  let liq = s.color;
  if(ok && sol === 'CuSO4'){
    const a = 0.38 * (1 - progress * 0.92);
    if(metal === 'Fe') liq = `rgba(15,110,86,${0.10 + progress * 0.16})`;
    else liq = `rgba(42,92,143,${a})`;
  }
  if(ok && sol === 'AgNO3'){
    liq = `rgba(42,92,143,${0.05 + progress * 0.10})`;
  }
  ctx.fillStyle = liq;
  ctx.fillRect(bx0 + 4, surf, bx1 - bx0 - 8, bBot - surf - 4);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(bx0 + 4, surf); ctx.lineTo(bx1 - 4, surf); ctx.stroke();
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();

  // 金属片
  const px = W * 0.31, pw = 26, pTop = 62, pBot = 268;
  ctx.fillStyle = m.color;
  rr(ctx, px - pw / 2, pTop, pw, pBot - pTop, 4); ctx.fill();
  ctx.strokeStyle = 'rgba(0,0,0,0.15)'; ctx.lineWidth = 1; ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText(m.name, px, pTop - 6);

  // 现象
  if(ok && sol === 'HCl'){
    // 气泡
    for(let i = 0; i < 18; i++){
      const ph = (time * (0.6 + (i % 5) * 0.12) + i * 0.37) % 1;
      const side = i % 2 === 0 ? -1 : 1;
      const bxp = px + side * (pw / 2 + 4 + (i * 7) % 16);
      const byp = pBot - 10 - ph * (pBot - surf - 20);
      ctx.strokeStyle = 'rgba(42,92,143,0.55)'; ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.arc(bxp, byp, 2 + (i % 3), 0, Math.PI * 2); ctx.stroke();
    }
  }
  if(ok && (sol === 'CuSO4' || sol === 'AgNO3')){
    const n = Math.floor(progress * 26);
    const depColor = sol === 'CuSO4' ? '#b06a3b' : '#9aa3ad';
    for(let i = 0; i < n; i++){
      const side = i % 2 === 0 ? -1 : 1;
      const dx = px + side * (pw / 2 + 2 + (i % 3) * 4);
      const dy = surf + 16 + ((i * 29) % 100) / 100 * (pBot - surf - 30);
      ctx.fillStyle = depColor;
      ctx.beginPath(); ctx.arc(dx, dy, 3.2, 0, Math.PI * 2); ctx.fill();
    }
  }
  if(!ok){
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('无明显现象', px, (surf + bBot) / 2);
  }

  // 活动性顺序表
  const tx = W * 0.57, ty0 = 76, lh = Math.min(19, (H - 110) / SERIES.length);
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('金属活动性顺序（由强到弱）', tx, 44);
  SERIES.forEach((el, i) => {
    const yy = ty0 + i * lh;
    const isSel = el === metal;
    const isH = el === '(H)';
    if(isSel){
      ctx.fillStyle = C.blue;
      rr(ctx, tx - 6, yy - 2, 116, lh - 1, 5); ctx.fill();
    } else if(isH){
      ctx.fillStyle = C.amberL;
      rr(ctx, tx - 6, yy - 2, 116, lh - 1, 5); ctx.fill();
    }
    ctx.fillStyle = isSel ? '#fff' : isH ? C.amber : C.ink2;
    ctx.font = (isSel ? "bold " : "") + "12px 'JetBrains Mono',monospace";
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(el, tx + 4, yy + lh / 2 - 2);
  });

  // 面板
  const targetName = s.target === 'H' ? 'H' : s.target;
  document.getElementById('mStat').textContent = m.name;
  document.getElementById('sStat').textContent = s.name;
  document.getElementById('rStat').textContent = ok ? '反应' : '不反应';
  document.getElementById('rStat').style.color = ok ? C.teal : C.ink3;
  document.getElementById('cStat').textContent = ok ? (metal + ' > ' + targetName) : (metal + ' < ' + targetName);

  let fb;
  if(ok){
    fb = `${m.name} 排在 ${targetName} 前面，活动性更强，能发生置换反应：<b>${s.eq[metal]}</b>。`;
    if(sol === 'HCl') fb += ' 现象：金属表面产生大量气泡（H₂），金属逐渐溶解。排在氢前面的金属能置换出酸中的氢。';
    else if(sol === 'CuSO4') fb += ' 现象：金属表面析出红色固体（Cu），蓝色溶液逐渐变浅' + (metal === 'Fe' ? '并变为浅绿色（Fe²⁺）' : '') + '。';
    else fb += ' 现象：金属表面析出银白色固体（Ag），溶液颜色变浅。';
  } else {
    fb = `${m.name} 排在 ${targetName} 后面，活动性较弱，<b>不能</b>把 ${targetName} 从${sol === 'HCl' ? '酸' : '盐溶液'}中置换出来，没有明显现象。`;
  }
  fb += ' 规律：金属活动性顺序 K Ca Na Mg Al Zn Fe Sn Pb (H) Cu Hg Ag Pt Au——排在氢前的金属能置换出酸中的氢，活动性强的金属能把活动性弱的金属从其盐溶液中置换出来。';
  document.getElementById('fb').innerHTML = fb;
}

function loop(ts){
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  time += dt;
  if(reacts() && progress < 1) progress = Math.min(1, progress + dt * 0.35);
  const W = cvs.getBoundingClientRect().width;
  if(Math.abs(W - lastW) > 1){ lastW = W; ctx = fitCanvas(cvs, H); }
  draw();
  raf = requestAnimationFrame(loop);
}

document.querySelectorAll('.btn[data-metal]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-metal]').forEach(x => x.classList.remove('active'));
  b.classList.add('active'); metal = b.dataset.metal; progress = 0;
}));
document.querySelectorAll('.btn[data-sol]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-sol]').forEach(x => x.classList.remove('active'));
  b.classList.add('active'); sol = b.dataset.sol; progress = 0;
}));
document.getElementById('resetBtn').addEventListener('click', () => {
  metal = 'Mg'; sol = 'HCl'; progress = 0;
  document.querySelectorAll('.btn[data-metal]').forEach(x => x.classList.toggle('active', x.dataset.metal === 'Mg'));
  document.querySelectorAll('.btn[data-sol]').forEach(x => x.classList.toggle('active', x.dataset.sol === 'HCl'));
});

function setup(){ lastW = cvs.getBoundingClientRect().width; ctx = fitCanvas(cvs, H); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))
