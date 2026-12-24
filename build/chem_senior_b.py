# -*- coding: utf-8 -*-
"""化学 · 高中（下）：氧化还原、电子排布与能级、弱酸电离平衡。"""

TOOLS = []

# ───────────────────────── 5. 氧化还原电子转移实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/氧化还原电子转移实验室.html',
    mathlink=dict(href='../../数学/初中/天平方程模型.html', name='天平方程模型',
                  note='得失电子总数相等，配平就像让天平两边的电子数相等'),
    title='氧化还原反应电子转移实验室',
    subject='化学', grade='高中', topic='氧化还原反应', difficulty='高', priority='A', cognitive='分解',
    desc='分步标化合价、找电子转移、写双线桥，观察还原剂失电子与氧化剂得电子的过程，理解得失电子守恒',
    sub='一步一步拆开氧化还原反应：谁失电子、谁得电子、转移了几个电子',
    pedagogy='''V1 动态跃迁: 电子转移用动画呈现，静态方程式看不出电子流动
// PEDAGOGY V2 表征桥接: 方程式、化合价、电子转移、双线桥文字同步呈现
// PEDAGOGY V3 分步揭示: 观察反应→标化合价→电子转移→守恒总结，逐步展开
// PEDAGOGY V5 操作先于符号: 先看电子移动，再写半反应
// PEDAGOGY V7 单一认知动作: 分解（把氧化还原反应分解为氧化与还原两个半反应）
// PEDAGOGY V8 概念反馈: 揭示"还原剂失电子被氧化、氧化剂得电子被还原，得失电子守恒"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">氧化剂</div><div class="stat-val" id="oxStat" style="font-size:13px;color:var(--amber)">CuSO₄</div></div>
    <div class="stat"><div class="stat-lbl">还原剂</div><div class="stat-val" id="redStat" style="font-size:13px;color:var(--blue)">Fe</div></div>
    <div class="stat"><div class="stat-lbl">失电子数</div><div class="stat-val" id="loseStat" style="color:var(--blue)">2 e⁻</div></div>
    <div class="stat"><div class="stat-lbl">得电子数</div><div class="stat-val" id="gainStat" style="color:var(--amber)">2 e⁻</div></div>
    <div class="stat"><div class="stat-lbl">转移电子总数</div><div class="stat-val" id="tStat" style="color:var(--teal)">2 e⁻</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" data-rx="0">Fe + CuSO₄</button>
        <button class="btn" data-rx="1">Zn + HCl</button>
        <button class="btn" data-rx="2">Na + Cl₂</button>
        <button class="btn" data-rx="3">Cu + AgNO₃</button>
      </div>
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="nextBtn">下一步：标化合价 →</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note" id="stepNote">第 1/4 步：观察反应</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 440;
let ctx;
const RX = [
  {eq:'Fe + CuSO₄ = FeSO₄ + Cu', red:'Fe', ox:'CuSO₄（Cu²⁺）', redChange:'0 → +2', oxChange:'+2 → 0', redHalf:'Fe − 2e⁻ → Fe²⁺（被氧化）', oxHalf:'Cu²⁺ + 2e⁻ → Cu（被还原）', n:2, oxEl:'Cu', redEl:'Fe'},
  {eq:'Zn + 2HCl = ZnCl₂ + H₂↑', red:'Zn', ox:'HCl（H⁺）', redChange:'0 → +2', oxChange:'+1 → 0', redHalf:'Zn − 2e⁻ → Zn²⁺（被氧化）', oxHalf:'2H⁺ + 2e⁻ → H₂（被还原）', n:2, oxEl:'H', redEl:'Zn'},
  {eq:'2Na + Cl₂ = 2NaCl', red:'Na', ox:'Cl₂', redChange:'0 → +1', oxChange:'0 → −1', redHalf:'2Na − 2e⁻ → 2Na⁺（被氧化）', oxHalf:'Cl₂ + 2e⁻ → 2Cl⁻（被还原）', n:2, oxEl:'Cl', redEl:'Na'},
  {eq:'Cu + 2AgNO₃ = Cu(NO₃)₂ + 2Ag', red:'Cu', ox:'AgNO₃（Ag⁺）', redChange:'0 → +2', oxChange:'+1 → 0', redHalf:'Cu − 2e⁻ → Cu²⁺（被氧化）', oxHalf:'2Ag⁺ + 2e⁻ → 2Ag（被还原）', n:2, oxEl:'Ag', redEl:'Cu'}
];
let rxIdx = 0, step = 0, time = 0, lastTs = 0, raf = null, lastW = 0;
const STEP_NAMES = ['观察反应', '标化合价', '电子转移', '守恒总结'];

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const rx = RX[rxIdx];

  // 步骤指示
  ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let i = 0; i < 4; i++){
    const sx = W * (0.14 + i * 0.24);
    ctx.fillStyle = i <= step ? C.blue : C.border;
    ctx.beginPath(); ctx.arc(sx, 22, 6, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = i <= step ? C.ink : C.ink3;
    ctx.fillText(STEP_NAMES[i], sx, 34);
  }
  // 方程式
  ctx.fillStyle = C.ink; ctx.font = "bold 16px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(rx.eq, W / 2, 84);

  // 两个半反应盒子
  const bw = Math.min(230, W * 0.40), bh = 88, by = 118;
  const lx = W * 0.06, rxBox = W * 0.94 - bw;
  function box(x, title, name, change, color){
    ctx.fillStyle = C.surface; ctx.strokeStyle = color; ctx.lineWidth = 2;
    rr(ctx, x, by, bw, bh, 10); ctx.fill(); ctx.stroke();
    ctx.fillStyle = color; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText(title, x + 10, by + 8);
    ctx.fillStyle = C.ink; ctx.font = "bold 15px 'Noto Sans SC',sans-serif";
    ctx.fillText(name, x + 10, by + 28);
    if(step >= 1){
      ctx.fillStyle = color; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
      ctx.fillText(change, x + bw - 10, by + 62);
    }
  }
  box(lx, '还原剂（失电子）', rx.red, rx.redChange, C.blue);
  box(rxBox, '氧化剂（得电子）', rx.ox, rx.oxChange, C.amber);

  // 电子动画
  if(step >= 2){
    const x1 = lx + bw, x2 = rxBox, midX = (x1 + x2) / 2, midY = by - 26;
    for(let k = 0; k < rx.n; k++){
      const ph = (time * 0.35 + k / rx.n) % 1;
      const ex = (1 - ph) * (1 - ph) * x1 + 2 * (1 - ph) * ph * midX + ph * ph * x2;
      const ey = (1 - ph) * (1 - ph) * (by + 44) + 2 * (1 - ph) * ph * (midY - 20) + ph * ph * (by + 44);
      ctx.fillStyle = C.teal;
      ctx.beginPath(); ctx.arc(ex, ey, 8, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = "bold 8px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('e⁻', ex, ey);
    }
    // 双线桥标注
    ctx.fillStyle = C.blue; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('失 ' + rx.n + 'e⁻，化合价升高 → 被氧化', lx, 232);
    ctx.fillStyle = C.amber; ctx.textAlign = 'right';
    ctx.fillText('得 ' + rx.n + 'e⁻，化合价降低 → 被还原', rxBox + bw, 232);
    // 半反应式
    ctx.fillStyle = C.blue; ctx.font = "12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(rx.redHalf, W / 2, 272);
    ctx.fillStyle = C.amber;
    ctx.fillText(rx.oxHalf, W / 2, 302);
  } else {
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(step === 0 ? '先看反应物和生成物，想一想哪些元素的化合价发生了变化' : '化合价升高的元素在还原剂中，降低的元素在氧化剂中', W / 2, 250);
  }

  // 总结
  if(step >= 3){
    ctx.fillStyle = C.teal; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('失电子总数 = 得电子总数 = ' + rx.n + ' e⁻（得失电子守恒）', W / 2, 352);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
    ctx.fillText('据此配平：氧化剂得电子数 = 还原剂失电子数', W / 2, 380);
  }

  // 面板
  document.getElementById('oxStat').textContent = rx.ox;
  document.getElementById('redStat').textContent = rx.red;
  document.getElementById('loseStat').textContent = rx.n + ' e⁻';
  document.getElementById('gainStat').textContent = rx.n + ' e⁻';
  document.getElementById('tStat').textContent = rx.n + ' e⁻';
  document.getElementById('stepNote').textContent = '第 ' + (step + 1) + '/4 步：' + STEP_NAMES[step];
  const nextBtn = document.getElementById('nextBtn');
  nextBtn.textContent = step === 0 ? '下一步：标化合价 →' : step === 1 ? '下一步：电子转移 →' : step === 2 ? '下一步：守恒总结 →' : '已完成 ✓';
  nextBtn.disabled = step >= 3;

  document.getElementById('fb').innerHTML =
    `${rx.eq}：<b>${rx.red}</b> 失电子、化合价升高（${rx.redChange}），被氧化，是还原剂；<b>${rx.ox}</b> 得电子、化合价降低（${rx.oxChange}），被还原，是氧化剂。反应中转移电子总数 = ${rx.n} e⁻，失电子总数 = 得电子总数（得失电子守恒）。口诀：升失氧（化合价升高、失电子、被氧化）、降得还（化合价降低、得电子、被还原）。`;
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

document.querySelectorAll('.btn[data-rx]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-rx]').forEach(x => x.classList.remove('active'));
  b.classList.add('active'); rxIdx = +b.dataset.rx; step = 0; draw();
}));
document.getElementById('nextBtn').addEventListener('click', () => { if(step < 3){ step++; draw(); } });
document.getElementById('resetBtn').addEventListener('click', () => {
  step = 0; rxIdx = 0;
  document.querySelectorAll('.btn[data-rx]').forEach(x => x.classList.toggle('active', x.dataset.rx === '0'));
  draw();
});

function setup(){ lastW = cvs.getBoundingClientRect().width; ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 6. 电子排布与能级实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/电子排布与能级实验室.html',
    mathlink=dict(href='../../数学/高中/数列求和堆叠图工具.html', name='数列求和堆叠图',
                  note='电子逐个填入能级，像数列逐项累加堆叠成总数'),
    title='电子排布与能级实验室',
    subject='化学', grade='高中', topic='原子结构与性质', difficulty='高', priority='B', cognitive='累积',
    desc='逐级填充电子，观察 1s→2s→2p→3s→3p→4s→3d→4p 能级顺序与轨道表示式，理解构造原理、泡利原理与洪特规则',
    sub='一个一个往能级里填电子，看电子怎样按能量最低原理排布到各个轨道',
    pedagogy='''V1 动态跃迁: 电子逐个填充的过程动态可见，静态排布式难以展示顺序
