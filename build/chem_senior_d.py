# -*- coding: utf-8 -*-
"""化学 · 高中（补）：元素周期律、化学键与分子结构、盐类水解、沉淀溶解平衡、电解池。"""

TOOLS = []

# ───────────────────────── 1. 元素周期律与性质递变实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/元素周期律与性质递变实验室.html',
    title='元素周期律与性质递变实验室',
    subject='化学', grade='高中', topic='元素周期律', difficulty='中', priority='A', cognitive='归纳',
    desc='沿同周期或同主族移动，观察原子结构、原子半径、金属性与非金属性的递变规律',
    sub='同周期从左到右、同主族从上到下，原子半径和金属性到底怎么变？',
    pedagogy='''V1 动态跃迁: 拖动滑杆沿周期表逐格移动，原子结构与性质条同步变化
// PEDAGOGY V2 表征桥接: 原子结构示意图、半径/金属性/非金属性条形与文字结论同步
// PEDAGOGY V4 信号聚焦: 蓝=原子半径，琥珀=金属性，青绿=非金属性
// PEDAGOGY V6 动作-数学一致: 滑杆位置对应元素序号，条形长度对应性质强弱
// PEDAGOGY V7 单一认知动作: 归纳（元素周期律）
// PEDAGOGY V8 概念反馈: 切换周期/主族后即时对比出“同周期减弱、同主族增强”的结论''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">当前元素</div><div class="stat-val" id="elS" style="color:var(--blue)">Na</div></div>
    <div class="stat"><div class="stat-lbl">核电荷数 / 电子层数</div><div class="stat-val" id="zS">11 / 3</div></div>
    <div class="stat"><div class="stat-lbl">最外层电子数</div><div class="stat-val" id="vS">1</div></div>
    <div class="stat"><div class="stat-lbl">最高价氧化物对应水化物</div><div class="stat-val" id="oxS" style="color:var(--teal);font-size:13px">NaOH（强碱）</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl" id="idxLbl">第三周期：Na → Cl</span><span class="ctrl-val" id="idxV">Na</span></div><input type="range" id="idxSl" min="0" max="6" step="1" value="0"></div>
    <div class="ctrl" style="grid-column:1/-1"><div class="ctrl-head"><span class="ctrl-lbl">选择规律</span></div><div class="btn-row">
      <button class="btn active" data-m="period">同周期（第三周期）</button>
      <button class="btn" data-m="ia">同主族（ⅠA）</button>
      <button class="btn" data-m="viia">同主族（ⅦA）</button>
    </div></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 350;
let ctx, mode = 'period', idx = 0;
const SETS = {
  period: {label: '第三周期：Na → Cl', short: '同周期：半径↓ 金属性↓ 非金属性↑', tip: '同周期从左到右：核电荷数增大，原子半径逐渐减小，金属性减弱，非金属性增强', items: [
    {sym: 'Na', name: '钠', z: 11, shells: [2, 8, 1], r: 186, metal: 5, nonmetal: 1, ox: 'NaOH（强碱）', hyd: '—', note: '最外层 1 个电子，易失电子，强还原性'},
    {sym: 'Mg', name: '镁', z: 12, shells: [2, 8, 2], r: 160, metal: 4, nonmetal: 2, ox: 'Mg(OH)₂（中强碱）', hyd: '—', note: '失 2 个电子，金属性比 Na 弱'},
    {sym: 'Al', name: '铝', z: 13, shells: [2, 8, 3], r: 143, metal: 3, nonmetal: 3, ox: 'Al(OH)₃（两性）', hyd: '—', note: '既溶于强酸又溶于强碱，处于金属与非金属交界'},
    {sym: 'Si', name: '硅', z: 14, shells: [2, 8, 4], r: 117, metal: 2, nonmetal: 4, ox: 'H₂SiO₃（弱酸）', hyd: 'SiH₄（很不稳定）', note: '最外层 4 个电子，非金属性开始显现'},
    {sym: 'P', name: '磷', z: 15, shells: [2, 8, 5], r: 110, metal: 1, nonmetal: 4, ox: 'H₃PO₄（中强酸）', hyd: 'PH₃（不稳定）', note: '易得 3 个电子，非金属性较强'},
    {sym: 'S', name: '硫', z: 16, shells: [2, 8, 6], r: 104, metal: 1, nonmetal: 5, ox: 'H₂SO₄（强酸）', hyd: 'H₂S（较不稳定）', note: '易得 2 个电子，氧化性较强'},
    {sym: 'Cl', name: '氯', z: 17, shells: [2, 8, 7], r: 99, metal: 1, nonmetal: 5, ox: 'HClO₄（最强酸）', hyd: 'HCl（稳定）', note: '最外层 7 个电子，非金属性最强'}
  ]},
  ia: {label: '第ⅠA 族：Li → Cs', short: '同主族：半径↑ 金属性↑ 碱性↑', tip: '同主族从上到下：电子层数增多，原子半径增大，金属性增强，最高价氧化物对应水化物碱性增强', items: [
    {sym: 'Li', name: '锂', z: 3, shells: [2, 1], r: 152, metal: 2, nonmetal: 1, ox: 'LiOH（中强碱）', hyd: '—', note: '电子层最少，金属性在碱金属中最弱'},
    {sym: 'Na', name: '钠', z: 11, shells: [2, 8, 1], r: 186, metal: 3, nonmetal: 1, ox: 'NaOH（强碱）', hyd: '—', note: '与水剧烈反应，浮熔游响红'},
    {sym: 'K', name: '钾', z: 19, shells: [2, 8, 8, 1], r: 227, metal: 4, nonmetal: 1, ox: 'KOH（强碱）', hyd: '—', note: '比钠更活泼，与氧气反应更剧烈'},
    {sym: 'Rb', name: '铷', z: 37, shells: [2, 8, 18, 8, 1], r: 248, metal: 4, nonmetal: 1, ox: 'RbOH（强碱）', hyd: '—', note: '遇水立即反应，甚至爆炸'},
    {sym: 'Cs', name: '铯', z: 55, shells: [2, 8, 18, 18, 8, 1], r: 265, metal: 5, nonmetal: 1, ox: 'CsOH（最强碱）', hyd: '—', note: '最活泼的碱金属，金属性最强'}
  ]},
  viia: {label: '第ⅦA 族：F → I', short: '同主族：半径↑ 非金属性↓ 氢化物稳定性↓', tip: '同主族从上到下：电子层数增多，原子半径增大，非金属性减弱，气态氢化物稳定性减弱', items: [
    {sym: 'F', name: '氟', z: 9, shells: [2, 7], r: 71, metal: 1, nonmetal: 5, ox: '无含氧酸（F 无正价）', hyd: 'HF（很稳定）', note: '非金属性最强，只能得电子'},
    {sym: 'Cl', name: '氯', z: 17, shells: [2, 8, 7], r: 99, metal: 1, nonmetal: 5, ox: 'HClO₄（最强酸）', hyd: 'HCl（稳定）', note: '黄绿色气体，氧化性强'},
    {sym: 'Br', name: '溴', z: 35, shells: [2, 8, 18, 7], r: 114, metal: 1, nonmetal: 4, ox: 'HBrO₄（强酸）', hyd: 'HBr（较稳定）', note: '红棕色液体，氧化性弱于氯'},
    {sym: 'I', name: '碘', z: 53, shells: [2, 8, 18, 18, 7], r: 133, metal: 1, nonmetal: 3, ox: 'HIO₄（强酸，弱于 HBrO₄）', hyd: 'HI（不稳定）', note: '紫黑色固体，易升华，非金属性最弱'}
  ]}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const set = SETS[mode], it = set.items[idx];
  const cx0 = Math.min(170, W * 0.30), cy0 = 180;
  // 分隔线
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(cx0 + 142, 24); ctx.lineTo(cx0 + 142, H - 24); ctx.stroke();
  // 原子核
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(cx0, cy0, 19, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('+' + it.z, cx0, cy0);
  // 电子层
  it.shells.forEach((n, si) => {
    const rad = 30 + si * 20;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.arc(cx0, cy0, rad, 0, Math.PI * 2); ctx.stroke();
    for(let k = 0; k < n; k++){
      const a = -Math.PI / 2 + k * 2 * Math.PI / n + si * 0.35;
      ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(cx0 + Math.cos(a) * rad, cy0 + Math.sin(a) * rad, 2.6, 0, Math.PI * 2); ctx.fill();
    }
  });
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(it.sym + ' 原子结构', cx0, 322);
  // 右侧条形
  const rx = cx0 + 162, rw = W - rx - 18;
  const bars = [
    {name: '原子半径', val: it.r, max: 280, text: it.r + ' pm', color: C.blue},
    {name: '金属性', val: it.metal, max: 5, text: '★'.repeat(it.metal), color: C.amber},
    {name: '非金属性', val: it.nonmetal, max: 5, text: '★'.repeat(it.nonmetal), color: C.teal}
  ];
  bars.forEach((b, i) => {
    const y = 54 + i * 92;
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
    ctx.fillText(b.name, rx, y - 6);
    ctx.textAlign = 'right'; ctx.fillStyle = C.ink; ctx.font = "bold 12px 'JetBrains Mono',monospace";
    ctx.fillText(b.text, rx + rw, y - 6);
    ctx.fillStyle = '#eeede7'; rr(ctx, rx, y, rw, 16, 8); ctx.fill();
    const w = Math.max(6, rw * b.val / b.max);
    ctx.fillStyle = b.color; rr(ctx, rx, y, w, 16, 8); ctx.fill();
  });
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText(set.short, rx, 306);
}
function update(){
  const set = SETS[mode], it = set.items[idx];
  $('elS').textContent = it.sym + ' ' + it.name;
  $('zS').textContent = it.z + ' / ' + it.shells.length;
  $('vS').textContent = it.shells[it.shells.length - 1];
  $('oxS').textContent = it.ox;
  $('idxV').textContent = it.sym;
  $('idxLbl').textContent = set.label;
  $('fb').innerHTML = '<b>' + it.sym + '（' + it.name + '）</b>：' + it.note + '。最高价氧化物对应水化物：<b>' + it.ox + '</b>；气态氢化物：' + it.hyd + '。' + set.tip + '。';
  draw();
}
function setMode(m){
  mode = m; idx = 0;
  const set = SETS[m];
  $('idxSl').max = set.items.length - 1; $('idxSl').value = 0;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x.dataset.m === m));
  update();
}
$('idxSl').addEventListener('input', e => { idx = +e.target.value; update(); });
document.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.m)));
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
ctx = fitCanvas(cvs, H);
update();''',
    explain=dict(
        principle='元素的性质随核电荷数递增呈周期性变化，根本原因是原子核外电子排布呈周期性变化。同周期从左到右：核电荷数增大、电子层数不变，原子半径减小，失电子能力减弱、得电子能力增强，金属性减弱、非金属性增强；同主族从上到下：电子层数增多、原子半径增大，失电子能力增强，金属性增强、非金属性减弱。',
        howto='先选“同周期（第三周期）”，把滑杆从 Na 慢慢拖到 Cl，看左侧原子结构（最外层电子 1→7）和右侧三条性质条的变化；再切到“同主族（ⅠA）”“同主族（ⅦA）”，从上到下拖动，对比半径与金属性/非金属性的反向变化。',
        conclusion='同周期从左到右：原子半径减小，金属性减弱，非金属性增强，最高价氧化物对应水化物碱性减弱、酸性增强（NaOH 强碱 → HClO₄ 最强酸）；同主族从上到下：原子半径增大，金属性增强（Li→Cs），非金属性减弱（F→I），气态氢化物稳定性减弱（HF>HCl>HBr>HI）。',
        pitfall='原子半径比较要先看电子层数，电子层数多的一般半径大（如 Li 152 pm < Na 186 pm）；同周期比较才是从左到右减小。F 没有正价，不存在“最高价含氧酸”，不要写成 HFO₄。金属性/非金属性强弱看的是失/得电子能力，不是单看最外层电子数；判断依据可用：与水或酸反应剧烈程度、最高价氧化物对应水化物的酸碱性、气态氢化物的稳定性。',
    ),
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='滑杆驱动数值与图形同步变化，这里用来体会“位置→性质”的单调递变'),
))

