# -*- coding: utf-8 -*-
"""化学 · 初中（上）：三态变化、原子构成、元素周期表、质量守恒。"""

TOOLS = []

# ───────────────────────── 1. 物质三态变化实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/物质三态变化实验室.html',
    mathlink=dict(href='../../数学/高中/分段函数编辑器.html', name='分段函数编辑器',
                  note='升温曲线在熔点/沸点出现平台，三态变化对应分段函数的水平段'),
    title='物质三态变化实验室',
    subject='化学', grade='初中', topic='物质的三态变化', difficulty='低', priority='A', cognitive='模拟',
    desc='调节温度观察水分子在固态、液态、气态中的排列与运动，理解三态变化是物理变化',
    sub='拖动温度滑杆，看水分子怎样从整齐排列的冰变成自由运动的水蒸气',
    pedagogy='''V1 动态跃迁: 分子运动随温度连续变化，静态图无法展示"运动快慢与间隔"
// PEDAGOGY V2 表征桥接: 温度、分子模型、状态标签、数值同步更新
// PEDAGOGY V5 操作先于符号: 先观察分子变化，再由反馈归纳三态特征
// PEDAGOGY V6 动作-数学一致: 温度升高→分子运动加剧→间隔变大
// PEDAGOGY V7 单一认知动作: 模拟（分子运动的动态模拟）
// PEDAGOGY V8 概念反馈: 揭示"三态变化只是分子间隔和运动状态改变，分子本身不变"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tStat" style="color:var(--blue)">25 °C</div></div>
    <div class="stat"><div class="stat-lbl">状态</div><div class="stat-val" id="stStat" style="color:var(--teal)">液态</div></div>
    <div class="stat"><div class="stat-lbl">分子间隔</div><div class="stat-val" id="gapStat" style="font-size:14px">较大</div></div>
    <div class="stat"><div class="stat-lbl">分子运动</div><div class="stat-val" id="mvStat" style="font-size:14px">可相互滑动</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="ctrl-head"><span class="ctrl-lbl">温度 T（水的熔点 0°C，沸点 100°C）</span><span class="ctrl-val" id="tLbl">25 °C</span></div>
      <input type="range" id="tSl" min="-20" max="120" step="1" value="25">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" data-t="-10">❄ 固态（-10°C）</button>
        <button class="btn" data-t="40">💧 液态（40°C）</button>
        <button class="btn" data-t="110">☁ 气态（110°C）</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const tSl = document.getElementById('tSl');
const N = 36;
let particles = [];
let state = '';
let lastW = 0, time = 0, lastTs = 0, raf = null;

function box(W){
  return {x0: W * 0.16, x1: W * 0.84, y0: 76, y1: 356};
}

function initParticles(W){
  const b = box(W);
  particles = [];
  if(state === '固态'){
    const cols = 6, rows = 6, sp = 21;
    const cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2;
    for(let r = 0; r < rows; r++){
      for(let c = 0; c < cols; c++){
        const hx = cx - (cols - 1) * sp / 2 + c * sp;
        const hy = cy - (rows - 1) * sp / 2 + r * sp;
        particles.push({hx, hy, x: hx, y: hy, phase: Math.random() * Math.PI * 2});
      }
    }
  } else if(state === '液态'){
    const top = b.y0 + (b.y1 - b.y0) * 0.42;
    for(let i = 0; i < N; i++){
      particles.push({
        x: b.x0 + 14 + Math.random() * (b.x1 - b.x0 - 28),
        y: top + 10 + Math.random() * (b.y1 - top - 24),
        vx: (Math.random() - 0.5) * 2, vy: (Math.random() - 0.5) * 2
      });
    }
  } else {
    for(let i = 0; i < N; i++){
      particles.push({
        x: b.x0 + 14 + Math.random() * (b.x1 - b.x0 - 28),
        y: b.y0 + 14 + Math.random() * (b.y1 - b.y0 - 28),
        vx: (Math.random() - 0.5) * 2, vy: (Math.random() - 0.5) * 2
      });
    }
  }
}

function stateOf(T){
  if(T < 0) return '固态';
  if(T <= 100) return '液态';
  return '气态';
}

function step(dt, T, W){
  const b = box(W);
  const st = stateOf(T);
  if(st !== state){ state = st; initParticles(W); }
  const t = T;
  if(state === '固态'){
    const amp = 1 + (t + 20) * 0.07;
    particles.forEach(p => {
      p.x = p.hx + Math.sin(time * 4 + p.phase) * amp;
      p.y = p.hy + Math.cos(time * 3.3 + p.phase * 1.6) * amp;
    });
  } else if(state === '液态'){
    const top = b.y0 + (b.y1 - b.y0) * 0.42;
    const sp = 22 + (t + 20) * 0.35;
    particles.forEach(p => {
      const m = Math.hypot(p.vx, p.vy) || 1;
      p.x += p.vx / m * sp * dt;
      p.y += p.vy / m * sp * dt;
      if(p.x < b.x0 + 12){ p.x = b.x0 + 12; p.vx = Math.abs(p.vx); }
      if(p.x > b.x1 - 12){ p.x = b.x1 - 12; p.vx = -Math.abs(p.vx); }
      if(p.y < top + 8){ p.y = top + 8; p.vy = Math.abs(p.vy); }
      if(p.y > b.y1 - 12){ p.y = b.y1 - 12; p.vy = -Math.abs(p.vy); }
    });
  } else {
    const sp = 60 + (t + 20) * 1.1;
    particles.forEach(p => {
      const m = Math.hypot(p.vx, p.vy) || 1;
      p.x += p.vx / m * sp * dt;
      p.y += p.vy / m * sp * dt;
      if(p.x < b.x0 + 12){ p.x = b.x0 + 12; p.vx = Math.abs(p.vx); }
      if(p.x > b.x1 - 12){ p.x = b.x1 - 12; p.vx = -Math.abs(p.vx); }
      if(p.y < b.y0 + 12){ p.y = b.y0 + 12; p.vy = Math.abs(p.vy); }
      if(p.y > b.y1 - 12){ p.y = b.y1 - 12; p.vy = -Math.abs(p.vy); }
    });
  }
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const T = +tSl.value, st = stateOf(T);
  const b = box(W);

  // 容器
  ctx.fillStyle = 'rgba(42,92,143,0.05)';
  rr(ctx, b.x0, b.y0, b.x1 - b.x0, b.y1 - b.y0, 10); ctx.fill();
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  rr(ctx, b.x0, b.y0, b.x1 - b.x0, b.y1 - b.y0, 10); ctx.stroke();

  // 状态背景
  if(st === '固态'){
    ctx.fillStyle = 'rgba(42,92,143,0.16)';
    rr(ctx, (b.x0 + b.x1) / 2 - 74, (b.y0 + b.y1) / 2 - 74, 148, 148, 14); ctx.fill();
  } else if(st === '液态'){
    const top = b.y0 + (b.y1 - b.y0) * 0.42;
    ctx.fillStyle = 'rgba(42,92,143,0.13)';
    ctx.fillRect(b.x0 + 3, top, b.x1 - b.x0 - 6, b.y1 - top - 3);
    ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(b.x0 + 3, top); ctx.lineTo(b.x1 - 3, top); ctx.stroke();
  }
  // 分子
  particles.forEach(p => {
    ctx.fillStyle = C.teal;
    ctx.beginPath(); ctx.arc(p.x, p.y, 6.5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.55)';
    ctx.beginPath(); ctx.arc(p.x - 2, p.y - 2, 2, 0, Math.PI * 2); ctx.fill();
  });
  // 状态名
  ctx.fillStyle = C.ink; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('水的' + st, b.x0, 24);
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillText('每个小球代表一个水分子', b.x1, 28);

  // 面板
  const gap = st === '固态' ? '很小（紧密排列）' : st === '液态' ? '较大' : '很大';
  const mv = st === '固态' ? '只在固定位置振动' : st === '液态' ? '可相互滑动' : '自由无规则运动';
  document.getElementById('tStat').textContent = T + ' °C';
  document.getElementById('stStat').textContent = st;
  document.getElementById('stStat').style.color = st === '固态' ? C.blue : st === '液态' ? C.teal : C.amber;
  document.getElementById('gapStat').textContent = gap;
  document.getElementById('mvStat').textContent = mv;
  document.getElementById('tLbl').textContent = T + ' °C';

  let fb;
  if(st === '固态'){
    fb = `T = ${T}°C，低于熔点 0°C → 水处于<b>固态（冰）</b>。分子排列紧密、间隔很小，只在固定位置附近振动，有固定形状和体积。`;
  } else if(st === '液态'){
    fb = `T = ${T}°C，在 0°C~100°C 之间 → 水处于<b>液态</b>。分子间隔较大、可以相互滑动，有固定体积但没有固定形状；温度升高，分子运动更剧烈。`;
  } else {
    fb = `T = ${T}°C，高于沸点 100°C → 水处于<b>气态（水蒸气）</b>。分子间隔很大，做无规则高速运动，没有固定形状和体积。`;
  }
  fb += ` 固态→液态叫熔化，液态→气态叫汽化；三态变化只是分子间隔和运动状态改变，水分子本身没有变，属于<b>物理变化</b>。`;
  document.getElementById('fb').innerHTML = fb;
}

function loop(ts){
  if(!lastTs) lastTs = ts;
  const dt = Math.min(0.05, (ts - lastTs) / 1000);
  lastTs = ts;
  time += dt;
  const W = cvs.getBoundingClientRect().width;
  if(Math.abs(W - lastW) > 1){ lastW = W; ctx = fitCanvas(cvs, H); }
  step(dt, +tSl.value, W);
  draw();
  raf = requestAnimationFrame(loop);
}

tSl.addEventListener('input', () => { state = ''; });
document.querySelectorAll('.btn[data-t]').forEach(b => b.addEventListener('click', () => {
  tSl.value = b.dataset.t; state = '';
}));
document.getElementById('resetBtn').addEventListener('click', () => { tSl.value = '25'; state = ''; });

function setup(){
  lastW = cvs.getBoundingClientRect().width;
  ctx = fitCanvas(cvs, H);
}
window.addEventListener('resize', setup);
setup();
raf = requestAnimationFrame(loop);
'''
))