// PEDAGOGY V2 表征桥接: 能级轨道图、电子层示意图、排布式、未成对电子数同步更新
// PEDAGOGY V5 操作先于符号: 先逐个填充看顺序，再由反馈归纳三条规则
// PEDAGOGY V7 单一认知动作: 累积（电子按能级顺序逐个累积填充）
// PEDAGOGY V8 概念反馈: 揭示"构造原理、泡利原理、洪特规则"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">原子序数 Z</div><div class="stat-val" id="zStat" style="color:var(--blue)">26</div></div>
    <div class="stat"><div class="stat-lbl">元素</div><div class="stat-val" id="elStat" style="font-size:15px">铁 Fe</div></div>
    <div class="stat"><div class="stat-lbl">电子排布式</div><div class="stat-val" id="cfgStat" style="font-size:11px;color:var(--teal)">1s² 2s² 2p⁶ …</div></div>
    <div class="stat"><div class="stat-lbl">电子层排布</div><div class="stat-val" id="shStat" style="font-size:13px;color:var(--ink)">2, 8, 14, 2</div></div>
    <div class="stat"><div class="stat-lbl">未成对电子数</div><div class="stat-val" id="uStat" style="color:var(--amber)">4</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="ctrl-head"><span class="ctrl-lbl">原子序数 Z（1–36）</span><span class="ctrl-val" id="zLbl">26</span></div>
      <input type="range" id="zSl" min="1" max="36" step="1" value="26">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="prevBtn">← 减一个电子</button>
        <button class="btn" id="nextBtn">加一个电子 →</button>
        <button class="btn" id="playBtn">▶ 逐个填充</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 460;