# ───────────────────────── 2. 化学键与分子结构实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/化学键与分子结构实验室.html',
    title='化学键与分子结构实验室',
    subject='化学', grade='高中', topic='化学键与分子结构', difficulty='中', priority='A', cognitive='空间想象',
    desc='旋转观察 CH₄、NH₃、H₂O、CO₂、BF₃ 的球棍模型，理解杂化、孤对电子与空间构型',
    sub='同样是 4 对价层电子对，为什么 CH₄ 是正四面体、NH₃ 是三角锥、H₂O 是 V 形？',
    pedagogy='''V1 动态跃迁: 分子模型持续旋转，可切换 5 种分子观察空间构型
// PEDAGOGY V2 表征桥接: 球棍模型、孤对电子云、键角与杂化类型同步呈现
// PEDAGOGY V4 信号聚焦: 青绿半透明=孤对电子，灰杆=共价键，彩色球=原子
// PEDAGOGY V7 单一认知动作: 空间想象（价层电子对互斥理论）
// PEDAGOGY V8 概念反馈: 切换分子后即时给出价层电子对数、孤对数与构型结论''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">分子</div><div class="stat-val" id="molS" style="color:var(--blue)">CH₄</div></div>
    <div class="stat"><div class="stat-lbl">中心原子杂化</div><div class="stat-val" id="hybS" style="color:var(--teal)">sp³</div></div>
    <div class="stat"><div class="stat-lbl">空间构型</div><div class="stat-val" id="shapeS" style="font-size:14px">正四面体</div></div>
    <div class="stat"><div class="stat-lbl">键角</div><div class="stat-val" id="angS" style="color:var(--amber)">109°28′</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn active" data-m="ch4">CH₄</button>
    <button class="btn" data-m="nh3">NH₃</button>
    <button class="btn" data-m="h2o">H₂O</button>
    <button class="btn" data-m="co2">CO₂</button>
    <button class="btn" data-m="bf3">BF₃</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 390;
let ctx, mol = 'ch4', t = 0, last = 0;
const MOLS = {
  ch4: {name: 'CH₄', center: 'C', hyb: 'sp³', shape: '正四面体', angle: '109°28′', polar: '非极性分子（正负电荷中心重合）',
        pairs: '4 对成键电子，0 对孤对电子',
        atoms: [{e: 'H', d: [1, 1, 1]}, {e: 'H', d: [1, -1, -1]}, {e: 'H', d: [-1, 1, -1]}, {e: 'H', d: [-1, -1, 1]}], lp: [], dbl: false},
  nh3: {name: 'NH₃', center: 'N', hyb: 'sp³', shape: '三角锥形', angle: '107°', polar: '极性分子（孤对电子使正负电荷中心不重合）',
        pairs: '3 对成键电子 + 1 对孤对电子',
        atoms: [{e: 'H', d: [0.94, -0.35, 0]}, {e: 'H', d: [-0.47, -0.35, 0.814]}, {e: 'H', d: [-0.47, -0.35, -0.814]}], lp: [[0, 1, 0]], dbl: false},
  h2o: {name: 'H₂O', center: 'O', hyb: 'sp³', shape: 'V 形（角形）', angle: '104.5°', polar: '极性分子（孤对电子排斥使键角变小）',
        pairs: '2 对成键电子 + 2 对孤对电子',
        atoms: [{e: 'H', d: [-0.79, -0.61, 0]}, {e: 'H', d: [0.79, -0.61, 0]}], lp: [[-0.55, 0.75, 0.35], [0.55, 0.75, -0.35]], dbl: false},
  co2: {name: 'CO₂', center: 'C', hyb: 'sp', shape: '直线形', angle: '180°', polar: '非极性分子（两个 C=O 极性键对称抵消）',
        pairs: '2 对成键电子（两个 σ 键 + 两个 π 键），0 对孤对电子',
        atoms: [{e: 'O', d: [1, 0, 0]}, {e: 'O', d: [-1, 0, 0]}], lp: [], dbl: true},
  bf3: {name: 'BF₃', center: 'B', hyb: 'sp²', shape: '平面三角形', angle: '120°', polar: '非极性分子（平面内对称分布）',
        pairs: '3 对成键电子，0 对孤对电子',
        atoms: [{e: 'F', d: [1, 0, 0]}, {e: 'F', d: [-0.5, 0, 0.866]}, {e: 'F', d: [-0.5, 0, -0.866]}], lp: [], dbl: false}
};
const COL = {C: '#3d3a35', H: '#f4f3ee', N: '#2a5c8f', O: '#b84040', B: '#b58a5a', F: '#0f6e56'};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const m = MOLS[mol], cx = W / 2, cy = 186, S = 130;
  const a = t * 0.55, b = 0.36;
  const ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
  function proj(d, len){
    const x = d[0] * len, y = d[1] * len, z = d[2] * len;
    const x1 = x * ca - z * sa, z1 = x * sa + z * ca;
    const y1 = y * cb - z1 * sb, z2 = y * sb + z1 * cb;
    const p = 1 + z2 * 0.16;
    return {x: cx + x1 * S * p, y: cy - y1 * S * p, z: z2, p: p};
  }
  // 孤对电子云
  m.lp.forEach(d => {
    const p = proj(d, 0.95);
    const rx = 20 * p.p, ry = 28 * p.p;
    ctx.fillStyle = 'rgba(15,110,86,.16)';
    ctx.beginPath(); ctx.ellipse(p.x, p.y, rx, ry, Math.atan2(p.y - cy, p.x - cx) + Math.PI / 2, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(15,110,86,.45)'; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.fillStyle = C.teal;
    ctx.beginPath(); ctx.arc(p.x - 5 * p.p, p.y, 2.6 * p.p, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(p.x + 5 * p.p, p.y, 2.6 * p.p, 0, Math.PI * 2); ctx.fill();
  });
  // 键
  m.atoms.forEach(at => {
    const p = proj(at.d, 1);
    ctx.strokeStyle = '#8a877f'; ctx.lineWidth = 4.5; ctx.lineCap = 'round';
    if(m.dbl){
      const dx = p.x - cx, dy = p.y - cy, L = Math.hypot(dx, dy) || 1;
      const nx = -dy / L * 3.2, ny = dx / L * 3.2;
      ctx.lineWidth = 3.2;
      ctx.beginPath(); ctx.moveTo(cx + nx, cy + ny); ctx.lineTo(p.x + nx, p.y + ny); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx - nx, cy - ny); ctx.lineTo(p.x - nx, p.y - ny); ctx.stroke();
    } else {
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(p.x, p.y); ctx.stroke();
    }
  });
  // 中心原子
  const rc = 15 * (1 + 0 * 0.16);
  ctx.fillStyle = COL[m.center]; ctx.beginPath(); ctx.arc(cx, cy, rc, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(m.center, cx, cy);
  // 配位原子（按深度排序）
  const list = m.atoms.map(at => ({at: at, p: proj(at.d, 1)})).sort((u, v) => u.p.z - v.p.z);
  list.forEach(o => {
    const r = 12 * o.p.p;
    ctx.beginPath(); ctx.arc(o.p.x, o.p.y, r, 0, Math.PI * 2);
    ctx.fillStyle = COL[o.at.e]; ctx.fill();
    if(o.at.e === 'H'){ ctx.strokeStyle = '#b8b6ae'; ctx.lineWidth = 1.5; ctx.stroke(); }
    ctx.fillStyle = o.at.e === 'H' ? C.ink : '#fff';
    ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(o.at.e, o.p.x, o.p.y);
  });
  // 底部说明
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText(m.shape + ' · 键角 ' + m.angle + ' · 中心原子 ' + m.hyb + ' 杂化', cx, H - 10);
}
function update(){
  const m = MOLS[mol];
  $('molS').textContent = m.name;
  $('hybS').textContent = m.hyb;
  $('shapeS').textContent = m.shape;
  $('angS').textContent = m.angle;
  $('fb').innerHTML = '<b>' + m.name + '</b>：中心原子 ' + m.center + '，价层电子对：' + m.pairs + '；空间构型 <b>' + m.shape + '</b>，键角 ' + m.angle + '，' + m.hyb + ' 杂化；' + m.polar + '。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
document.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => {
  mol = b.dataset.m;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
ctx = fitCanvas(cvs, H);
update(); requestAnimationFrame(loop);''',
    explain=dict(
        principle='价层电子对互斥理论（VSEPR）：中心原子价层电子对（成键电子对 + 孤对电子）相互排斥，尽可能远离，从而决定空间构型。2 对 → 直线形（sp，180°）；3 对 → 平面三角形（sp²，120°）；4 对 → 四面体（sp³，109°28′）。孤对电子排斥力比成键电子对大，会把键角压小：CH₄ 109°28′ > NH₃ 107° > H₂O 104.5°。',
        howto='依次点击 CH₄、NH₃、H₂O、CO₂、BF₃，观察球棍模型旋转时的空间排布；注意 NH₃ 和 H₂O 上青绿色的孤对电子云，以及下方键角、构型与杂化类型的变化。',
        conclusion='CH₄：sp³、正四面体、109°28′、非极性；NH₃：sp³、三角锥、107°、极性；H₂O：sp³、V 形、104.5°、极性；CO₂：sp、直线形、180°、非极性；BF₃：sp²、平面三角形、120°、非极性。',
        pitfall='价层电子对数 = σ 键电子对数 + 孤对电子数，双键/三键只按 1 对 σ 键算（CO₂ 中 C 是 2 对，不是 4 对）；杂化类型看价层电子对数而不是看分子构型（H₂O 是 V 形但 O 仍是 sp³）；键有极性 ≠ 分子有极性，要看空间是否对称（CO₂ 有极性键但是非极性分子）；NH₃ 的孤对电子在 N 上，不是“第四个 H”。',
    ),
    mathlink=dict(href='../../数学/初中/几何体表面积探索器.html', name='几何体表面积探索器',
                  note='旋转三维几何体观察空间关系，这里用来建立分子空间构型的直觉'),
))