# ───────────────────────── 2. 原子的构成 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/原子的构成.html',
    mathlink=dict(href='../../数学/小学/数的分解与组成.html', name='数的分解与组成',
                  note='质量数 = 质子数 + 中子数，原子核的构成就是一次数的分解'),
    title='原子的构成实验室',
    subject='化学', grade='初中', topic='原子的构成', difficulty='低', priority='A', cognitive='分解',
    desc='调节质子数与中子数，观察原子核与核外电子的结构，理解质子数=电子数及相对原子质量的近似计算',
    sub='改变质子数和中子数，看原子核和核外电子怎样组成一个原子',
    pedagogy='''V1 动态跃迁: 质子数变化→元素种类与电子层排布实时变化
// PEDAGOGY V2 表征桥接: 原子结构模型、粒子数、元素名称、电子排布同步更新
// PEDAGOGY V5 操作先于符号: 先调质子数看结构，再由反馈归纳数量关系
// PEDAGOGY V7 单一认知动作: 分解（把原子分解为原子核与核外电子）
// PEDAGOGY V8 概念反馈: 揭示"质子数=核外电子数、质子数决定元素种类"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">质子数 Z</div><div class="stat-val" id="zStat" style="color:var(--blue)">11</div></div>
    <div class="stat"><div class="stat-lbl">中子数 N</div><div class="stat-val" id="nStat" style="color:var(--amber)">12</div></div>
    <div class="stat"><div class="stat-lbl">核外电子数</div><div class="stat-val" id="eStat" style="color:var(--teal)">11</div></div>
    <div class="stat"><div class="stat-lbl">相对原子质量 ≈ Z+N</div><div class="stat-val" id="aStat" style="color:var(--ink)">23</div></div>
    <div class="stat"><div class="stat-lbl">电子排布</div><div class="stat-val" id="cfgStat" style="font-size:15px">2, 8, 1</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">质子数 Z（决定元素种类）</span><span class="ctrl-val" id="zLbl">11</span></div>
      <input type="range" id="zSl" min="1" max="20" step="1" value="11">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">中子数 N</span><span class="ctrl-val" id="nLbl">12</span></div>
      <input type="range" id="nSl" min="0" max="22" step="1" value="12">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button>
      <span class="note">蓝色小球带正电（质子），黄色小球不带电（中子），绿色小球带负电（电子）</span></div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const zSl = document.getElementById('zSl'), nSl = document.getElementById('nSl');
const NAMES = ['', '氢', '氦', '锂', '铍', '硼', '碳', '氮', '氧', '氟', '氖', '钠', '镁', '铝', '硅', '磷', '硫', '氯', '氩', '钾', '钙'];
const SYMS = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca'];

function shellsOf(z){
  const s = [];
  s.push(Math.min(z, 2));
  if(z > 2) s.push(Math.min(z - 2, 8));
  if(z > 10) s.push(Math.min(z - 10, 8));
  return s;
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const Z = +zSl.value, N = +nSl.value;
  const shells = shellsOf(Z);
  const cx = W / 2, cy = H / 2 + 6;
  const baseR = Math.min(74, W * 0.17);

  // 电子层
  shells.forEach((cnt, si) => {
    const R = baseR + si * 42;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    for(let i = 0; i < cnt; i++){
      const ang = (i / cnt) * Math.PI * 2 + (performance.now() / 2600) * (si % 2 === 0 ? 1 : -1) + si * 0.5;
      const ex = cx + R * Math.cos(ang), ey = cy + R * Math.sin(ang);
      ctx.fillStyle = C.teal;
      ctx.beginPath(); ctx.arc(ex, ey, 4.5, 0, Math.PI * 2); ctx.fill();
    }
  });

  // 原子核：质子 + 中子按黄金角螺旋排列
  const total = Z + N;
  const maxR = 40;
  for(let i = 0; i < total; i++){
    const r = total > 1 ? maxR * Math.sqrt(i / total) : 0;
    const ang = i * 2.39996;
    const x = cx + r * Math.cos(ang), y = cy + r * Math.sin(ang);
    const isP = i < Z;
    ctx.fillStyle = isP ? C.blue : C.amber;
    ctx.beginPath(); ctx.arc(x, y, 5.2, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 8px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(isP ? '+' : '0', x, y);
  }
  // 图例
  ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(20, 22, 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.fillText('质子 ' + Z, 32, 22);
  ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(100, 22, 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.fillText('中子 ' + N, 112, 22);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(180, 22, 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.fillText('电子 ' + Z, 192, 22);
  // 元素符号
  ctx.fillStyle = C.ink; ctx.font = "bold 22px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'top';
  ctx.fillText(SYMS[Z], W - 22, 12);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillText(NAMES[Z] + '（Z=' + Z + '）', W - 22, 40);

  // 面板
  document.getElementById('zStat').textContent = Z;
  document.getElementById('nStat').textContent = N;
  document.getElementById('eStat').textContent = Z;
  document.getElementById('aStat').textContent = Z + N;
  document.getElementById('cfgStat').textContent = shells.join(', ');
  document.getElementById('zLbl').textContent = Z;
  document.getElementById('nLbl').textContent = N;

  document.getElementById('fb').innerHTML =
    `原子核内有 <b>${Z} 个质子</b>、${N} 个中子；核外有 <b>${Z} 个电子</b>。质子数 = 核外电子数，正负电荷总量相等，所以整个原子不显电性。质子数 ${Z} 决定它是<b>${NAMES[Z]}（${SYMS[Z]}）</b>；相对原子质量 ≈ 质子数 + 中子数 = ${Z} + ${N} = <b>${Z + N}</b>。电子按能量由低到高分层排布：${shells.join('、')}。`;
}

[zSl, nSl].forEach(s => s.addEventListener('input', draw));
document.getElementById('resetBtn').addEventListener('click', () => { zSl.value = '11'; nSl.value = '12'; draw(); });

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
setup();
setInterval(draw, 90);
'''
))

