# -*- coding: utf-8 -*-
"""化学 · 初中（补）：化学方程式与计算、溶解度曲线、酸的通性、盐与复分解反应。"""

TOOLS = []

# ───────────────────────── 1. 化学方程式书写与计算实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/化学方程式书写与计算实验室.html',
    title='化学方程式书写与计算实验室',
    subject='化学', grade='初中', topic='化学方程式', difficulty='中', priority='A', cognitive='变换',
    desc='选择反应、观察配平与原子守恒，并按质量比计算生成物的质量',
    sub='2H₂ + O₂ → 2H₂O 配平后，4 g 氢气完全燃烧能生成多少克水？',
    pedagogy='''V1 动态跃迁: 改变已知反应物质量，生成物质量按比例实时变化
// PEDAGOGY V2 表征桥接: 方程式系数、原子计数、质量比与计算结果同步
// PEDAGOGY V5 操作先于符号: 先看原子守恒，再写方程式与比例式
// PEDAGOGY V7 单一认知动作: 变换（已知质量 → 未知质量）
// PEDAGOGY V8 概念反馈: 揭示“质量比 = 系数×相对分子质量之比”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">反应</div><div class="stat-val" id="eqS" style="color:var(--blue)">H₂ 燃烧</div></div>
    <div class="stat"><div class="stat-lbl">已知质量</div><div class="stat-val" id="mS">4.0 g H₂</div></div>
    <div class="stat"><div class="stat-lbl">需要 / 生成</div><div class="stat-val" id="pS" style="color:var(--teal)">36.0 g H₂O</div></div>
    <div class="stat"><div class="stat-lbl">质量比</div><div class="stat-val" id="rS" style="color:var(--amber)">1 : 8 : 9</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">选择反应</span><span class="ctrl-val" id="rxnV">2H₂ + O₂ → 2H₂O</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-rx="h2">H₂ 燃烧</button>
        <button class="btn" data-rx="c">C 燃烧</button>
        <button class="btn" data-rx="mg">Mg 燃烧</button>
      </div>
    </div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">已知反应物质量 m</span><span class="ctrl-val" id="mV">4.0 g</span></div><input type="range" id="mSl" min="1" max="20" step="0.5" value="4"></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, rk = 'h2', m = 4;
const RX = {
  h2: {name: 'H₂ 燃烧', eq: '2H₂ + O₂ --点燃--> 2H₂O', given: 'H₂', gM: 2, items: [['H₂', 2, 2], ['O₂', 1, 32], ['H₂O', 2, 18]], atoms: [['H', 4, 4], ['O', 2, 2]]},
  c: {name: 'C 燃烧', eq: 'C + O₂ --点燃--> CO₂', given: 'C', gM: 12, items: [['C', 1, 12], ['O₂', 1, 32], ['CO₂', 1, 44]], atoms: [['C', 1, 1], ['O', 2, 2]]},
  mg: {name: 'Mg 燃烧', eq: '2Mg + O₂ --点燃--> 2MgO', given: 'Mg', gM: 24, items: [['Mg', 2, 24], ['O₂', 1, 32], ['MgO', 2, 40]], atoms: [['Mg', 2, 2], ['O', 2, 2]]}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const rx = RX[rk];
  // 方程式卡片
  ctx.fillStyle = C.blueL; rr(ctx, 24, 22, W - 48, 58, 10); ctx.fill();
  ctx.fillStyle = C.blue; ctx.font = "bold 18px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(rx.eq, W / 2, 52);
  // 左：原子守恒
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('配平依据：反应前后原子种类、数目不变', 24, 98);
  rx.atoms.forEach(([el, l, r], i) => {
    const yy = 128 + i * 34;
    ctx.fillStyle = C.ink2; ctx.font = "13px 'JetBrains Mono',monospace";
    ctx.fillText(el + '：反应前 ' + l + ' 个', 30, yy);
    ctx.fillText('反应后 ' + r + ' 个', 200, yy);
    ctx.fillStyle = l === r ? C.teal : C.red;
    ctx.fillText(l === r ? '✓ 相等' : '✗ 不相等', 330, yy);
  });
  // 右：质量比条形图
  const bx = W * 0.58, bw = Math.min(220, W * 0.32), by = 128;
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('质量比（系数 × 相对分子质量）', bx, 98);
  const totals = rx.items.map(([f, c, M]) => c * M);
  const sum = totals.reduce((a, b) => a + b, 0);
  let yy = by;
  rx.items.forEach(([f, c, M], i) => {
    const w = bw * totals[i] / sum;
    ctx.fillStyle = i === 0 ? C.blue : i === 1 ? C.amber : C.teal;
    ctx.fillRect(bx, yy, Math.max(8, w), 22);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(f + '  ' + totals[i] + ' 份', bx + Math.max(8, w) + 8, yy + 11);
    yy += 38;
  });
  // 底部计算
  const factor = m / rx.gM, prod = rx.items[2], prodMass = factor * prod[1] * prod[2];
  ctx.fillStyle = C.ink; ctx.font = "13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('设生成 ' + prod[0] + ' 质量为 x：', 24, 240);
  ctx.fillText(m.toFixed(1) + ' g / ' + (rx.items[0][1] * rx.items[0][2]) + ' = x / ' + (prod[1] * prod[2]) + '  →  x = ' + prodMass.toFixed(1) + ' g', 24, 266);
}
function update(){
  const rx = RX[rk], factor = m / rx.gM, prod = rx.items[2], prodMass = factor * prod[1] * prod[2];
  const gTot = rx.gM * rx.items[0][1];
  const ratio = rx.items.map(([f, c, M]) => c * M);
  $('eqS').textContent = rx.name;
  $('mS').textContent = m.toFixed(1) + ' g ' + rx.given;
  $('pS').textContent = prodMass.toFixed(1) + ' g ' + prod[0];
  $('rS').textContent = ratio.join(' : ');
  $('rxnV').textContent = rx.eq;
  $('mV').textContent = m.toFixed(1) + ' g';
  $('fb').innerHTML = '化学方程式：<b>' + rx.eq + '</b>。配平依据是质量守恒定律（原子种类、数目不变）。质量比 = 化学计量数×相对分子质量之比 = <b>' +
    ratio.join(' : ') + '</b>。已知 ' + m.toFixed(1) + ' g ' + rx.given + '，按比例计算生成 <b>' + prod[0] + ' ' + prodMass.toFixed(1) + ' g</b>。' +
    ' 化学方程式中各物质的质量比是固定的，与反应物质量多少无关。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
document.querySelectorAll('[data-rx]').forEach(b => b.addEventListener('click', () => {
  rk = b.dataset.rx;
  document.querySelectorAll('[data-rx]').forEach(x => x.classList.toggle('active', x === b)); update(); draw();
}));
bind('mSl', v => { m = v; update(); draw(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='生成物质量与反应物质量成正比（正比例函数），比例系数就是质量比'),
    explain=dict(
        principle='化学方程式配平依据质量守恒定律：反应前后各元素原子种类与数目相等。化学计量数之比 = 粒子个数比 = 物质的量之比；各物质质量比 = 化学计量数×相对分子质量之比。',
        howto='选一个反应（H₂ 燃烧 / C 燃烧 / Mg 燃烧），拖动已知反应物质量 m，观察原子守恒表、质量比条形图与生成物质量的计算。',
        conclusion='配平后原子数目左右相等；质量比固定：2H₂+O₂→2H₂O 中 H₂:O₂:H₂O = 4:32:36 = 1:8:9，所以 4 g H₂ 完全燃烧需要 32 g O₂、生成 36 g H₂O。',
        pitfall='配平时只能改化学计量数，不能改化学式下标（如 H₂O 不能写成 H₂O₂）；计算时未知量不带单位、结果要带单位；只有实际参加反应的纯净物质量才能代入计算。',
    ),
))

# ───────────────────────── 2. 溶解度与溶解度曲线实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/溶解度与溶解度曲线实验室.html',
    title='溶解度与溶解度曲线实验室',
    subject='化学', grade='初中', topic='溶液', difficulty='中', priority='A', cognitive='变换',
    desc='改变温度与加入溶质质量，观察 KNO₃、NaCl 的溶解度、饱和状态与析出晶体',
    sub='升高温度，硝酸钾的溶解度怎样变？还能继续溶解吗？',
    pedagogy='''V1 动态跃迁: 温度与溶质质量改变时，溶解量、剩余固体与曲线点实时变化