# ───────────────────────── 3. 盐类水解与溶液酸碱性实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/盐类水解与溶液酸碱性实验室.html',
    title='盐类水解与溶液酸碱性实验室',
    subject='化学', grade='高中', topic='盐类水解', difficulty='中', priority='A', cognitive='模拟',
    desc='选择不同盐溶液并调节温度，观察 pH、溶液颜色与水解程度的变化',
    sub='NaCl 溶液显中性，CH₃COONa 和 NH₄Cl 为什么一个显碱性、一个显酸性？',
    pedagogy='''V1 动态跃迁: 温度滑杆连续改变 pH 读数、指示剂颜色与水解程度条
// PEDAGOGY V2 表征桥接: 烧杯离子、pH 色标、水解方程式与读数同步
// PEDAGOGY V4 信号聚焦: 紫=碱性、橙红=酸性、绿=中性；色标指针指示 pH
// PEDAGOGY V6 动作-数学一致: 升温→水解平衡右移→水解程度增大→pH 偏离中性点
// PEDAGOGY V7 单一认知动作: 模拟（盐类水解）
// PEDAGOGY V8 概念反馈: 即时给出“谁弱谁水解、谁强显谁性”的结论''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">盐溶液</div><div class="stat-val" id="saltS" style="color:var(--blue);font-size:14px">CH₃COONa</div></div>
    <div class="stat"><div class="stat-lbl">盐的类型</div><div class="stat-val" id="typeS" style="font-size:14px">强碱弱酸盐</div></div>
    <div class="stat"><div class="stat-lbl">溶液 pH</div><div class="stat-val" id="phS" style="color:var(--teal)">8.88</div></div>
    <div class="stat"><div class="stat-lbl">水解程度 α</div><div class="stat-val" id="alS" style="color:var(--amber);font-size:13px">7.6×10⁻⁵</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">选择盐溶液（浓度均为 0.1 mol/L）</span></div><div class="btn-row">
      <button class="btn active" data-s="naac">CH₃COONa</button>
      <button class="btn" data-s="nh4cl">NH₄Cl</button>
      <button class="btn" data-s="nacl">NaCl</button>
      <button class="btn" data-s="na2co3">Na₂CO₃</button>
      <button class="btn" data-s="alcl3">AlCl₃</button>
    </div></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">温度（水解是吸热过程）</span><span class="ctrl-val" id="tV">25 °C</span></div><input type="range" id="tSl" min="25" max="75" step="5" value="25"></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, salt = 'naac', T = 25;
const SALTS = {
  naac: {name: 'CH₃COONa 溶液', short: 'CH₃COONa', type: '强碱弱酸盐', kind: 'base',
         eq: 'CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻', Ka: 1.75e-5, c: 0.1, cation: 'Na⁺', anion: 'CH₃COO⁻',
         hint: 'CH₃COO⁻ 结合水电离出的 H⁺ 生成弱酸 CH₃COOH，留下 OH⁻，溶液显碱性'},
  nh4cl: {name: 'NH₄Cl 溶液', short: 'NH₄Cl', type: '强酸弱碱盐', kind: 'acid',
          eq: 'NH₄⁺ + H₂O ⇌ NH₃·H₂O + H⁺', Kb: 1.8e-5, c: 0.1, cation: 'NH₄⁺', anion: 'Cl⁻',
          hint: 'NH₄⁺ 结合水电离出的 OH⁻ 生成弱碱 NH₃·H₂O，留下 H⁺，溶液显酸性'},
  nacl: {name: 'NaCl 溶液', short: 'NaCl', type: '强酸强碱盐', kind: 'neutral',
         eq: '不水解：Na⁺、Cl⁻ 都不与 H⁺ 或 OH⁻ 结合', c: 0.1, cation: 'Na⁺', anion: 'Cl⁻',
         hint: '对应的酸和碱都是强电解质，离子不结合 H⁺/OH⁻，水的电离平衡不被破坏，溶液显中性'},
  na2co3: {name: 'Na₂CO₃ 溶液', short: 'Na₂CO₃', type: '强碱弱酸盐', kind: 'base',
           eq: 'CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻', Ka: 5.6e-11, c: 0.1, cation: 'Na⁺', anion: 'CO₃²⁻',
           hint: 'CO₃²⁻ 分步水解，第一步就结合 H⁺ 生成 HCO₃⁻，溶液显较强碱性（俗称纯碱）'},
  alcl3: {name: 'AlCl₃ 溶液', short: 'AlCl₃', type: '强酸弱碱盐', kind: 'acid',
          eq: 'Al³⁺ + 3H₂O ⇌ Al(OH)₃ + 3H⁺', Kb: 1e-9, c: 0.1, cation: 'Al³⁺', anion: 'Cl⁻',
          hint: 'Al³⁺ 电荷高、半径小，水解程度较大，溶液显酸性'}
};
function calc(){
  const s = SALTS[salt];
  const pKw = 14 - 0.0333 * (T - 25);
  if(s.kind === 'neutral') return {pH: pKw / 2, pKw: pKw, alpha: 0, kind: 'neutral'};
  const Kw = Math.pow(10, -pKw);
  if(s.kind === 'base'){
    const Kh = Kw / s.Ka, oh = Math.sqrt(Kh * s.c);
    return {pH: pKw + Math.log10(oh), pKw: pKw, alpha: oh / s.c, kind: 'base'};
  }
  const Kh = Kw / s.Kb, h = Math.sqrt(Kh * s.c);
  return {pH: -Math.log10(h), pKw: pKw, alpha: h / s.c, kind: 'acid'};
}
const SUP = {'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'};
function sci(x){
  if(x === 0) return '0';
  const e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
  return m.toFixed(1) + '×10' + String(e).split('').map(ch => SUP[ch] || ch).join('');
}
function colorOf(pH, pKw){
  const d = pH - pKw / 2;
  if(d > 0.3) return {fill: 'rgba(122,95,168,.28)', stroke: '#7a5fa8', label: '碱性'};
  if(d < -0.3) return {fill: 'rgba(196,106,58,.28)', stroke: '#c46a3a', label: '酸性'};
  return {fill: 'rgba(63,138,90,.24)', stroke: '#3f8a5a', label: '中性'};
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const s = SALTS[salt], r = calc(), col = colorOf(r.pH, r.pKw);
  const bx = W * 0.08, by = 78, bw = Math.min(400, W * 0.56), bh = 184;
  // 烧杯
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
  ctx.fillStyle = col.fill; ctx.fillRect(bx + 3, by + 34, bw - 6, bh - 36);
  // 离子
  const ions = [];
  for(let i = 0; i < 5; i++) ions.push({t: s.cation, c: C.blue, s: 1});
  for(let i = 0; i < 5; i++) ions.push({t: s.anion, c: C.teal, s: -1});
  ctx.font = "bold 10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ions.forEach((io, i) => {
    const x = bx + 44 + ((i * 67) % Math.max(1, bw - 88)) + Math.sin(T * 0.1 + i * 1.7) * 5;
    const y = by + 60 + ((i * 43) % Math.max(1, bh - 92)) + Math.cos(T * 0.08 + i * 2.1) * 4;
    const tw = ctx.measureText(io.t).width + 14;
    ctx.fillStyle = io.c + '22'; rr(ctx, x - tw / 2, y - 10, tw, 20, 10); ctx.fill();
    ctx.fillStyle = io.c; ctx.fillText(io.t, x, y);
  });
  // 烧杯下方标签
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(s.name + '（0.1 mol/L，' + T + ' °C）', bx + bw / 2, by + bh + 12);
  ctx.fillStyle = col.stroke; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
  ctx.fillText(col.label, bx + bw / 2, by + bh + 32);
  // 右侧 pH 色标
  const sx = W - 114, sy = 36, sh = 250, sw = 16;
  const bands = [['#c0392b', 0, 3], ['#e67e22', 3, 6], ['#3f8a5a', 6, 8], ['#2a5c8f', 8, 11], ['#6c4a9e', 11, 14]];
  bands.forEach(b => {
    const y0 = sy + sh - (b[2] / 14) * sh, y1 = sy + sh - (b[1] / 14) * sh;
    ctx.fillStyle = b[0]; ctx.globalAlpha = 0.75; ctx.fillRect(sx, y0, sw, y1 - y0); ctx.globalAlpha = 1;
  });
  // 刻度
  ctx.fillStyle = C.ink2; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  [0, 4, 7, 10, 14].forEach(v => {
    const y = sy + sh - (v / 14) * sh;
    ctx.fillText(String(v), sx - 5, y);
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(sx - 3, y); ctx.lineTo(sx, y); ctx.stroke();
  });
  // 中性线
  const ny = sy + sh - (r.pKw / 2 / 14) * sh;
  ctx.strokeStyle = '#3f8a5a'; ctx.setLineDash([4, 3]); ctx.lineWidth = 1.2;
  ctx.beginPath(); ctx.moveTo(sx - 6, ny); ctx.lineTo(sx + sw + 40, ny); ctx.stroke(); ctx.setLineDash([]);
  // 指针
  const py = sy + sh - (r.pH / 14) * sh;
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.moveTo(sx - 4, py); ctx.lineTo(sx - 14, py - 6); ctx.lineTo(sx - 14, py + 6); ctx.closePath(); ctx.fill();
  ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left';
  const isNeutral = Math.abs(r.pH - r.pKw / 2) < 0.05;
  if(isNeutral){
    ctx.fillStyle = '#3f8a5a'; ctx.fillText('中性 pH ' + r.pH.toFixed(2), sx + sw + 4, py + 10);
  } else {
    ctx.fillStyle = '#3f8a5a'; ctx.font = "10px 'Noto Sans SC',sans-serif";
    ctx.fillText('中性 ' + (r.pKw / 2).toFixed(1), sx + sw + 46, ny);
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'JetBrains Mono',monospace";
    ctx.fillText('pH ' + r.pH.toFixed(2), sx + sw + 4, py + 10);
  }
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('pH 色标', sx + sw / 2, sy + sh + 8);
}
function update(){
  const s = SALTS[salt], r = calc();
  $('saltS').textContent = s.short;
  $('typeS').textContent = s.type;
  $('phS').textContent = r.pH.toFixed(2);
  $('alS').textContent = s.kind === 'neutral' ? '不水解' : sci(r.alpha * 100) + '%';
  $('tV').textContent = T + ' °C';
  const dir = s.kind === 'neutral' ? '不水解' : (r.alpha > 0.001 ? '水解较明显' : '水解程度很小');
  $('fb').innerHTML = '<b>' + s.name + '</b>（' + s.type + '）：' + s.eq + '。<br>' + s.hint + '。当前 ' + T + ' °C，pH = <b>' + r.pH.toFixed(2) + '</b>，' + dir + (s.kind === 'neutral' ? '' : '；升温促进水解，水解程度增大') + '。规律：<b>谁弱谁水解，谁强显谁性；都强显中性；都弱看相对强弱</b>。';
  draw();
}
document.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => {
  salt = b.dataset.s;
  document.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('tSl').addEventListener('input', e => { T = +e.target.value; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
ctx = fitCanvas(cvs, H);
update();''',
    explain=dict(
        principle='盐类水解的实质：盐电离出的弱酸阴离子或弱碱阳离子与水电离出的 H⁺ 或 OH⁻ 结合生成弱电解质，破坏了水的电离平衡，使溶液显酸性或碱性。规律“谁弱谁水解，谁强显谁性；都强显中性；都弱看相对强弱”。水解是吸热过程（中和反应的逆反应），升温促进水解；加水稀释也促进水解。',
        howto='依次点击 CH₃COONa、NH₄Cl、NaCl、Na₂CO₃、AlCl₃，观察烧杯颜色、pH 色标指针和水解程度；再固定某一种盐，把温度滑杆从 25 °C 拖到 75 °C，看 pH 与水解程度的变化（注意中性点 pH 也会随温度降低）。',
        conclusion='CH₃COONa、Na₂CO₃ 显碱性（CH₃COO⁻、CO₃²⁻ 水解生成 OH⁻）；NH₄Cl、AlCl₃ 显酸性（NH₄⁺、Al³⁺ 水解生成 H⁺）；NaCl 不水解显中性。升温水解程度增大：0.1 mol/L CH₃COONa 的 pH 由 25 °C 的 8.88 降到 75 °C 的约 8.0 左右，但相对中性点仍显碱性。',
        pitfall='盐溶液显酸碱性不能看盐本身是“酸还是碱”，要看离子是否水解；NaHCO₃ 显碱性而 NaHSO₄ 显酸性（HSO₄⁻ 直接电离出 H⁺，不是水解）；水解程度一般很小，书写方程式用“⇌”且不标气体/沉淀符号（双水解彻底时才用“=”）；比较 pH 时要注意温度，100 °C 时中性 pH 约为 6，不能拿 7 当标准。',
    ),
    mathlink=dict(href='../../数学/高中/对数指数函数比较.html', name='对数指数函数比较',
                  note='pH = −lg c(H⁺)，用对数把浓度数量级压缩成 0~14 的刻度'),
))