# ───────────────────────── 3. 元素周期表前 20 号 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/元素周期表前20号.html',
    mathlink=dict(href='../../数学/小学/规律接龙.html', name='规律接龙',
                  note='元素性质随原子序数周期性重复，本质是在数列里找周期规律'),
    title='元素周期表（前 20 号）',
    subject='化学', grade='初中', topic='元素周期表', difficulty='中', priority='A', cognitive='比较',
    desc='点击前 20 号元素，观察原子结构示意图与电子排布，比较同一周期、同一族的递变规律',
    sub='点一点元素，看它的原子结构，比较同一周期和同一族有什么共同点',
    pedagogy='''V1 动态跃迁: 点击元素即时切换原子结构，静态表难以展示结构差异
// PEDAGOGY V2 表征桥接: 周期表位置、原子结构、电子排布、最外层电子数同步更新
// PEDAGOGY V5 操作先于符号: 先点选元素观察结构，再由反馈归纳周期表规律
// PEDAGOGY V7 单一认知动作: 比较（比较同周期、同族元素的结构）
// PEDAGOGY V8 概念反馈: 揭示"同周期电子层数相同、同族最外层电子数相同"''',
    extra_style=r'''
.ptable{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;}
.el-cell{background:var(--surface);border:2px solid var(--border);border-radius:8px;padding:6px 2px 4px;cursor:pointer;font-family:inherit;color:var(--ink);transition:all .15s;display:flex;flex-direction:column;align-items:center;gap:1px;min-width:0;}
.el-cell:hover{border-color:var(--blue);}
.el-cell.sel{border-color:var(--blue);box-shadow:0 0 0 2px var(--blue-light);}
.el-cell .z{font-size:9px;color:var(--ink3);font-family:'JetBrains Mono',monospace;}
.el-cell .sym{font-size:16px;font-weight:700;font-family:'JetBrains Mono',monospace;line-height:1.2;}
.el-cell .nm{font-size:10px;color:var(--ink2);}
.el-cell.cat-金属 .sym{color:var(--blue);}
.el-cell.cat-非金属 .sym{color:var(--teal);}
.el-cell.cat-稀有气体 .sym{color:var(--amber);}
@media(max-width:420px){ .el-cell .sym{font-size:14px;} .el-cell .nm{font-size:9px;} }
''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">元素</div><div class="stat-val" id="nameStat" style="color:var(--blue);font-size:15px">钠 Na</div></div>
    <div class="stat"><div class="stat-lbl">周期 / 族</div><div class="stat-val" id="posStat" style="font-size:14px">第3周期 ⅠA族</div></div>
    <div class="stat"><div class="stat-lbl">电子排布</div><div class="stat-val" id="cfgStat" style="font-size:14px">2, 8, 1</div></div>
    <div class="stat"><div class="stat-lbl">最外层电子数</div><div class="stat-val" id="outStat" style="color:var(--amber)">1</div></div>
    <div class="stat"><div class="stat-lbl">类别</div><div class="stat-val" id="catStat" style="font-size:15px">金属</div></div>
  </div>
  <div class="ptable" id="ptable"></div>
  <canvas id="cvs"></canvas>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 320;
let ctx;
const ELS = [
  {z:1, sym:'H', name:'氢', period:1, group:'ⅠA', cat:'非金属', shells:[1]},
  {z:2, sym:'He', name:'氦', period:1, group:'0', cat:'稀有气体', shells:[2]},
  {z:3, sym:'Li', name:'锂', period:2, group:'ⅠA', cat:'金属', shells:[2,1]},
  {z:4, sym:'Be', name:'铍', period:2, group:'ⅡA', cat:'金属', shells:[2,2]},
  {z:5, sym:'B', name:'硼', period:2, group:'ⅢA', cat:'非金属', shells:[2,3]},
  {z:6, sym:'C', name:'碳', period:2, group:'ⅣA', cat:'非金属', shells:[2,4]},
  {z:7, sym:'N', name:'氮', period:2, group:'ⅤA', cat:'非金属', shells:[2,5]},
  {z:8, sym:'O', name:'氧', period:2, group:'ⅥA', cat:'非金属', shells:[2,6]},
  {z:9, sym:'F', name:'氟', period:2, group:'ⅦA', cat:'非金属', shells:[2,7]},
  {z:10, sym:'Ne', name:'氖', period:2, group:'0', cat:'稀有气体', shells:[2,8]},
  {z:11, sym:'Na', name:'钠', period:3, group:'ⅠA', cat:'金属', shells:[2,8,1]},
  {z:12, sym:'Mg', name:'镁', period:3, group:'ⅡA', cat:'金属', shells:[2,8,2]},
  {z:13, sym:'Al', name:'铝', period:3, group:'ⅢA', cat:'金属', shells:[2,8,3]},
  {z:14, sym:'Si', name:'硅', period:3, group:'ⅣA', cat:'非金属', shells:[2,8,4]},
  {z:15, sym:'P', name:'磷', period:3, group:'ⅤA', cat:'非金属', shells:[2,8,5]},
  {z:16, sym:'S', name:'硫', period:3, group:'ⅥA', cat:'非金属', shells:[2,8,6]},
  {z:17, sym:'Cl', name:'氯', period:3, group:'ⅦA', cat:'非金属', shells:[2,8,7]},
  {z:18, sym:'Ar', name:'氩', period:3, group:'0', cat:'稀有气体', shells:[2,8,8]},
  {z:19, sym:'K', name:'钾', period:4, group:'ⅠA', cat:'金属', shells:[2,8,8,1]},
  {z:20, sym:'Ca', name:'钙', period:4, group:'ⅡA', cat:'金属', shells:[2,8,8,2]}
];
let cur = 10;

function renderTable(){
  const el = document.getElementById('ptable');
  el.innerHTML = ELS.map((e, i) => `<button class="el-cell cat-${e.cat}${i === cur ? ' sel' : ''}" data-i="${i}">
    <span class="z">${e.z}</span><span class="sym">${e.sym}</span><span class="nm">${e.name}</span></button>`).join('');
  el.querySelectorAll('.el-cell').forEach(b => b.addEventListener('click', () => { cur = +b.dataset.i; renderTable(); draw(); }));
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const e = ELS[cur];
  const cx = W / 2, cy = H / 2 + 4;
  const baseR = Math.min(40, W * 0.10);

  e.shells.forEach((cnt, si) => {
    const R = baseR + si * 30;
    ctx.strokeStyle = C.border; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    for(let i = 0; i < cnt; i++){
      const ang = (i / cnt) * Math.PI * 2 - Math.PI / 2 + si * 0.4;
      const ex = cx + R * Math.cos(ang), ey = cy + R * Math.sin(ang);
      ctx.fillStyle = C.teal;
      ctx.beginPath(); ctx.arc(ex, ey, 4.2, 0, Math.PI * 2); ctx.fill();
    }
  });
  // 原子核
  ctx.fillStyle = C.blue;
  ctx.beginPath(); ctx.arc(cx, cy, 16, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('+' + e.z, cx, cy);
  // 符号
  ctx.fillStyle = C.ink; ctx.font = "bold 26px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText(e.sym, 18, 14);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(e.name + ' · 质子数 ' + e.z, 18, 46);

  const outer = e.shells[e.shells.length - 1];
  document.getElementById('nameStat').textContent = e.name + ' ' + e.sym;
  document.getElementById('posStat').textContent = '第' + e.period + '周期 ' + e.group + '族';
  document.getElementById('cfgStat').textContent = e.shells.join(', ');
  document.getElementById('outStat').textContent = outer;
  document.getElementById('catStat').textContent = e.cat;

  let trend = '';
  if(e.z === 1) trend = '氢原子只有 1 个电子层、1 个电子，是最简单的原子。';
  else if(e.z === 2 || e.z === 10 || e.z === 18) trend = '最外层已达到 8 电子（氦为 2 电子）稳定结构，化学性质不活泼，属于稀有气体。';
  else if(outer === 1) trend = '最外层只有 1 个电子，容易失去电子，金属性较强。';
  else if(outer <= 3) trend = '最外层电子数较少，容易失去电子，属于金属。';
  else if(outer >= 4 && outer <= 7) trend = '最外层电子数较多，容易得到电子，属于非金属。';
  document.getElementById('fb').innerHTML =
    `<b>${e.name}（${e.sym}）</b>位于第 ${e.period} 周期 ${e.group} 族，质子数 ${e.z}，核外电子排布 ${e.shells.join(', ')}，最外层 ${outer} 个电子，属于${e.cat}。${trend} 规律：同一周期从左到右，电子层数相同、最外层电子数依次增多；同一族最外层电子数相同，化学性质相似。`;
}

function setup(){ ctx = fitCanvas(cvs, H); draw(); }
window.addEventListener('resize', setup);
renderTable();
setup();
'''
))