// PEDAGOGY V2 表征桥接: 烧杯内固体、溶解度曲线工作点、读数同步
// PEDAGOGY V6 动作-数学一致: 升温→KNO₃ 曲线上升→可溶解更多
// PEDAGOGY V7 单一认知动作: 变换（温度、溶质 → 溶解度与状态）
// PEDAGOGY V8 概念反馈: 揭示“溶解度指 100 g 溶剂中最多溶解的溶质质量”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">溶质</div><div class="stat-val" id="subS" style="color:var(--blue)">KNO₃</div></div>
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tS">40 °C</div></div>
    <div class="stat"><div class="stat-lbl">溶解度 S（g/100g 水）</div><div class="stat-val" id="sS" style="color:var(--teal)">63.9 g</div></div>
    <div class="stat"><div class="stat-lbl">加入溶质</div><div class="stat-val" id="mS">80 g</div></div>
    <div class="stat"><div class="stat-lbl">溶解 / 未溶</div><div class="stat-val" id="dS" style="color:var(--amber)">63.9 / 16.1 g</div></div>
    <div class="stat"><div class="stat-lbl">状态</div><div class="stat-val" id="stS">饱和</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">温度 T</span><span class="ctrl-val" id="tV">40 °C</span></div><input type="range" id="tSl" min="0" max="100" step="5" value="40"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">加入溶质质量（水 100 g）</span><span class="ctrl-val" id="mV">80 g</span></div><input type="range" id="mSl" min="10" max="250" step="5" value="80"></div>
  </div>
  <div class="btn-row">
    <button class="btn active" data-sub="KNO₃">硝酸钾 KNO₃</button>
    <button class="btn" data-sub="NaCl">氯化钠 NaCl</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 350;