# ───────────────────────── 4. 沉淀溶解平衡与 Ksp 实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/沉淀溶解平衡与Ksp实验室.html',
    title='沉淀溶解平衡与 Ksp 实验室',
    subject='化学', grade='高中', topic='沉淀溶解平衡', difficulty='中', priority='A', cognitive='模拟',
    desc='调节等浓度离子的浓度，比较 Q 与 Ksp 的大小，观察沉淀生成并判断溶液状态',
    sub='Q 和 Ksp 到底谁大才会产生沉淀？改变离子浓度，烧杯里会发生什么？',
    pedagogy='''V1 动态跃迁: 拖动浓度滑杆，离子数、沉淀颗粒与 Q/Ksp 指针连续变化
// PEDAGOGY V2 表征桥接: 烧杯沉淀、Q/Ksp 对数标尺与读数同步
// PEDAGOGY V4 信号聚焦: 彩色沉淀表示析出，红色指针表示过饱和
// PEDAGOGY V6 动作-数学一致: 浓度按对数增大→Q 按平方增大→越过 Ksp 开始沉淀
// PEDAGOGY V7 单一认知动作: 模拟（溶度积规则）
// PEDAGOGY V8 概念反馈: 即时判定“不饱和 / 饱和 / 过饱和”并给出溶度积规则''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">难溶电解质</div><div class="stat-val" id="saltS" style="color:var(--blue)">AgCl</div></div>
    <div class="stat"><div class="stat-lbl">Ksp（25 °C）</div><div class="stat-val" id="kspS" style="color:var(--teal)">1.8×10⁻¹⁰</div></div>
    <div class="stat"><div class="stat-lbl">离子积 Q = c²</div><div class="stat-val" id="qS" style="color:var(--amber)">1.0×10⁻⁸</div></div>
    <div class="stat"><div class="stat-lbl">溶液状态</div><div class="stat-val" id="stS" style="font-size:14px">过饱和，有沉淀</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">选择难溶电解质</span></div><div class="btn-row">
      <button class="btn active" data-s="agcl">AgCl</button>
      <button class="btn" data-s="agbr">AgBr</button>
      <button class="btn" data-s="agi">AgI</button>
      <button class="btn" data-s="caco3">CaCO₃</button>
      <button class="btn" data-s="baso4">BaSO₄</button>
    </div></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">混合前 c(阳离子)=c(阴离子)</span><span class="ctrl-val" id="cV">1.0×10⁻⁴ mol/L</span></div><input type="range" id="cSl" min="0" max="60" step="1" value="40"></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, salt = 'agcl', idx = 40;
const SALTS = {
  agcl: {name: 'AgCl', ksp: 1.8e-10, ions: 'Ag⁺、Cl⁻', pcolor: '#e6e6e0', pstroke: '#b0b0a6', ptext: '白色沉淀', eq: 'AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq)'},
  agbr: {name: 'AgBr', ksp: 5.4e-13, ions: 'Ag⁺、Br⁻', pcolor: '#f2e3a0', pstroke: '#c9b25a', ptext: '淡黄色沉淀', eq: 'AgBr(s) ⇌ Ag⁺(aq) + Br⁻(aq)'},
  agi: {name: 'AgI', ksp: 8.5e-17, ions: 'Ag⁺、I⁻', pcolor: '#f0d24a', pstroke: '#c9a82a', ptext: '黄色沉淀', eq: 'AgI(s) ⇌ Ag⁺(aq) + I⁻(aq)'},
  caco3: {name: 'CaCO₃', ksp: 3.4e-9, ions: 'Ca²⁺、CO₃²⁻', pcolor: '#e6e6e0', pstroke: '#b0b0a6', ptext: '白色沉淀', eq: 'CaCO₃(s) ⇌ Ca²⁺(aq) + CO₃²⁻(aq)'},
  baso4: {name: 'BaSO₄', ksp: 1.1e-10, ions: 'Ba²⁺、SO₄²⁻', pcolor: '#e6e6e0', pstroke: '#b0b0a6', ptext: '白色沉淀', eq: 'BaSO₄(s) ⇌ Ba²⁺(aq) + SO₄²⁻(aq)'}
};
const SUP = {'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'};
function sci(x){
  if(x === 0) return '0';
  const e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
  return m.toFixed(1) + '×10' + String(e).split('').map(ch => SUP[ch] || ch).join('');
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const s = SALTS[salt];
  const c = Math.pow(10, -8 + idx * 0.1), Q = c * c, ratio = Q / s.ksp;
  const bx = W * 0.10, by = 48, bw = Math.min(240, W * 0.40), bh = 176;
  // 烧杯
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
  ctx.fillStyle = 'rgba(42,92,143,.10)'; ctx.fillRect(bx + 3, by + 30, bw - 6, bh - 32);
  // 沉淀
  if(ratio > 1){
    const amt = Math.min(1, Math.log10(ratio) / 4);
    const n = Math.round(12 + amt * 40);
    for(let i = 0; i < n; i++){
      const px = bx + 10 + ((i * 47) % (bw - 20));
      const py = by + bh - 6 - ((i * 13) % Math.max(6, amt * 26));
      ctx.fillStyle = s.pcolor; ctx.strokeStyle = s.pstroke; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.arc(px, py, 3 + (i % 2), 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    }
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText(s.ptext, bx + bw / 2, by + bh - 34);
  } else {
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('溶液澄清，无沉淀', bx + bw / 2, by + bh - 14);
  }
  // 自由离子（浓度越高越多）
  const nIon = Math.round(2 + (idx / 60) * 8);
  for(let i = 0; i < nIon; i++){
    const x = bx + 18 + ((i * 41) % (bw - 36)), y = by + 44 + ((i * 29) % (bh - 74));
    ctx.fillStyle = i % 2 ? C.blue : C.teal;
    ctx.beginPath(); ctx.arc(x, y, 3.5, 0, Math.PI * 2); ctx.fill();
  }
  // 烧杯标签
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(s.name + ' 饱和溶液体系', bx + bw / 2, by + bh + 12);
  // 右侧 Q/Ksp 对数标尺
  const gx = bx + bw + 36, gw = W - gx - 26, gy = 92;
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('Q 与 Ksp 比较（对数标尺）', gx, gy - 24);
  ctx.fillStyle = '#eeede7'; rr(ctx, gx, gy, gw, 18, 9); ctx.fill();
  const frac = Math.max(0, Math.min(1, (Math.log10(ratio) + 4) / 8));
  ctx.fillStyle = ratio > 1 ? C.red : C.teal; rr(ctx, gx, gy, Math.max(6, gw * frac), 18, 9); ctx.fill();
  // 1 的位置（ratio=1 → frac=0.5）
  const mx = gx + gw * 0.5;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(mx, gy - 5); ctx.lineTo(mx, gy + 23); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('Q = Ksp', mx, gy + 28);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('Q < Ksp 不饱和', gx + gw * 0.24, gy + 48);
  ctx.fillText('Q > Ksp 过饱和', gx + gw * 0.76, gy + 48);
  // Q/Ksp 数值
  ctx.fillStyle = ratio > 1 ? C.red : C.teal; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('Q / Ksp = ' + sci(ratio), gx, gy + 76);
  // 底部离子浓度
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('c(阳离子) = c(阴离子) = ' + sci(c) + ' mol/L', gx, gy + 102);
  ctx.fillText('Q = c(阳离子)·c(阴离子) = c²', gx, gy + 122);
}
function update(){
  const s = SALTS[salt];
  const c = Math.pow(10, -8 + idx * 0.1), Q = c * c, ratio = Q / s.ksp;
  let st;
  if(ratio > 1.05) st = '过饱和，有沉淀';
  else if(ratio > 0.95) st = '饱和（溶解平衡）';
  else st = '不饱和，无沉淀';
  $('saltS').textContent = s.name;
  $('kspS').textContent = sci(s.ksp);
  $('qS').textContent = sci(Q);
  $('stS').textContent = st;
  $('stS').style.color = ratio > 1 ? 'var(--red)' : (ratio > 0.95 ? 'var(--amber)' : 'var(--teal)');
  $('cV').textContent = sci(c) + ' mol/L';
  $('fb').innerHTML = '<b>' + s.name + '</b>：' + s.eq + '，Ksp = ' + sci(s.ksp) + '。当前 Q = ' + sci(Q) + '，Q/Ksp = ' + sci(ratio) + ' → <b>' + st + '</b>。溶度积规则：Q &gt; Ksp 时析出沉淀（过饱和），Q = Ksp 时达到溶解平衡（饱和），Q &lt; Ksp 时不饱和。沉淀转化的方向是<b>向 Ksp 更小的沉淀转化</b>：AgCl → AgBr → AgI → Ag₂S。';
  draw();
}
document.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => {
  salt = b.dataset.s;
  document.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('cSl').addEventListener('input', e => { idx = +e.target.value; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
ctx = fitCanvas(cvs, H);
update();''',
    explain=dict(
        principle='难溶电解质在水中存在溶解平衡：AgCl(s) ⇌ Ag⁺(aq) + Cl⁻(aq)，平衡常数 Ksp = c(Ag⁺)·c(Cl⁻)。离子积 Q = c(阳离子)·c(阴离子)（化学计量数次幂的乘积）。溶度积规则：Q > Ksp → 溶液过饱和，析出沉淀；Q = Ksp → 饱和溶液，处于溶解平衡；Q < Ksp → 不饱和，无沉淀。Ksp 只随温度变化，与离子浓度无关。',
        howto='选一种难溶电解质，把浓度滑杆从左拖到右（浓度按 10 的幂次增大），观察烧杯里沉淀从无到有、Q 的读数和 Q/Ksp 指针越过中线的过程；再换 AgCl、AgBr、AgI 对比它们的 Ksp 和“开始沉淀”的浓度高低。',
        conclusion='等浓度混合时 Q = c²，开始沉淀的临界浓度 c = √Ksp：AgCl 约 1.3×10⁻⁵ mol/L，AgBr 约 7.3×10⁻⁷ mol/L，AgI 约 9.2×10⁻⁹ mol/L。Ksp 越小越难溶，越容易沉淀；向 AgCl 悬浊液滴加 KI 会转化为黄色 AgI，因为 AgI 的 Ksp 更小。',
        pitfall='Ksp 表达式要按化学计量数写指数：Mg(OH)₂ 的 Ksp = c(Mg²⁺)·c²(OH⁻)，不是 c²；Ksp 只与温度有关，加水稀释不会改变 Ksp，但会使 Q 减小；同类型（如 AB 型）难溶物才能直接用 Ksp 比较溶解度大小，不同类型（AB 与 A₂B 型）不能直接比 Ksp；沉淀完全通常指离子浓度 ≤ 1×10⁻⁵ mol/L。',
    ),
    mathlink=dict(href='../../数学/高中/指数增长衰减模拟器.html', name='指数增长衰减模拟器',
                  note='浓度按 10 的幂次变化、沉淀量随对数刻度增长，用来体会对数标尺'),
))