# ───────────────────────── 4. 质量守恒定律实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/质量守恒定律实验室.html',
    mathlink=dict(href='../../数学/初中/天平方程模型.html', name='天平方程模型',
                  note='反应前后原子总数相等，就像天平两边始终平衡的等式'),
    title='质量守恒定律实验室',
    subject='化学', grade='初中', topic='质量守恒定律', difficulty='中', priority='A', cognitive='分解',
    desc='拖动反应进度，观察分子拆分成原子、原子重新组合的过程，验证反应前后原子种类、数目和质量不变',
    sub='把分子拆开再重新组合，数一数反应前后原子的种类和数目有没有变化',
    pedagogy='''V1 动态跃迁: 分子拆分与重组的过程只有动画能展示
// PEDAGOGY V2 表征桥接: 分子模型、原子计数、质量数值同步更新
// PEDAGOGY V5 操作先于符号: 先拖动反应进度观察，再由反馈归纳质量守恒
// PEDAGOGY V7 单一认知动作: 分解（把分子分解为原子再重组）
// PEDAGOGY V8 概念反馈: 揭示"原子种类、数目、质量不变，所以质量守恒"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">反应前总质量</div><div class="stat-val" id="m0Stat" style="color:var(--blue)">36 g</div></div>
    <div class="stat"><div class="stat-lbl">反应后总质量</div><div class="stat-val" id="m1Stat" style="color:var(--teal)">36 g</div></div>
    <div class="stat"><div class="stat-lbl">反应前原子</div><div class="stat-val" id="a0Stat" style="font-size:13px">H:4 O:2</div></div>
    <div class="stat"><div class="stat-lbl">反应后原子</div><div class="stat-val" id="a1Stat" style="font-size:13px">H:4 O:2</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn active" data-rx="0">2H₂ + O₂ → 2H₂O</button>
        <button class="btn" data-rx="1">C + O₂ → CO₂</button>
        <button class="btn" data-rx="2">2Mg + O₂ → 2MgO</button>
      </div>
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">反应份数</span><span class="ctrl-val" id="kLbl">1 份</span></div>
      <input type="range" id="kSl" min="1" max="3" step="1" value="1">
    </div>
    <div class="ctrl">
      <div class="ctrl-head"><span class="ctrl-lbl">反应进度</span><span class="ctrl-val" id="pLbl">0%</span></div>
      <input type="range" id="pSl" min="0" max="100" step="1" value="0">
    </div>
    <div class="ctrl" style="grid-column:1/-1">
      <div class="btn-row">
        <button class="btn" id="playBtn">▶ 播放反应动画</button>
        <button class="btn" id="resetBtn">↺ 重置</button>
        <span class="note">蓝色=氢 H，绿色=氧 O，橙色=碳 C，紫色=镁 Mg</span>
      </div>
    </div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = document.getElementById('cvs');
const H = 420;
let ctx;
const kSl = document.getElementById('kSl'), pSl = document.getElementById('pSl');
const playBtn = document.getElementById('playBtn');
const AM = {H: 1, O: 16, C: 12, Mg: 24};
const COL = {H: C.blue, O: C.teal, C: C.amber, Mg: '#7b3f9e'};
const RAD = {H: 8, O: 12, C: 11, Mg: 13};

// 分子模板：atoms 为 [元素, dx, dy]，bonds 为原子下标对
const MOL = {
  H2: {atoms: [['H', -10, 0], ['H', 10, 0]], bonds: [[0, 1]]},
  O2: {atoms: [['O', -12, 0], ['O', 12, 0]], bonds: [[0, 1]]},
  H2O: {atoms: [['O', 0, 0], ['H', -13, -10], ['H', 13, -10]], bonds: [[0, 1], [0, 2]]},
  C: {atoms: [['C', 0, 0]], bonds: []},
  CO2: {atoms: [['C', 0, 0], ['O', -17, 0], ['O', 17, 0]], bonds: [[0, 1], [0, 2]]},
  Mg: {atoms: [['Mg', 0, 0]], bonds: []},
  MgO: {atoms: [['Mg', -13, 0], ['O', 13, 0]], bonds: [[0, 1]]}
};
const RX = [
  {name: '2H₂ + O₂ → 2H₂O', reactants: ['H2', 'H2', 'O2'], products: ['H2O', 'H2O']},
  {name: 'C + O₂ → CO₂', reactants: ['C', 'O2'], products: ['CO2']},
  {name: '2Mg + O₂ → 2MgO', reactants: ['Mg', 'Mg', 'O2'], products: ['MgO', 'MgO']}
];
let rxIdx = 0, atoms = [], bondsR = [], bondsP = [], anim = null;

function layout(mols, x0, x1, y0, y1){
  const n = mols.length;
  const cols = n <= 2 ? Math.max(1, n) : 3;
  const rows = Math.ceil(n / cols);
  const cw = (x1 - x0) / cols, ch = (y1 - y0) / rows;
  const list = [], bonds = [];
  mols.forEach((name, mi) => {
    const r = Math.floor(mi / cols), c = mi % cols;
    const mx = x0 + cw * (c + 0.5), my = y0 + ch * (r + 0.5);
    const tpl = MOL[name];
    const ids = [];
    tpl.atoms.forEach(([el, dx, dy]) => {
      ids.push(list.length);
      list.push({el, x: mx + dx, y: my + dy});
    });
    tpl.bonds.forEach(([a, b]) => bonds.push([ids[a], ids[b]]));
  });
  return {list, bonds};
}

function build(){
  const k = +kSl.value, rx = RX[rxIdx];
  const W = cvs.getBoundingClientRect().width;
  const rMols = [], pMols = [];
  for(let i = 0; i < k; i++){ rx.reactants.forEach(m => rMols.push(m)); }
  for(let i = 0; i < k; i++){ rx.products.forEach(m => pMols.push(m)); }
  const L = layout(rMols, 34, W / 2 - 24, 86, H - 44);
  const R = layout(pMols, W / 2 + 24, W - 34, 86, H - 44);

  // 按元素把右原子配对到左原子
  const queues = {};
  L.list.forEach((a, i) => { (queues[a.el] = queues[a.el] || []).push(i); });
  const pairR = []; // 右原子下标 → 左原子下标
  R.list.forEach((a, i) => {
    const q = queues[a.el];
    pairR[i] = (q && q.length) ? q.shift() : -1;
  });
  // 组装最终原子列表（基于左原子，带 rx/ry/px/py）
  atoms = L.list.map(a => ({el: a.el, rx: a.x, ry: a.y, px: a.x, py: a.y}));
  R.list.forEach((a, i) => {
    const li = pairR[i];
    if(li >= 0){ atoms[li].px = a.x; atoms[li].py = a.y; }
  });
  bondsR = L.bonds.map(([a, b]) => [a, b]);
  bondsP = [];
  R.bonds.forEach(([a, b]) => {
    const la = pairR[a], lb = pairR[b];
    if(la >= 0 && lb >= 0) bondsP.push([la, lb]);
  });
}

function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const p = +pSl.value / 100;
  const rx = RX[rxIdx];

  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('反应前（分子）', 34, 24);
  ctx.textAlign = 'right'; ctx.fillText('反应后（新分子）', W - 34, 24);
  arrow(ctx, W / 2 - 26, 46, W / 2 + 26, 46, C.ink3, 2, 8);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('拆分 → 重组', W / 2, 40);

  function pos(a){
    return [a.rx + (a.px - a.rx) * p, a.ry + (a.py - a.ry) * p - Math.sin(p * Math.PI) * 10];
  }
  // 旧键（渐隐）
  ctx.lineWidth = 2.5;
  bondsR.forEach(([a, b]) => {
    const A = pos(atoms[a]), B = pos(atoms[b]);
    ctx.strokeStyle = `rgba(107,104,96,${(1 - p) * 0.85})`;
    ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke();
  });
  // 新键（渐显）
  bondsP.forEach(([a, b]) => {
    const A = pos(atoms[a]), B = pos(atoms[b]);
    ctx.strokeStyle = `rgba(107,104,96,${p * 0.85})`;
    ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.stroke();
  });
  // 原子
  atoms.forEach(a => {
    const [x, y] = pos(a);
    ctx.fillStyle = COL[a.el];
    ctx.beginPath(); ctx.arc(x, y, RAD[a.el], 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 9px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(a.el, x, y + 0.5);
  });

  // 统计
  const cnt = {};
  atoms.forEach(a => { cnt[a.el] = (cnt[a.el] || 0) + 1; });
  const mass = Object.keys(cnt).reduce((s, el) => s + cnt[el] * AM[el], 0);
  const fmt = Object.keys(cnt).map(el => el + ':' + cnt[el]).join(' ');

  document.getElementById('m0Stat').textContent = mass + ' g';
  document.getElementById('m1Stat').textContent = mass + ' g';
  document.getElementById('a0Stat').textContent = fmt;
  document.getElementById('a1Stat').textContent = fmt;
  document.getElementById('kLbl').textContent = kSl.value + ' 份';
  document.getElementById('pLbl').textContent = Math.round(p * 100) + '%';

  document.getElementById('fb').innerHTML =
    `${rx.name}（${kSl.value} 份）：反应前有 ${fmt}，反应后仍有 ${fmt}——<b>原子的种类和数目都没有改变</b>，原子质量也不变，所以反应前后总质量相等：${mass} g = ${mass} g。化学变化的本质是<b>分子拆分成原子、原子重新组合成新分子</b>：分子种类一定改变，原子种类不变。`;
}

function playAnim(){
  if(anim){ clearInterval(anim); anim = null; }
  pSl.value = '0'; draw();
  let v = 0;
  playBtn.textContent = '⏸ 播放中…';
  anim = setInterval(() => {
    v += 2;
    pSl.value = String(Math.min(100, v));
    draw();
    if(v >= 100){ clearInterval(anim); anim = null; playBtn.textContent = '▶ 播放反应动画'; }
  }, 30);
}
playBtn.addEventListener('click', playAnim);
document.querySelectorAll('.btn[data-rx]').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.btn[data-rx]').forEach(x => x.classList.remove('active'));
  b.classList.add('active');
  rxIdx = +b.dataset.rx; pSl.value = '0'; build(); draw();
}));
kSl.addEventListener('input', () => { build(); draw(); });
pSl.addEventListener('input', draw);
document.getElementById('resetBtn').addEventListener('click', () => {
  if(anim){ clearInterval(anim); anim = null; }
  playBtn.textContent = '▶ 播放反应动画';
  kSl.value = '1'; pSl.value = '0'; build(); draw();
});

function setup(){ ctx = fitCanvas(cvs, H); build(); draw(); }
window.addEventListener('resize', setup);
setup();
'''
))