let ctx, sub = 'KNO₃', T = 40, add = 80;
const CURVE = {
  'KNO₃': [[0, 13.3], [20, 31.6], [40, 63.9], [60, 110], [80, 169], [100, 246]],
  'NaCl': [[0, 35.7], [20, 36.0], [40, 36.6], [60, 37.3], [80, 38.4], [100, 39.8]]
};
function solAt(name, tt){
  const c = CURVE[name];
  for(let i = 1; i < c.length; i++){
    if(tt <= c[i][0]){
      const [t0, s0] = c[i - 1], [t1, s1] = c[i];
      return s0 + (s1 - s0) * (tt - t0) / (t1 - t0);
    }
  }
  return c[c.length - 1][1];
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const S = solAt(sub, T), dissolved = Math.min(add, S), left = Math.max(0, add - S);
  // 左：烧杯
  const bx = W * 0.2, by = 96, bw = 130, bh = 160;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx - bw / 2, by); ctx.lineTo(bx - bw / 2, by + bh); ctx.lineTo(bx + bw / 2, by + bh); ctx.lineTo(bx + bw / 2, by); ctx.stroke();
  // 溶液（颜色随浓度）
  const conc = Math.min(1, dissolved / 246);
  ctx.fillStyle = 'rgba(42,92,143,' + (0.12 + conc * 0.3) + ')'; ctx.fillRect(bx - bw / 2 + 3, by + 34, bw - 6, bh - 36);
  // 未溶固体
  if(left > 0.5){
    for(let i = 0; i < 16; i++){
      ctx.fillStyle = 'rgba(15,110,86,.55)';
      ctx.beginPath(); ctx.arc(bx - bw / 2 + 14 + (i * 17) % (bw - 26), by + bh - 8 - (i % 3) * 5, 4, 0, Math.PI * 2); ctx.fill();
    }
  }
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('水 100 g + ' + sub + ' ' + add + ' g', bx, by + bh + 12);
  ctx.fillText('溶解 ' + dissolved.toFixed(1) + ' g' + (left > 0.5 ? '，未溶 ' + left.toFixed(1) + ' g' : '，全部溶解'), bx, by + bh + 32);
  // 右：溶解度曲线
  const L = W * 0.46, R = W - 26, Tp = 50, B = 290;
  const x = tt => L + (R - L) * tt / 100;
  const y = s => B - (B - Tp) * Math.min(260, s) / 260;
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let s = 0; s <= 250; s += 50){ ctx.beginPath(); ctx.moveTo(L, y(s)); ctx.lineTo(R, y(s)); ctx.stroke(); }
  for(let tt = 0; tt <= 100; tt += 20){ ctx.beginPath(); ctx.moveTo(x(tt), Tp); ctx.lineTo(x(tt), B); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('温度 T / °C', (L + R) / 2, B + 8);
  ctx.save(); ctx.translate(L - 10, Tp + 40); ctx.rotate(-Math.PI / 2); ctx.textBaseline = 'bottom'; ctx.fillText('溶解度 / (g/100g水)', 0, 0); ctx.restore();
  ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let s = 0; s <= 250; s += 50) ctx.fillText(s + '', L - 5, y(s));
  ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let tt = 0; tt <= 100; tt += 20) ctx.fillText(tt + '', x(tt), B + 4);
  // 两条曲线
  const cols = {'KNO₃': C.blue, 'NaCl': C.amber};
  Object.keys(CURVE).forEach(name => {
    ctx.strokeStyle = cols[name]; ctx.lineWidth = name === sub ? 3 : 1.6; ctx.globalAlpha = name === sub ? 1 : 0.45;
    ctx.beginPath();
    for(let i = 0; i <= 100; i++){
      const tt = i, ss = solAt(name, tt);
      if(i === 0) ctx.moveTo(x(tt), y(ss)); else ctx.lineTo(x(tt), y(ss));
    }
    ctx.stroke(); ctx.globalAlpha = 1;
    ctx.fillStyle = cols[name]; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
    ctx.fillText(name, x(78), y(solAt(name, 78)) - 4);
  });
  // 当前工作点
  ctx.fillStyle = cols[sub]; ctx.beginPath(); ctx.arc(x(T), y(S), 6, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(x(T), y(S)); ctx.lineTo(x(T), B); ctx.moveTo(x(T), y(S)); ctx.lineTo(L, y(S)); ctx.stroke(); ctx.setLineDash([]);
}
function update(){
  const S = solAt(sub, T), dissolved = Math.min(add, S), left = Math.max(0, add - S), sat = add >= S;
  $('subS').textContent = sub;
  $('tS').textContent = T + ' °C';
  $('sS').textContent = S.toFixed(1) + ' g';
  $('mS').textContent = add + ' g';
  $('dS').textContent = dissolved.toFixed(1) + ' / ' + left.toFixed(1) + ' g';
  $('stS').textContent = sat ? '饱和（有剩余）' : '不饱和';
  $('stS').style.color = sat ? 'var(--amber)' : 'var(--teal)';
  $('tV').textContent = T + ' °C';
  $('mV').textContent = add + ' g';
  const other = sub === 'KNO₃' ? 'NaCl' : 'KNO₃';
  $('fb').innerHTML = '溶解度：在一定温度下，100 g 溶剂里达到饱和状态时所溶解的溶质质量。当前 ' + T + '°C 时 <b>' + sub + ' 的溶解度为 ' + S.toFixed(1) +
    ' g</b>，加入 ' + add + ' g 中溶解 <b>' + dissolved.toFixed(1) + ' g</b>' + (sat ? '，剩余 ' + left.toFixed(1) + ' g 固体（饱和溶液）。' : '，全部溶解（不饱和溶液）。') +
    ' KNO₃ 溶解度随温度升高显著增大，NaCl 受温度影响很小；饱和溶液可通过<b>加溶质、降温（KNO₃）、蒸发溶剂</b>变成饱和，KNO₃ 中混有少量 NaCl 用降温结晶提纯。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('tSl', v => { T = v; update(); });
bind('mSl', v => { add = v; update(); });
document.querySelectorAll('[data-sub]').forEach(b => b.addEventListener('click', () => {
  sub = b.dataset.sub; document.querySelectorAll('[data-sub]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  sub = 'KNO₃'; T = 40; add = 80; $('tSl').value = 40; $('mSl').value = 80;
  document.querySelectorAll('[data-sub]').forEach(x => x.classList.toggle('active', x.dataset.sub === 'KNO₃')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/函数式表图联动器.html', name='函数式表图联动器',
                  note='溶解度曲线是“温度—溶解度”的函数图像：读点、看趋势、比较两种物质'),
    explain=dict(
        principle='溶解度 S 指一定温度下 100 g 溶剂中达到饱和时最多溶解的溶质质量（g/100g 水）。KNO₃ 溶解度随温度升高显著增大（0°C 13.3 g → 100°C 246 g），NaCl 受温度影响很小（约 36~40 g）。',
        howto='选 KNO₃ 或 NaCl，拖动温度与加入溶质质量滑杆，观察烧杯内未溶固体、溶解度曲线上的工作点与饱和状态。',
        conclusion='一定温度下，加入溶质超过溶解度后不再溶解（饱和溶液、有剩余固体）；升温使 KNO₃ 溶解度增大、饱和溶液变不饱和；NaCl 溶解度曲线近似水平，不能用降温结晶提纯。',
        pitfall='溶解度必须指明温度与“100 g 溶剂”；饱和溶液不一定是浓溶液（如饱和石灰水很稀）；KNO₃ 中混有少量 NaCl 用降温结晶，NaCl 中混有少量 KNO₃ 用蒸发结晶；气体溶解度随温度升高而减小。',
    ),
))

# ───────────────────────── 3. 酸的通性实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/酸的通性实验室.html',
    title='酸的通性实验室',
    subject='化学', grade='初中', topic='酸和碱', difficulty='中', priority='A', cognitive='比较',
    desc='把稀盐酸分别加入指示剂、活泼金属、金属氧化物、碱和碳酸盐，比较现象与本质',
    sub='稀盐酸为什么能与这么多类物质反应？关键是溶液里的 H⁺',
    pedagogy='''V1 动态跃迁: 换一种试剂，现象与方程式立即切换
// PEDAGOGY V2 表征桥接: 试管现象、离子本质与化学方程式同步
// PEDAGOGY V3 分步揭示: 逐类试剂比较，最后归纳酸的通性源于 H⁺
// PEDAGOGY V7 单一认知动作: 比较（酸与五类物质的反应）
// PEDAGOGY V8 概念反馈: 揭示“酸的通性是因为酸都能电离出 H⁺”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">酸</div><div class="stat-val" id="acidS" style="color:var(--blue)">稀盐酸</div></div>
    <div class="stat"><div class="stat-lbl">加入试剂</div><div class="stat-val" id="reS">紫色石蕊</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phS" style="color:var(--teal)">变红</div></div>
    <div class="stat"><div class="stat-lbl">反应本质 / 方程式</div><div class="stat-val" id="eqS" style="color:var(--amber)">H⁺</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">酸</span><span class="ctrl-val" id="acidV">稀盐酸</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-a="HCl">稀盐酸</button>
        <button class="btn" data-a="H2SO4">稀硫酸</button>
      </div>
    </div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">加入的试剂</span><span class="ctrl-val" id="reV">紫色石蕊</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-re="石蕊">紫色石蕊</button>
        <button class="btn" data-re="酚酞">无色酚酞</button>
        <button class="btn" data-re="锌">锌粒</button>
        <button class="btn" data-re="氧化铜">氧化铜</button>
        <button class="btn" data-re="氢氧化钠">NaOH</button>
        <button class="btn" data-re="碳酸钠">Na₂CO₃</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 300;
let ctx, acid = 'HCl', re = '石蕊', t = 0, last = 0;
const ANAME = {HCl: '稀盐酸', H2SO4: '稀硫酸'};
const AION = {HCl: 'H⁺ + Cl⁻', H2SO4: '2H⁺ + SO₄²⁻'};
const RE = {
  '石蕊': {name: '紫色石蕊试液', phen: '溶液变红', color: '#c94a4a', eq: '酸使紫色石蕊变红（H⁺ 的作用）', type: '指示剂'},
  '酚酞': {name: '无色酚酞试液', phen: '不变色（仍无色）', color: 'rgba(255,255,255,.7)', eq: '酸不能使酚酞变色', type: '指示剂'},
  '锌': {name: '锌粒', phen: '产生大量气泡', color: '#f0d8a8', eq: 'Zn + 2HCl = ZnCl₂ + H₂↑', eq2: 'Zn + H₂SO₄ = ZnSO₄ + H₂↑', type: '活泼金属'},
  '氧化铜': {name: '氧化铜（黑色固体）', phen: '黑色固体溶解，溶液变蓝', color: '#3b82c4', eq: 'CuO + 2HCl = CuCl₂ + H₂O', eq2: 'CuO + H₂SO₄ = CuSO₄ + H₂O', type: '金属氧化物'},
  '氢氧化钠': {name: '氢氧化钠溶液', phen: '无明显现象（放热，需指示剂判断）', color: 'rgba(42,92,143,.15)', eq: 'NaOH + HCl = NaCl + H₂O（H⁺+OH⁻=H₂O）', eq2: '2NaOH + H₂SO₄ = Na₂SO₄ + 2H₂O（H⁺+OH⁻=H₂O）', type: '碱（中和反应）'},
  '碳酸钠': {name: '碳酸钠溶液', phen: '产生大量气泡', color: '#eef4fb', eq: 'Na₂CO₃ + 2HCl = 2NaCl + H₂O + CO₂↑', eq2: 'Na₂CO₃ + H₂SO₄ = Na₂SO₄ + H₂O + CO₂↑', type: '盐（碳酸盐）'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const info = RE[re], cx = W / 2, ty = 70, tw = 120, th = 170;
  // 试管
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(cx - tw / 2, ty); ctx.lineTo(cx - tw / 2, ty + th); ctx.quadraticCurveTo(cx - tw / 2, ty + th + 22, cx - tw / 2 + 22, ty + th + 22);
  ctx.lineTo(cx + tw / 2 - 22, ty + th + 22); ctx.quadraticCurveTo(cx + tw / 2, ty + th + 22, cx + tw / 2, ty + th); ctx.lineTo(cx + tw / 2, ty); ctx.stroke();
  // 液体
  const lvl = ty + 46;
  const isPhen = re === '石蕊' || re === '酚酞';
  ctx.fillStyle = re === '石蕊' ? 'rgba(201,74,74,.35)' : re === '酚酞' ? 'rgba(42,92,143,.12)' : re === '氧化铜' ? 'rgba(59,130,196,.35)' : 'rgba(42,92,143,.16)';
  ctx.fillRect(cx - tw / 2 + 3, lvl, tw - 6, th + 18 - lvl);
  if(re === '氧化铜'){
    // 黑色固体逐渐溶解
    const remain = Math.max(0, 1 - t / 2);
    ctx.fillStyle = 'rgba(30,30,30,' + (0.3 + 0.7 * remain) + ')';
    for(let i = 0; i < 12; i++){
      ctx.beginPath(); ctx.arc(cx - 36 + (i * 13) % 72, ty + th - 6 - (i % 3) * 4, 4, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 气泡
  if(re === '锌' || re === '碳酸钠'){
    const now = performance.now() / 260;
    for(let i = 0; i < 18; i++){
      const ph = (now + i * 0.27) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.55)';
      ctx.beginPath(); ctx.arc(cx - 42 + (i * 19) % 84, ty + th - 8 - ph * 100, 2.5 + (i % 3), 0, Math.PI * 2); ctx.fill();
    }
  }
  if(re === '氢氧化钠'){
    ctx.fillStyle = 'rgba(133,79,11,.35)';
    for(let i = 0; i < 3; i++) ctx.beginPath(), ctx.arc(cx - 20 + i * 20, ty + 80 + i * 10, 5 + i * 3, 0, Math.PI * 2), ctx.fill();
  }
  // 标签
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(ANAME[acid] + ' + ' + info.name, cx, ty + th + 34);
  // 左侧：H⁺ 说明
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('酸 = ' + AION[acid], 24, 30);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText('酸的通性源于 H⁺', 24, 54);
  ctx.fillText('类别：' + info.type, 24, 78);
  // 右侧现象
  ctx.fillStyle = info.phen.includes('不变色') ? C.ink2 : info.phen.includes('无明显') ? C.ink2 : C.teal;
  ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillText('现象：' + info.phen, W - 24, 30);
}
function update(){
  const info = RE[re];
  const eq = acid === 'HCl' ? info.eq : (info.eq2 || info.eq);
  $('acidS').textContent = ANAME[acid];
  $('reS').textContent = info.name;
  $('phS').textContent = info.phen.split('（')[0];
  $('eqS').textContent = info.type;
  $('acidV').textContent = ANAME[acid];
  $('reV').textContent = info.name;
  $('fb').innerHTML = '<b>' + ANAME[acid] + '</b> 加入 <b>' + info.name + '</b>：' + info.phen + '。' +
    (re === '石蕊' || re === '酚酞' ? ' 指示剂反映溶液酸碱性，酸使石蕊变红、酚酞不变色。' : ' 反应方程式：<b>' + eq + '</b>。') +
    ' 酸的通性是因为酸溶液中都含有 <b>H⁺</b>：①使石蕊变红；②与活泼金属反应放出 H₂；③与金属氧化物反应生成盐和水；④与碱发生中和反应生成盐和水；⑤与碳酸盐反应放出 CO₂。';
  $('fb').innerHTML = $('fb').innerHTML;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-a]').forEach(b => b.addEventListener('click', () => {
  acid = b.dataset.a; t = 0;
  document.querySelectorAll('[data-a]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
document.querySelectorAll('[data-re]').forEach(b => b.addEventListener('click', () => {
  re = b.dataset.re; t = 0;
  document.querySelectorAll('[data-re]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='酸在水溶液中都能电离出 H⁺，所以具有通性：①使紫色石蕊变红、酚酞不变色；②与活泼金属反应生成盐和氢气（Zn+2HCl=ZnCl₂+H₂↑）；③与金属氧化物反应生成盐和水（CuO+2HCl=CuCl₂+H₂O）；④与碱发生中和反应生成盐和水（NaOH+HCl=NaCl+H₂O，本质 H⁺+OH⁻=H₂O）；⑤与碳酸盐反应生成盐、水和 CO₂（Na₂CO₃+2HCl=2NaCl+H₂O+CO₂↑）。',
        howto='选择酸（稀盐酸/稀硫酸），依次点石蕊、酚酞、锌粒、氧化铜、NaOH、Na₂CO₃，观察试管现象、反应类别与方程式。',
        conclusion='不同酸与同类物质反应现象相似，因为溶液中都有 H⁺；与活泼金属、碳酸盐反应产生气体，与氧化铜反应黑色固体溶解、溶液变蓝，与碱反应无明显现象（需指示剂）。',
        pitfall='酸与金属反应生成盐和氢气，但浓硫酸、硝酸有强氧化性，与金属反应不生成 H₂；酸与金属氧化物反应溶液变色（Cu²⁺ 蓝色、Fe³⁺ 黄色）；中和反应一定生成水，但有气体或沉淀生成的反应不一定是中和反应。',
    ),
))

# ───────────────────────── 4. 盐和化肥（复分解反应）实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/盐和化肥复分解反应实验室.html',
    title='盐和化肥复分解反应实验室',
    subject='化学', grade='初中', topic='盐和化肥', difficulty='中', priority='A', cognitive='比较',
    desc='选择两种溶液混合，判断是否发生复分解反应，观察沉淀、气体或水的生成',
    sub='两种化合物交换成分后，什么情况下反应才能发生？',
    pedagogy='''V1 动态跃迁: 换一组溶液，沉淀/气泡/无现象立即切换
// PEDAGOGY V2 表征桥接: 烧杯现象、离子结合与方程式同步
// PEDAGOGY V4 信号聚焦: 沉淀（青绿）、气体（蓝泡）、无反应（灰）
// PEDAGOGY V7 单一认知动作: 比较（哪些组合能发生复分解反应）
// PEDAGOGY V8 概念反馈: 揭示“有沉淀、气体或水生成是复分解反应发生的条件”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">溶液 A</div><div class="stat-val" id="a1" style="color:var(--blue)">NaOH</div></div>
    <div class="stat"><div class="stat-lbl">溶液 B</div><div class="stat-val" id="b1">稀盐酸</div></div>
    <div class="stat"><div class="stat-lbl">现象</div><div class="stat-val" id="phS" style="color:var(--teal)">无明显现象（有水生成）</div></div>
    <div class="stat"><div class="stat-lbl">是否发生复分解</div><div class="stat-val" id="okS" style="color:var(--teal)">是</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">溶液 A</span><span class="ctrl-val" id="aV">NaOH</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-a="NaOH">NaOH</button>
        <button class="btn" data-a="Na2CO3">Na₂CO₃</button>
        <button class="btn" data-a="NaCl">NaCl</button>
        <button class="btn" data-a="BaCl2">BaCl₂</button>
      </div>
    </div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">溶液 B</span><span class="ctrl-val" id="bV">稀盐酸</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-b="HCl">稀盐酸</button>
        <button class="btn" data-b="H2SO4">稀硫酸</button>
        <button class="btn" data-b="CaOH2">石灰水</button>
        <button class="btn" data-b="KNO3">KNO₃</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, A = 'NaOH', B = 'HCl', t = 0, last = 0;
const ANAME = {NaOH: 'NaOH 溶液', Na2CO3: 'Na₂CO₃ 溶液', NaCl: 'NaCl 溶液', BaCl2: 'BaCl₂ 溶液'};
const BNAME = {HCl: '稀盐酸', H2SO4: '稀硫酸', CaOH2: '石灰水 Ca(OH)₂', KNO3: 'KNO₃ 溶液'};
// 反应表：key A|B → {ok, phen, type, eq}
const RX = {
  'NaOH|HCl': {ok: true, phen: '无明显现象（生成水）', type: '水', eq: 'NaOH + HCl = NaCl + H₂O'},
  'NaOH|H2SO4': {ok: true, phen: '无明显现象（生成水）', type: '水', eq: '2NaOH + H₂SO₄ = Na₂SO₄ + 2H₂O'},
  'Na2CO3|HCl': {ok: true, phen: '产生大量气泡（CO₂）', type: '气体', eq: 'Na₂CO₃ + 2HCl = 2NaCl + H₂O + CO₂↑'},
  'Na2CO3|H2SO4': {ok: true, phen: '产生大量气泡（CO₂）', type: '气体', eq: 'Na₂CO₃ + H₂SO₄ = Na₂SO₄ + H₂O + CO₂↑'},
  'Na2CO3|CaOH2': {ok: true, phen: '产生白色沉淀（CaCO₃）', type: '沉淀', eq: 'Na₂CO₃ + Ca(OH)₂ = CaCO₃↓ + 2NaOH'},
  'BaCl2|H2SO4': {ok: true, phen: '产生白色沉淀（BaSO₄）', type: '沉淀', eq: 'BaCl₂ + H₂SO₄ = BaSO₄↓ + 2HCl'}
};
function getRx(){ return RX[A + '|' + B] || {ok: false, phen: '无明显现象，不反应', type: '', eq: ''}; }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const rx = getRx();
  // 两个小烧杯（A 和 B）
  function beaker(cx, label, color){
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(cx - 36, 70); ctx.lineTo(cx - 36, 150); ctx.lineTo(cx + 36, 150); ctx.lineTo(cx + 36, 70); ctx.stroke();
    ctx.fillStyle = color; ctx.fillRect(cx - 33, 96, 66, 52);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(label, cx, 158);
  }
  beaker(W * 0.2, ANAME[A], 'rgba(42,92,143,.18)');
  beaker(W * 0.4, BNAME[B], 'rgba(133,79,11,.15)');
  // 箭头倒入大烧杯
  arrow(ctx, W * 0.3, 180, W * 0.6, 210, C.ink3, 2, 8);
  // 大烧杯
  const cx = W * 0.68, by = 120, bw = 150, bh = 130;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(cx - bw / 2, by); ctx.lineTo(cx - bw / 2, by + bh); ctx.lineTo(cx + bw / 2, by + bh); ctx.lineTo(cx + bw / 2, by); ctx.stroke();
  ctx.fillStyle = rx.type === '沉淀' ? 'rgba(15,110,86,.18)' : rx.type === '气体' ? 'rgba(42,92,143,.18)' : 'rgba(42,92,143,.12)';
  ctx.fillRect(cx - bw / 2 + 3, by + 36, bw - 6, bh - 38);
  if(rx.type === '沉淀'){
    for(let i = 0; i < 26; i++){
      ctx.fillStyle = 'rgba(255,255,255,' + (0.6 + 0.35 * Math.sin(t * 2 + i)) + ')';
      ctx.beginPath(); ctx.arc(cx - bw / 2 + 14 + (i * 17) % (bw - 28), by + bh - 8 - (i % 4) * 6, 3.5, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = 'rgba(255,255,255,.75)';
    for(let i = 0; i < 12; i++) ctx.fillRect(cx - bw / 2 + 12 + (i * 23) % (bw - 24), by + 44 + (i * 17) % 70, 4, 4);
  } else if(rx.type === '气体'){
    for(let i = 0; i < 16; i++){
      const ph = (t * 0.8 + i * 0.31) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.5)';
      ctx.beginPath(); ctx.arc(cx - 50 + (i * 17) % 100, by + bh - 6 - ph * 100, 3 + (i % 3), 0, Math.PI * 2); ctx.fill();
    }
  } else if(rx.ok){
    ctx.fillStyle = 'rgba(133,79,11,.25)';
    for(let i = 0; i < 3; i++) ctx.beginPath(), ctx.arc(cx - 20 + i * 20, by + 70 + i * 12, 5 + i * 4, 0, Math.PI * 2), ctx.fill();
  }
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('混合后的现象', cx, by + bh + 12);
  // 现象大字
  ctx.fillStyle = rx.ok ? C.teal : C.ink3; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(rx.ok ? rx.phen : '不反应', W * 0.5, 42);
  if(rx.ok){
    ctx.fillStyle = C.blue; ctx.font = "13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center';
    ctx.fillText(rx.eq, W * 0.5, H - 26);
  }
}
function update(){
  const rx = getRx();
  $('a1').textContent = A;
  $('b1').textContent = BNAME[B];
  $('phS').textContent = rx.phen;
  $('okS').textContent = rx.ok ? '是' : '否';
  $('okS').style.color = rx.ok ? 'var(--teal)' : 'var(--red)';
  $('aV').textContent = A;
  $('bV').textContent = BNAME[B];
  let fb;
  if(rx.ok){
    fb = A + ' 与 ' + BNAME[B] + ' 混合：<b>' + rx.phen + '</b>，方程式 <b>' + rx.eq + '</b>。两种化合物互相交换成分，生成物中有<b>' +
      (rx.type === '水' ? '水' : rx.type === '气体' ? '气体' : '沉淀') + '</b>，所以复分解反应能够发生。';
  } else {
    fb = A + ' 与 ' + BNAME[B] + ' 混合：交换成分后没有沉淀、气体或水生成，所以<b>不发生复分解反应</b>。复分解反应发生的条件是生成物中有沉淀、气体或水。';
  }
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-a]').forEach(b => b.addEventListener('click', () => {
  A = b.dataset.a; t = 0;
  document.querySelectorAll('[data-a]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
document.querySelectorAll('[data-b]').forEach(b => b.addEventListener('click', () => {
  B = b.dataset.b; t = 0;
  document.querySelectorAll('[data-b]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='复分解反应：两种化合物互相交换成分，生成另外两种化合物（AB+CD=AD+CB）。发生条件：生成物中有沉淀、气体或水。常见类型：酸+碱→盐+水；酸+盐→新酸+新盐；盐+碱→新碱+新盐；盐+盐→两种新盐；酸+金属氧化物→盐+水。',
        howto='选择溶液 A（NaOH、Na₂CO₃、NaCl、BaCl₂）与溶液 B（稀盐酸、稀硫酸、石灰水、KNO₃），观察大烧杯中的沉淀/气泡/无现象与方程式。',
        conclusion='NaOH 与酸反应生成水；Na₂CO₃ 与酸反应放出 CO₂；Na₂CO₃ 与石灰水生成 CaCO₃ 沉淀；BaCl₂ 与稀硫酸生成 BaSO₄ 沉淀；NaCl、KNO₃ 与多数溶液交换成分后没有沉淀、气体或水，不反应。',
        pitfall='复分解反应中元素化合价不变（不是氧化还原）；“交换成分”是阴阳离子重新组合；BaSO₄、AgCl 不溶于水也不溶于酸，可用于检验 SO₄²⁻、Cl⁻；Na₂CO₃ 与 Ca(OH)₂ 反应生成 NaOH，说明“盐+碱→新盐+新碱”要满足条件。',
    ),
))