let ctx;
const zSl = document.getElementById('zSl');
const playBtn = document.getElementById('playBtn');
const NAMES = ['', '氢', '氦', '锂', '铍', '硼', '碳', '氮', '氧', '氟', '氖', '钠', '镁', '铝', '硅', '磷', '硫', '氯', '氩', '钾', '钙', '钪', '钛', '钒', '铬', '锰', '铁', '钴', '镍', '铜', '锌', '镓', '锗', '砷', '硒', '溴', '氪'];
const SYMS = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca', 'Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn', 'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr'];
const ORDER = [
  {name:'1s', cap:2}, {name:'2s', cap:2}, {name:'2p', cap:6}, {name:'3s', cap:2},
  {name:'3p', cap:6}, {name:'4s', cap:2}, {name:'3d', cap:10}, {name:'4p', cap:6}
];
const LADDER = ['4p', '3d', '4s', '3p', '3s', '2p', '2s', '1s'];
const SUP = {1:'¹', 2:'²', 3:'³', 4:'⁴', 5:'⁵', 6:'⁶', 10:'¹⁰'};
let timer = null;

function configOf(Z){
  let left = Z;
  const map = {};
  ORDER.forEach(o => {
    const take = Math.min(left, o.cap);
    left -= take;
    const orbitals = o.cap / 2;
    const arr = new Array(orbitals).fill(0);
    const single = Math.min(take, orbitals);
    for(let i = 0; i < single; i++) arr[i] = 1;
    let rest = take - single;
    for(let i = 0; rest > 0; i++){ arr[i] = 2; rest--; }
    map[o.name] = arr;
  });
  // 特例：Cr、Cu 的半充满/全充满更稳定
  if(Z === 24){ map['4s'] = [1]; map['3d'] = [1, 1, 1, 1, 1]; }
  if(Z === 29){ map['4s'] = [1]; map['3d'] = [2, 2, 2, 2, 2]; }
  return map;
}
function cfgString(map){
  const order = ['1s', '2s', '2p', '3s', '3p', '3d', '4s', '4p'];
  return order.map(name => {
    const e = map[name].reduce((a, b) => a + b, 0);
    return e ? name + SUP[e] : '';
  }).filter(Boolean).join(' ');
}
function shellsOf(map){
  const sh = [0, 0, 0, 0];
  Object.keys(map).forEach(name => {
    const n = +name[0];
    sh[n - 1] += map[name].reduce((a, b) => a + b, 0);
  });
  while(sh.length && sh[sh.length - 1] === 0) sh.pop();
  return sh;
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const Z = +zSl.value;
  const map = configOf(Z);
  const shells = shellsOf(map);
  const unpaired = Object.keys(map).reduce((s, k) => s + map[k].filter(v => v === 1).length, 0);

  // ── 能级图（左） ──
  const lx = 16, boxW = 13, boxH = 22, gap = 4;
  const topY = 62, rowH = 46;
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('能级轨道（能量由低到高）', lx, 18);
  LADDER.forEach((name, idx) => {
    const y = topY + idx * rowH;
    const arr = map[name] || [];
    ctx.fillStyle = C.ink2; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(name, lx, y + boxH / 2);
    const startX = lx + 34;
    arr.forEach((v, oi) => {
      const bx = startX + oi * (boxW + gap);
      ctx.fillStyle = C.surface; ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2;
      ctx.strokeRect(bx, y, boxW, boxH);
      if(v >= 1){
        ctx.fillStyle = C.blue; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(v === 1 ? '↑' : '↑↓', bx + boxW / 2, y + boxH / 2);
      }
    });
  });

  // ── 电子层图（右） ──
  const cx = W * 0.79, cy = 214;
  const baseR = Math.min(22, W * 0.055);
  const stepR = baseR * 0.9;
  shells.forEach((cnt, si) => {
    const R = baseR + si * stepR;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    for(let i = 0; i < cnt; i++){
      const ang = (i / cnt) * Math.PI * 2 - Math.PI / 2 + si * 0.3;
      const ex = cx + R * Math.cos(ang), ey = cy + R * Math.sin(ang);
      ctx.fillStyle = C.teal;
      ctx.beginPath(); ctx.arc(ex, ey, Math.max(2.2, baseR * 0.1), 0, Math.PI * 2); ctx.fill();
    }
  });
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(cx, cy, 15, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('+' + Z, cx, cy);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('电子层示意', cx, cy + baseR + (shells.length - 1) * stepR + 16);
  ctx.fillStyle = C.ink; ctx.font = "bold 22px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
  ctx.fillText(SYMS[Z], W - 16, 16);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText(NAMES[Z], W - 16, 44);

  // 面板
  document.getElementById('zStat').textContent = Z;
  document.getElementById('elStat').textContent = NAMES[Z] + ' ' + SYMS[Z];
  document.getElementById('cfgStat').textContent = cfgString(map);
  document.getElementById('shStat').textContent = shells.join(', ');
  document.getElementById('uStat').textContent = unpaired;
  document.getElementById('zLbl').textContent = Z;

  let special = '';
  if(Z === 24) special = ' 注意：Cr 的 3d 轨道半充满（3d⁵4s¹）更稳定，是构造原理的特例。';
  if(Z === 29) special = ' 注意：Cu 的 3d 轨道全充满（3d¹⁰4s¹）更稳定，是构造原理的特例。';
  document.getElementById('fb').innerHTML =
    `Z = ${Z}（${NAMES[Z]} ${SYMS[Z]}）：电子排布式 <b>${cfgString(map)}</b>，电子层排布 ${shells.join(', ')}，未成对电子 ${unpaired} 个。电子总是先占据能量最低的轨道（<b>构造原理</b>，填充顺序 1s→2s→2p→3s→3p→4s→3d→4p）；每个轨道最多容纳 2 个自旋相反的电子（<b>泡利原理</b>）；能量相同的轨道先各占一个、自旋平行（<b>洪特规则</b>）。${special}`;
}

function stopPlay(){
  if(timer){ clearInterval(timer); timer = null; }
  playBtn.textContent = '▶ 逐个填充';
}
playBtn.addEventListener('click', () => {
  if(timer){ stopPlay(); return; }
  zSl.value = '1'; draw();
  playBtn.textContent = '⏸ 填充中…';
  timer = setInterval(() => {
    let z = +zSl.value;
    if(z >= 36){ stopPlay(); return; }
    zSl.value = String(z + 1); draw();
  }, 110);
});
document.getElementById('prevBtn').addEventListener('click', () => { stopPlay(); zSl.value = String(Math.max(1, +zSl.value - 1)); draw(); });
document.getElementById('nextBtn').addEventListener('click', () => { stopPlay(); zSl.value = String(Math.min(36, +zSl.value + 1)); draw(); });
zSl.addEventListener('input', () => { stopPlay(); draw(); });
document.getElementById('resetBtn').addEventListener('click', () => { stopPlay(); zSl.value = '26'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))

# ───────────────────────── 7. 弱酸电离平衡实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/高中/弱酸电离平衡实验室.html',
    title='弱酸电离平衡实验室',
    subject='化学', grade='高中', topic='弱电解质的电离平衡', difficulty='高', priority='A', cognitive='比较',
    desc='对比同浓度醋酸与盐酸的 pH 和电离度，观察稀释对电离平衡的影响，理解弱电解质的电离平衡',
    sub='改变醋酸浓度，看它的 pH 与盐酸差多少、电离度又怎样随稀释而变化',
    pedagogy='''V1 动态跃迁: 浓度变化→pH 曲线与电离度连续变化
// PEDAGOGY V2 表征桥接: pH-c 曲线、微观粒子示意、电离度数值同步更新
// PEDAGOGY V5 操作先于符号: 先调浓度看差异，再由反馈归纳弱酸部分电离
// PEDAGOGY V7 单一认知动作: 比较（比较弱酸与强酸在同浓度下的 pH）
// PEDAGOGY V8 概念反馈: 揭示"弱酸只有部分电离、存在电离平衡，稀释时电离度增大但 pH 增大"''',
    mathlink=dict(href='../../数学/高中/对数指数函数比较.html', name='对数与指数函数',
                  note='pH = −lg[H⁺]，pH 与浓度呈对数关系，弱酸曲线因此高于强酸'),
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">浓度 c</div><div class="stat-val" id="cStat" style="color:var(--blue)">0.100 mol/L</div></div>
    <div class="stat"><div class="stat-lbl">醋酸 pH</div><div class="stat-val" id="pHwStat" style="color:var(--teal)">2.87</div></div>
    <div class="stat"><div class="stat-lbl">电离度 α</div><div class="stat-val" id="aStat" style="color:var(--amber)">1.34%</div></div>
    <div class="stat"><div class="stat-lbl">同浓度盐酸 pH</div><div class="stat-val" id="pHsStat" style="color:var(--ink)">1.00</div></div>
    <div class="stat"><div class="stat-lbl">[H⁺] 醋酸</div><div class="stat-val" id="hStat" style="color:var(--teal)">1.34×10⁻³</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="ctrl-head"><span class="ctrl-lbl">醋酸浓度 c（对数刻度：0.001 ~ 1 mol/L）</span><span class="ctrl-val" id="cLbl">0.100 mol/L</span></div>
      <input type="range" id="cSl" min="0" max="30" step="1" value="20">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">醋酸 Ka = 1.8×10⁻⁵；盐酸为强酸，完全电离</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 430;
let ctx;
const cSl = document.getElementById('cSl');
const Ka = 1.8e-5;

function cOf(){ return Math.pow(10, -3 + (+cSl.value) / 10); }
function weakH(c){ return (-Ka + Math.sqrt(Ka * Ka + 4 * Ka * c)) / 2; }
function pHof(h){ return -Math.log10(h); }

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const c = cOf();
  const hw = weakH(c), pHw = pHof(hw), alpha = hw / c;
  const pHs = pHof(c);

  // ── pH-c 曲线 ──
  const gx0 = 52, gx1 = W - 24, gy0 = 58, gy1 = 236;
  const xToP = lc => gx0 + (lc + 3) / 3 * (gx1 - gx0); // lc = log10(c) ∈ [-3,0]
  const yToP = ph => gy1 - ph / 4.5 * (gy1 - gy0);
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let i = 0; i <= 3; i++){ ctx.beginPath(); ctx.moveTo(xToP(-3 + i), gy0); ctx.lineTo(xToP(-3 + i), gy1); ctx.stroke(); }
  for(let ph = 0; ph <= 4; ph++){ ctx.beginPath(); ctx.moveTo(gx0, yToP(ph)); ctx.lineTo(gx1, yToP(ph)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(gx0, gy0); ctx.lineTo(gx0, gy1); ctx.lineTo(gx1, gy1); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ['0.001','0.01','0.1','1'].forEach((lab, i) => ctx.fillText(lab, xToP(-3 + i), gy1 + 4));
  ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let ph = 0; ph <= 4; ph++) ctx.fillText(String(ph), gx0 - 5, yToP(ph));
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('pH', gx0 - 34, gy0 - 16);
  ctx.textAlign = 'right'; ctx.textBaseline = 'bottom';
  ctx.fillText('c / (mol·L⁻¹)', gx1, gy1 + 22);
  // 强酸曲线
  ctx.strokeStyle = C.amber; ctx.lineWidth = 2.5; ctx.setLineDash([6, 4]);
  ctx.beginPath();
  for(let i = 0; i <= 120; i++){
    const lc = -3 + 3 * i / 120;
    const ph = -lc;
    i === 0 ? ctx.moveTo(xToP(lc), yToP(ph)) : ctx.lineTo(xToP(lc), yToP(ph));
  }
  ctx.stroke(); ctx.setLineDash([]);
  // 弱酸曲线
  ctx.strokeStyle = C.teal; ctx.lineWidth = 3;
  ctx.beginPath();
  for(let i = 0; i <= 160; i++){
    const lc = -3 + 3 * i / 160;
    const ph = pHof(weakH(Math.pow(10, lc)));
    i === 0 ? ctx.moveTo(xToP(lc), yToP(ph)) : ctx.lineTo(xToP(lc), yToP(ph));
  }
  ctx.stroke();
  // 当前点
  const lc = Math.log10(c);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(xToP(lc), yToP(pHw), 5.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(xToP(lc), yToP(pHs), 5, 0, Math.PI * 2); ctx.fill();
  // 图例
  ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.teal; ctx.fillRect(gx0 + 6, gy0 + 8, 14, 4); ctx.fillStyle = C.ink2; ctx.fillText('醋酸（弱酸）', gx0 + 26, gy0 + 10);
  ctx.fillStyle = C.amber; ctx.fillRect(gx0 + 116, gy0 + 8, 14, 4); ctx.fillStyle = C.ink2; ctx.fillText('盐酸（强酸）', gx0 + 136, gy0 + 10);

  // ── 微观示意 ──
  const bx0 = W * 0.30, bx1 = W * 0.70, bTop = 272, bBot = 412;
  ctx.fillStyle = 'rgba(15,110,86,0.06)';
  ctx.fillRect(bx0 + 4, 292, bx1 - bx0 - 8, bBot - 296);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx0, bTop); ctx.lineTo(bx0, bBot); ctx.lineTo(bx1, bBot); ctx.lineTo(bx1, bTop); ctx.stroke();
  const total = 20;
  const ionized = Math.max(1, Math.min(total, Math.round(alpha * total)));
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('微观示意：约 ' + ionized + ' / ' + total + ' 个醋酸分子电离', bx0, bTop - 4);
  const cols = 5, rows = 4;
  const cw = (bx1 - bx0 - 24) / cols, ch = (bBot - 300) / rows;
  for(let i = 0; i < total; i++){
    const r = Math.floor(i / cols), col = i % cols;
    const x = bx0 + 16 + cw * (col + 0.5), y = 300 + ch * (r + 0.5);
    if(i < ionized){
      // 电离：H⁺ 与 Ac⁻ 分开
      ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(x - 9, y, 5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = "bold 7px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('+', x - 9, y);
      ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(x + 8, y, 6, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.fillText('−', x + 8, y);
    } else {
      ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(x - 5, y, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath(); ctx.arc(x + 5, y, 5.5, 0, Math.PI * 2); ctx.fill();
    }
  }

  // 面板
  document.getElementById('cStat').textContent = c >= 0.1 ? fx(c, 3) + ' mol/L' : fx(c, 4) + ' mol/L';
  document.getElementById('pHwStat').textContent = fx(pHw, 2);
  document.getElementById('aStat').textContent = (alpha * 100).toFixed(2) + '%';
  document.getElementById('pHsStat').textContent = fx(pHs, 2);
  document.getElementById('hStat').textContent = hw.toExponential(2).replace('e-', '×10⁻').replace('+', '');
  document.getElementById('cLbl').textContent = fx(c, 4) + ' mol/L';

  document.getElementById('fb').innerHTML =
    `c = ${fx(c, 4)} mol/L：醋酸（弱酸）pH = <b>${fx(pHw, 2)}</b>，电离度 α = <b>${(alpha * 100).toFixed(2)}%</b>；同浓度盐酸 pH = ${fx(pHs, 2)}。弱酸只有一小部分分子电离，溶液中存在电离平衡 CH₃COOH ⇌ CH₃COO⁻ + H⁺；稀释时电离度增大，但 [H⁺] 减小、pH 增大；同浓度时弱酸的 pH 大于强酸。`;
}

cSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => { cSl.value = '20'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))