# ───────────────────────── 5. 电解池与电镀实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/电解池与电镀实验室.html',
    title='电解池与电镀实验室',
    subject='化学', grade='高中', topic='电解池', difficulty='中', priority='A', cognitive='模拟',
    desc='切换电解 CuCl₂、电镀铜、氯碱工业、电解水四个装置，观察阴阳极产物与电极反应',
    sub='接通直流电后，为什么阳极和阴极上发生的反应完全不同？',
    pedagogy='''V1 动态跃迁: 离子定向移动、电极气泡与析出物持续动画
// PEDAGOGY V2 表征桥接: 装置图、阴阳极产物、电极反应式与总反应同步
// PEDAGOGY V4 信号聚焦: 蓝=阳离子/阴极，青绿=阴离子/阳极，气泡=气体产物
// PEDAGOGY V7 单一认知动作: 模拟（电解池原理）
// PEDAGOGY V8 概念反馈: 切换装置后即时归纳“阳极氧化、阴极还原”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">装置</div><div class="stat-val" id="devS" style="color:var(--blue);font-size:13px">电解 CuCl₂ 溶液</div></div>
    <div class="stat"><div class="stat-lbl">阳极（+）产物</div><div class="stat-val" id="anS" style="color:var(--teal);font-size:13px">Cl₂</div></div>
    <div class="stat"><div class="stat-lbl">阴极（−）产物</div><div class="stat-val" id="caS" style="color:var(--amber);font-size:13px">Cu</div></div>
    <div class="stat"><div class="stat-lbl">反应类型</div><div class="stat-val" id="eqS" style="font-size:13px">阳极氧化 · 阴极还原</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn active" data-d="cucl2">电解 CuCl₂ 溶液</button>
    <button class="btn" data-d="plating">电镀铜（铁钉镀铜）</button>
    <button class="btn" data-d="chloralkali">氯碱工业</button>
    <button class="btn" data-d="water">电解水</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, dev = 'cucl2', t = 0, last = 0;
const DEVS = {
  cucl2: {name: '电解 CuCl₂ 溶液', anode: '2Cl⁻ − 2e⁻ = Cl₂↑', cathode: 'Cu²⁺ + 2e⁻ = Cu',
          total: 'CuCl₂ --电解--> Cu + Cl₂↑', anP: 'Cl₂（黄绿色气体）', caP: 'Cu（红色固体）',
          note: '惰性电极电解 CuCl₂：阳极 Cl⁻ 失电子生成 Cl₂，阴极 Cu²⁺ 得电子析出红色的铜，溶液蓝色逐渐变浅',
          gasA: true, gasC: false, depC: true, depColor: '#c0603a', anColor: '#5a9e3a'},
  plating: {name: '电镀铜（铁钉镀铜）', anode: 'Cu − 2e⁻ = Cu²⁺（铜片溶解）', cathode: 'Cu²⁺ + 2e⁻ = Cu（铁钉表面析出铜）',
            total: '电镀：阳极铜片溶解、阴极铁钉镀铜，CuSO₄ 溶液浓度基本不变', anP: '铜片溶解（Cu²⁺ 进入溶液）', caP: '铁钉表面析出红色铜',
            note: '电镀时镀层金属（铜）作阳极、待镀金属（铁钉）作阴极，电镀液含 Cu²⁺；阳极溶解的 Cu 与阴极析出的 Cu 相等，溶液中 c(Cu²⁺) 基本不变',
            gasA: false, gasC: false, depC: true, depColor: '#c0603a', anColor: '#c0603a'},
  chloralkali: {name: '氯碱工业（电解饱和食盐水）', anode: '2Cl⁻ − 2e⁻ = Cl₂↑', cathode: '2H₂O + 2e⁻ = H₂↑ + 2OH⁻',
                total: '2NaCl + 2H₂O --电解--> 2NaOH + H₂↑ + Cl₂↑', anP: 'Cl₂（黄绿色气体）', caP: 'H₂（无色气体），阴极区生成 NaOH',
                note: '饱和食盐水电解：阳极 Cl⁻ 失电子生成 Cl₂，阴极 H⁺ 得电子生成 H₂、同时留下 OH⁻；用阳离子交换膜隔开两极，得到 NaOH、H₂、Cl₂',
                gasA: true, gasC: true, depC: false, depColor: '#c0603a', anColor: '#5a9e3a'},
  water: {name: '电解水（加少量 NaOH 增强导电性）', anode: '4OH⁻ − 4e⁻ = O₂↑ + 2H₂O', cathode: '4H⁺ + 4e⁻ = 2H₂↑',
          total: '2H₂O --电解--> 2H₂↑ + O₂↑（体积比 2:1）', anP: 'O₂（无色气体）', caP: 'H₂（无色气体）',
          note: '电解水时阳极产生 O₂、阴极产生 H₂，体积比 V(H₂):V(O₂) = 2:1；加少量 NaOH 或 Na₂SO₄ 只是为了增强导电性',
          gasA: true, gasC: true, depC: false, depColor: '#c0603a', anColor: '#2a5c8f'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const d = DEVS[dev];
  const cx = W / 2;
  const bx = cx - 130, by = 108, bw = 260, bh = 168;
  // 烧杯
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
  ctx.fillStyle = dev === 'cucl2' ? 'rgba(42,92,143,.18)' : 'rgba(42,92,143,.10)';
  ctx.fillRect(bx + 3, by + 26, bw - 6, bh - 28);
  // 电极
  const exL = cx - 74, exR = cx + 58, ew = 16, ey = 76, eh = 158;
  ctx.fillStyle = dev === 'plating' ? '#8a6a4a' : '#5a5852';
  rr(ctx, exL, ey, ew, eh, 3); ctx.fill();
  ctx.fillStyle = dev === 'plating' ? '#c0603a' : '#3d3a35';
  rr(ctx, exR, ey, ew, eh, 3); ctx.fill();
  if(dev === 'plating'){
    // 阳极铜片变薄，阴极铁钉镀铜层变厚
    const k = 0.5 + 0.5 * Math.sin(t * 0.6);
    ctx.fillStyle = '#c0603a';
    ctx.fillRect(exR - 3, ey + 20, ew + 6, eh - 30);
  }
  // 电源
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
  rr(ctx, cx - 44, 20, 88, 30, 6); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('−  ═══  +', cx, 36);
  // 导线
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx - 44, 36); ctx.lineTo(exL + ew / 2, 36); ctx.lineTo(exL + ew / 2, ey); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx + 44, 36); ctx.lineTo(exR + ew / 2, 36); ctx.lineTo(exR + ew / 2, ey); ctx.stroke();
  // 电极标签
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('阴极（−）', exL + ew / 2, by + bh + 8);
  ctx.fillText('阳极（+）', exR + ew / 2, by + bh + 8);
  // 离子定向移动
  for(let i = 0; i < 8; i++){
    const ph = (t * 0.35 + i / 8) % 1;
    // 阳离子 → 阴极（向左）
    const x1 = bx + 20 + (1 - ph) * (exL - bx - 26);
    const y1 = by + 50 + ((i * 31) % (bh - 74));
    ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(x1, y1, 4, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 7px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('+', x1, y1);
    // 阴离子 → 阳极（向右）
    const x2 = exR + ew + 12 + ph * (bx + bw - exR - ew - 26);
    const y2 = by + 50 + (((i + 3) * 29) % (bh - 74));
    ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(x2, y2, 4, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.fillText('−', x2, y2);
  }
  // 阳极气泡
  if(d.gasA){
    for(let i = 0; i < 10; i++){
      const ph = (t * 0.9 + i * 0.13) % 1;
      ctx.fillStyle = d.anColor; ctx.globalAlpha = 0.75;
      ctx.beginPath(); ctx.arc(exR + ew / 2 + Math.sin(i * 2 + t * 3) * 7, ey + eh - 12 - ph * 120, 3 + (i % 2), 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = 1;
    }
  }
  // 阴极气泡 / 析出物
  if(d.gasC){
    for(let i = 0; i < 10; i++){
      const ph = (t * 0.8 + i * 0.15) % 1;
      ctx.fillStyle = C.blue; ctx.globalAlpha = 0.55;
      ctx.beginPath(); ctx.arc(exL + ew / 2 + Math.sin(i * 3 + t * 2) * 7, ey + eh - 12 - ph * 120, 3 + (i % 2), 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = 1;
    }
  }
  if(d.depC){
    const k = Math.min(1, t * 0.25);
    ctx.fillStyle = d.depColor;
    for(let i = 0; i < 26; i++){
      if(i / 26 > k) break;
      const yy = ey + 26 + ((i * 17) % (eh - 40));
      ctx.beginPath(); ctx.arc(exL - 3 + (i % 2) * 5, yy, 3, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 底部装置名
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(d.name, cx, by + bh + 30);
}
function update(){
  const d = DEVS[dev];
  $('devS').textContent = d.name;
  $('anS').textContent = d.anP;
  $('caS').textContent = d.caP;
  $('eqS').textContent = '阳极氧化 · 阴极还原';
  $('fb').innerHTML = '<b>' + d.name + '</b>：' + d.note + '。<br>阳极（+，氧化反应）：<b>' + d.anode + '</b>；阴极（−，还原反应）：<b>' + d.cathode + '</b>。总反应：<b>' + d.total + '</b>。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  t += dt; draw(); requestAnimationFrame(loop);
}
document.querySelectorAll('[data-d]').forEach(b => b.addEventListener('click', () => {
  dev = b.dataset.d; t = 0;
  document.querySelectorAll('[data-d]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
ctx = fitCanvas(cvs, H);
update(); requestAnimationFrame(loop);''',
    explain=dict(
        principle='电解池把电能转化为化学能：与电源正极相连的是阳极，发生氧化反应（失电子）；与电源负极相连的是阴极，发生还原反应（得电子）。阳离子移向阴极、阴离子移向阳极。惰性电极电解时，阳极看阴离子放电顺序（S²⁻ > I⁻ > Br⁻ > Cl⁻ > OH⁻ > 含氧酸根），阴极看阳离子放电顺序（Ag⁺ > Cu²⁺ > H⁺ > Na⁺）。',
        howto='依次切换“电解 CuCl₂ 溶液”“电镀铜”“氯碱工业”“电解水”，观察阴阳极的气泡或析出物、蓝色阳离子向阴极移动与青绿色阴离子向阳极移动的方向；对照下方说明中的电极反应式。',
        conclusion='电解 CuCl₂：阳极 2Cl⁻−2e⁻=Cl₂↑、阴极 Cu²⁺+2e⁻=Cu，总反应 CuCl₂→Cu+Cl₂↑；电镀铜：阳极为铜片溶解、阴极为铁钉镀铜，电镀液浓度基本不变；氯碱工业：阳极 Cl₂、阴极 H₂ 和 NaOH；电解水：阳极 O₂、阴极 H₂，体积比 1:2。',
        pitfall='阳极不一定是“正极材料溶解”：惰性电极（石墨、Pt）电解时阳极是溶液中的阴离子放电；电镀时阳极必须是镀层金属且本身溶解；电解水时 H₂ 在阴极、O₂ 在阳极，体积比 2:1 不要记反；阴极区生成 NaOH 是因为 H⁺ 放电后留下 OH⁻，不是 Na⁺ 放电；书写电极反应要配平电荷（电子数 = 化合价变化 × 原子数）。',
    ),
    mathlink=dict(href='../../数学/初中/有理数数轴实验室.html', name='有理数数轴实验室',
                  note='电子转移与化合价升降对应正负电荷的得失，用数轴理解电荷守恒'),
))
