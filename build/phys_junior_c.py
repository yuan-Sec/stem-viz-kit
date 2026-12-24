# -*- coding: utf-8 -*-
"""物理 · 初中（补）：功和机械能、内能、电压电阻、电功率、电与磁。"""

TOOLS = []

# ───────────────────────── 1. 功和功率实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/功和功率实验室.html',
    title='功和功率实验室',
    subject='物理', grade='初中', topic='功和机械能', difficulty='低', priority='A', cognitive='累积',
    desc='改变物重、提升高度和时间，比较做功多少与做功快慢',
    sub='把一箱货物匀速提升到高处：力、高度、时间怎样影响功和功率？',
    pedagogy='''V1 动态跃迁: 货物上升过程与功、功率读数同步变化
// PEDAGOGY V2 表征桥接: 提升动画、刻度尺、W=Gh 与 P=W/t 同步
// PEDAGOGY V5 操作先于符号: 先看提升过程，再由反馈归纳 W=Gh、P=W/t
// PEDAGOGY V7 单一认知动作: 累积（力×距离累积成功）
// PEDAGOGY V8 概念反馈: 揭示“功率表示做功快慢，不能只看做功多少”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物重 G</div><div class="stat-val" id="gS" style="color:var(--blue)">100 N</div></div>
    <div class="stat"><div class="stat-lbl">提升高度 h</div><div class="stat-val" id="hS">2.0 m</div></div>
    <div class="stat"><div class="stat-lbl">功 W = Gh</div><div class="stat-val" id="wS" style="color:var(--teal)">200 J</div></div>
    <div class="stat"><div class="stat-lbl">功率 P = W/t</div><div class="stat-val" id="pS" style="color:var(--amber)">50 W</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">物重 G</span><span class="ctrl-val" id="gV">100 N</span></div><input type="range" id="gSl" min="10" max="200" step="5" value="100"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">提升高度 h</span><span class="ctrl-val" id="hV">2.0 m</span></div><input type="range" id="hSl" min="1" max="5" step="0.5" value="2"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">所用时间 t</span><span class="ctrl-val" id="tV">4 s</span></div><input type="range" id="tSl" min="2" max="20" step="1" value="4"></div>
    <div class="ctrl" style="justify-content:flex-end"><div class="btn-row"><button class="btn teal" id="playBtn">▶ 提升</button><button class="btn" id="resetBtn">↺ 重置</button></div></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, G = 100, h = 2, t = 4, prog = 0, playing = false, last = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const groundY = 282, topY = 44, x0 = 130;
  // 竖尺
  ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let m = 0; m <= 5; m++){
    const y = groundY - (groundY - topY) * m / 5;
    ctx.beginPath(); ctx.moveTo(x0 - 20, y); ctx.lineTo(x0 + 8, y); ctx.stroke();
    ctx.fillText(m + ' m', x0 - 26, y);
  }
  // 地面与目标线
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x0 - 10, groundY); ctx.lineTo(W - 30, groundY); ctx.stroke();
  const targetY = groundY - (groundY - topY) * h / 5;
  ctx.strokeStyle = C.teal; ctx.setLineDash([6, 5]); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x0, targetY); ctx.lineTo(W - 30, targetY); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('目标高度 h=' + h.toFixed(1) + ' m', W - 150, targetY - 4);
  // 货物
  const curH = h * prog, boxY = groundY - (groundY - topY) * curH / 5;
  const bx = x0 + 80, bw = 92, bh = 64;
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; rr(ctx, bx, boxY - bh, bw, bh, 8); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('G=' + G + 'N', bx + bw / 2, boxY - bh / 2);
  // 力箭头
  arrow(ctx, bx + bw / 2, boxY - bh - 4, bx + bw / 2, boxY - bh - 48, C.blue, 3, 9);
  ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('拉力 F = G', bx + bw / 2, boxY - bh - 52);
  // 右侧公式
  const Wk = G * curH, Pw = curH >= h ? Wk / t : G * h / t;
  ctx.fillStyle = C.ink2; ctx.font = "13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('W = F·s = G·h = ' + G + ' × ' + curH.toFixed(2) + ' = ' + Wk.toFixed(0) + ' J', x0 + 220, 70);
  ctx.fillText('P = W / t = ' + (G * h).toFixed(0) + ' / ' + t + ' = ' + (G * h / t).toFixed(1) + ' W', x0 + 220, 98);
  // 进度条
  ctx.fillStyle = C.border; rr(ctx, x0 + 220, 140, 220, 10, 5); ctx.fill();
  ctx.fillStyle = C.teal; rr(ctx, x0 + 220, 140, 220 * prog, 10, 5); ctx.fill();
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('已提升 ' + (prog * 100).toFixed(0) + '%', x0 + 220, 156);
}
function update(){
  const Wk = G * h, Pw = Wk / t;
  $('gS').textContent = G + ' N';
  $('hS').textContent = h.toFixed(1) + ' m';
  $('wS').textContent = Wk + ' J';
  $('pS').textContent = Pw.toFixed(1) + ' W';
  $('gV').textContent = G + ' N';
  $('hV').textContent = h.toFixed(1) + ' m';
  $('tV').textContent = t + ' s';
  $('playBtn').textContent = playing ? '⏸ 暂停' : '▶ 提升';
  $('fb').innerHTML = '匀速提升时拉力 F = G = ' + G + ' N，提升 h = ' + h.toFixed(1) + ' m，做功 <b>W = Gh = ' + Wk + ' J</b>；用时 t = ' + t +
    ' s，功率 <b>P = W/t = ' + Pw.toFixed(1) + ' W</b>。功率表示做功的<b>快慢</b>：做功多不一定做功快，还要看用了多少时间。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(playing){
    prog = Math.min(1, prog + dt / t);
    if(prog >= 1) playing = false;
  }
  update(); draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('gSl', v => { G = v; update(); });
bind('hSl', v => { h = v; prog = 0; playing = false; update(); });
bind('tSl', v => { t = v; prog = 0; playing = false; update(); });
$('playBtn').addEventListener('click', () => { if(prog >= 1) prog = 0; playing = !playing; update(); });
$('resetBtn').addEventListener('click', () => {
  G = 100; h = 2; t = 4; prog = 0; playing = false;
  $('gSl').value = 100; $('hSl').value = 2; $('tSl').value = 4; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='W = Gh：重力一定时，功与提升高度成正比，斜率是 G'),
    explain=dict(
        principle='功等于力与物体在力的方向上通过的距离的乘积 W = Fs；匀速提升重物时 F = G，所以 W = Gh。功率是做功的快慢，P = W/t，单位瓦特（W）。',
        howto='调物重 G、提升高度 h、时间 t，点“提升”，观察货物上升过程与 W、P 读数的变化。',
        conclusion='G 越大、h 越高，做功越多；t 越短，功率越大。比较做功快慢要同时看功和时间：W 相同比 t，t 相同比 W。',
        pitfall='不做功的三种情况：有力无距离（推而未动）、有距离无力（惯性滑行）、力与距离垂直（提着物体水平走）；功率不是“功”，单位也不同（J 与 W）。',
    ),
))

# ───────────────────────── 2. 滑轮组机械效率实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/滑轮组机械效率实验室.html',
    title='滑轮组机械效率实验室',
    subject='物理', grade='初中', topic='简单机械', difficulty='中', priority='A', cognitive='累积',
    desc='改变物重、动滑轮重和绳子段数，看有用功、总功与机械效率怎样变化',
    sub='用滑轮组把重物提起来：有几段绳子承担物重？机械效率有多高？',
    pedagogy='''V1 动态跃迁: 绳段数、物重改变时拉力与效率实时变化
// PEDAGOGY V2 表征桥接: 滑轮组示意图、s=nh、W有/W总/η 同步
// PEDAGOGY V6 动作-数学一致: 绳段数越多越省力，但绳端移动距离越大
// PEDAGOGY V7 单一认知动作: 累积（有用功与总功的累积比较）
// PEDAGOGY V8 概念反馈: 揭示“η=G/(G+G动)，物重越大、动滑轮越轻效率越高”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物重 G</div><div class="stat-val" id="gS" style="color:var(--blue)">60 N</div></div>
    <div class="stat"><div class="stat-lbl">动滑轮重 G动</div><div class="stat-val" id="g0S">10 N</div></div>
    <div class="stat"><div class="stat-lbl">绳段数 n</div><div class="stat-val" id="nS">2</div></div>
    <div class="stat"><div class="stat-lbl">拉力 F</div><div class="stat-val" id="fS" style="color:var(--amber)">35 N</div></div>
    <div class="stat"><div class="stat-lbl">机械效率 η</div><div class="stat-val" id="etaS" style="color:var(--teal)">85.7%</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">物重 G</span><span class="ctrl-val" id="gV">60 N</span></div><input type="range" id="gSl" min="10" max="100" step="5" value="60"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">动滑轮重 G动</span><span class="ctrl-val" id="g0V">10 N</span></div><input type="range" id="g0Sl" min="2" max="20" step="1" value="10"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">提升高度 h</span><span class="ctrl-val" id="hV">1.0 m</span></div><input type="range" id="hSl" min="0.5" max="2" step="0.5" value="1"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">绳子段数 n</span><span class="ctrl-val" id="nV">2</span></div>
      <div class="btn-row" style="margin-top:2px"><button class="btn active" data-n="2">2 段</button><button class="btn" data-n="3">3 段</button><button class="btn" data-n="4">4 段</button></div>
    </div>
  </div>
  <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button></div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, G = 60, G0 = 10, h = 1, n = 2;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const topY = 44, cx = W / 2, scale = 44;
  // 天花板
  ctx.fillStyle = C.border; ctx.fillRect(cx - 150, topY - 12, 300, 10);
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  for(let x = cx - 146; x < cx + 150; x += 12){ ctx.beginPath(); ctx.moveTo(x, topY - 2); ctx.lineTo(x + 6, topY + 4); ctx.stroke(); }
  // 绳段（n 段竖直线）
  const ropeTop = topY, blockY = topY + 150;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  for(let i = 0; i < n; i++){
    const rx = cx - (n - 1) * 14 + i * 28;
    ctx.beginPath(); ctx.moveTo(rx, ropeTop); ctx.lineTo(rx, blockY); ctx.stroke();
  }
  // 动滑轮
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(cx, blockY + 18, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(cx, blockY + 18, 4, 0, Math.PI * 2); ctx.fill();
  // 重物
  const boxH = 56 + (G / 100) * 24, bw = 84;
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  rr(ctx, cx - bw / 2, blockY + 44, bw, boxH, 8); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('G=' + G + 'N', cx, blockY + 44 + boxH / 2);
  // 自由端拉力箭头
  const fx = cx + (n - 1) * 14 + 14;
  arrow(ctx, fx, blockY + 60, fx, blockY + 120, C.amber, 3, 9);
  ctx.fillStyle = C.amber; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('F=' + ((G + G0) / n).toFixed(1) + ' N', fx + 8, blockY + 96);
  // 左侧文字
  const Wyou = G * h, Wzong = (G + G0) * h;
  ctx.fillStyle = C.ink2; ctx.font = "12px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('有用功 W有 = Gh = ' + Wyou.toFixed(0) + ' J', 24, 70);
  ctx.fillText('总功 W总 = Fs = ' + Wzong.toFixed(0) + ' J', 24, 94);
  ctx.fillText('s = n·h = ' + (n * h).toFixed(1) + ' m', 24, 118);
  ctx.fillText('η = W有/W总 = ' + (Wyou / Wzong * 100).toFixed(1) + '%', 24, 142);
  ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText('n 段绳子承担物重（理想：不计绳重与摩擦）', 24, 300);
}
function update(){
  const F = (G + G0) / n, eta = G / (G + G0) * 100, s = n * h;
  $('gS').textContent = G + ' N';
  $('g0S').textContent = G0 + ' N';
  $('nS').textContent = n;
  $('fS').textContent = F.toFixed(1) + ' N';
  $('etaS').textContent = eta.toFixed(1) + '%';
  $('gV').textContent = G + ' N';
  $('g0V').textContent = G0 + ' N';
  $('hV').textContent = h.toFixed(1) + ' m';
  $('nV').textContent = n;
  $('fb').innerHTML = '有用功 <b>W有 = Gh = ' + (G * h).toFixed(0) + ' J</b>，总功 <b>W总 = Fs = (G+G动)h = ' + ((G + G0) * h).toFixed(0) +
    ' J</b>，机械效率 <b>η = W有/W总 = G/(G+G动) = ' + eta.toFixed(1) + '%</b>。绳子段数 n 越大，拉力 F 越小（越省力），但绳端移动距离 s = nh 越大（越费距离）；理想情况下 η 与 n 无关，物重越大、动滑轮越轻，效率越高。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('gSl', v => { G = v; update(); });
bind('g0Sl', v => { G0 = v; update(); });
bind('hSl', v => { h = v; update(); });
document.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => {
  n = +b.dataset.n; document.querySelectorAll('[data-n]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  G = 60; G0 = 10; h = 1; n = 2; $('gSl').value = 60; $('g0Sl').value = 10; $('hSl').value = 1;
  document.querySelectorAll('[data-n]').forEach(x => x.classList.toggle('active', x.dataset.n === '2')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/小学/百分数折扣模拟器.html', name='百分数折扣模拟器',
                  note='机械效率就是有用功占总功的百分比，和折扣率是同一种百分数关系'),
    explain=dict(
        principle='使用机械时，有用功 W有 = Gh，总功 W总 = Fs（s = nh），机械效率 η = W有/W总 × 100%；理想情况下（不计绳重与摩擦）F = (G + G动)/n，η = G/(G + G动)。',
        howto='调物重 G、动滑轮重 G动、提升高度 h，切换绳子段数 n，观察拉力 F、绳端距离 s 与机械效率 η 的变化。',
        conclusion='n 越大越省力（F 越小）但越费距离（s = nh 越大）；同一滑轮组提升的物重越大，有用功占比越高，效率越高；动滑轮越轻效率越高。',
        pitfall='机械效率不可能达到 100%（摩擦、绳重、动滑轮重不可避免）；省力不等于省功；η 与提升高度 h 无关（h 约掉了）。',
    ),
))

# ───────────────────────── 3. 比热容与内能实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/比热容与内能实验室.html',
    title='比热容与内能实验室',
    subject='物理', grade='初中', topic='内能', difficulty='中', priority='A', cognitive='变换',
    desc='用相同热源加热不同物质，比较升温快慢，理解比热容 Q=cmΔt',
    sub='同样加热 5 分钟，水、煤油、沙石谁升温最快？比一比它们的比热容',
    pedagogy='''V1 动态跃迁: 加热时间增加，温度与曲线连续上升
// PEDAGOGY V2 表征桥接: 温度计、T-t 图像、Q=cmΔt 计算同步
// PEDAGOGY V6 动作-数学一致: 加热时间越长→吸热越多→温度越高
// PEDAGOGY V7 单一认知动作: 变换（吸热→升温）
// PEDAGOGY V8 概念反馈: 揭示“相同质量吸热相同，比热容大的升温慢”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物质</div><div class="stat-val" id="subS" style="color:var(--blue)">水</div></div>
    <div class="stat"><div class="stat-lbl">比热容 c</div><div class="stat-val" id="cS">4.2×10³</div></div>
    <div class="stat"><div class="stat-lbl">吸热 Q = Pt</div><div class="stat-val" id="qS" style="color:var(--amber)">300 kJ</div></div>
    <div class="stat"><div class="stat-lbl">升高温度 Δt</div><div class="stat-val" id="dtS" style="color:var(--teal)">14.3 °C</div></div>
    <div class="stat"><div class="stat-lbl">末温 T</div><div class="stat-val" id="tS">34.3 °C</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">加热时间 t（热源 1000 W）</span><span class="ctrl-val" id="tV">5 min</span></div><input type="range" id="tSl" min="0" max="10" step="0.5" value="5"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">质量 m</span><span class="ctrl-val" id="mV">2.0 kg</span></div><input type="range" id="mSl" min="0.5" max="5" step="0.5" value="2"></div>
  </div>
  <div class="btn-row">
    <button class="btn active" data-sub="水" data-c="4200">水 4.2×10³</button>
    <button class="btn" data-sub="煤油" data-c="2100">煤油 2.1×10³</button>
    <button class="btn" data-sub="沙石" data-c="920">沙石 0.92×10³</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, sub = '水', c = 4200, m = 2, t = 5;
const P = 1000, T0 = 20;
const SUBS = [['水', 4200, '#2a5c8f'], ['煤油', 2100, '#854f0b'], ['沙石', 920, '#0f6e56']];
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const Q = P * t * 60, dT = Q / (c * m), T = T0 + dT;
  // 左侧烧杯
  const bx = W * 0.2, by = 110, bw = 130, bh = 150;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx - bw / 2, by); ctx.lineTo(bx - bw / 2, by + bh); ctx.quadraticCurveTo(bx - bw / 2, by + bh + 14, bx - bw / 2 + 14, by + bh + 14);
  ctx.lineTo(bx + bw / 2 - 14, by + bh + 14); ctx.quadraticCurveTo(bx + bw / 2, by + bh + 14, bx + bw / 2, by + bh); ctx.lineTo(bx + bw / 2, by); ctx.stroke();
  const lvl = by + 30 + Math.max(0, 60 - dT * 0.7);
  ctx.fillStyle = sub === '水' ? 'rgba(42,92,143,.22)' : sub === '煤油' ? 'rgba(133,79,11,.22)' : 'rgba(15,110,86,.22)';
  ctx.fillRect(bx - bw / 2 + 3, Math.min(by + bh - 4, lvl), bw - 6, by + bh + 10 - Math.min(by + bh - 4, lvl));
  // 温度计
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, bx + 34, by - 40, 14, 170, 7); ctx.stroke();
  const ty = by + 110 - Math.min(1, (T - 0) / 120) * 130;
  ctx.fillStyle = C.red; ctx.fillRect(bx + 38, ty, 6, by + 118 - ty);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(sub + '  m=' + m.toFixed(1) + ' kg', bx, by + bh + 22);
  // 右侧 T-t 图像
  const L = W * 0.42, R = W - 26, Tp = 44, B = 270;
  const x = tt => L + (R - L) * tt / 10;
  const y = v => B - (B - Tp) * Math.min(120, v) / 120;
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let v = 0; v <= 120; v += 20){ ctx.beginPath(); ctx.moveTo(L, y(v)); ctx.lineTo(R, y(v)); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, Tp); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let v = 0; v <= 120; v += 20) ctx.fillText(v + '', L - 5, y(v));
  ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let tt = 0; tt <= 10; tt += 2) ctx.fillText(tt + 'min', x(tt), B + 6);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('温度 T / °C（同质量、同热源）', L, 20);
  // 三条对比线
  SUBS.forEach(([name, cc, col]) => {
    const tEnd = Math.min(10, (120 - T0) * cc * m / (P * 60));
    ctx.strokeStyle = col; ctx.globalAlpha = name === sub ? 1 : 0.35; ctx.lineWidth = name === sub ? 3 : 1.8;
    ctx.beginPath(); ctx.moveTo(x(0), y(T0)); ctx.lineTo(x(tEnd), y(Math.min(120, T0 + P * tEnd * 60 / (cc * m)))); ctx.stroke();
    ctx.globalAlpha = 1;
  });
  ctx.fillStyle = sub === '水' ? '#2a5c8f' : sub === '煤油' ? '#854f0b' : '#0f6e56';
  ctx.beginPath(); ctx.arc(x(t), y(T), 5, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(x(t), y(T)); ctx.lineTo(x(t), B); ctx.stroke(); ctx.setLineDash([]);
}
function update(){
  const Q = P * t * 60, dT = Q / (c * m), T = T0 + dT;
  $('subS').textContent = sub;
  $('cS').textContent = (c / 1000).toFixed(c >= 1000 ? 1 : 2) + '×10³';
  $('qS').textContent = (Q / 1000).toFixed(0) + ' kJ';
  $('dtS').textContent = dT.toFixed(1) + ' °C';
  $('tS').textContent = T.toFixed(1) + ' °C';
  $('tV').textContent = t + ' min';
  $('mV').textContent = m.toFixed(1) + ' kg';
  $('fb').innerHTML = 'Q = cmΔt，所以 Δt = Q/(cm) = ' + (Q / 1000).toFixed(0) + ' kJ ÷ (' + c + ' J/(kg·°C) × ' + m.toFixed(1) + ' kg) = <b>' +
    dT.toFixed(1) + ' °C</b>。质量相同、吸热相同时，<b>比热容越大升温越慢</b>（水升温最慢）；水的比热容大，常用作冷却剂和暖气介质。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('tSl', v => { t = v; update(); });
bind('mSl', v => { m = v; update(); });
document.querySelectorAll('[data-sub]').forEach(b => b.addEventListener('click', () => {
  sub = b.dataset.sub; c = +b.dataset.c;
  document.querySelectorAll('[data-sub]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  sub = '水'; c = 4200; m = 2; t = 5; $('tSl').value = 5; $('mSl').value = 2;
  document.querySelectorAll('[data-sub]').forEach(x => x.classList.toggle('active', x.dataset.sub === '水')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='Q = cmΔt 中，比热容与质量一定时，吸热 Q 与升温 Δt 成正比'),
    explain=dict(
        principle='比热容 c 表示物质吸热（放热）本领：Q = cmΔt。质量相同、吸收相同热量时，比热容大的物质升温慢；水的比热容最大（4.2×10³ J/(kg·°C)）。',
        howto='选水/煤油/沙石，调加热时间与质量，看温度计读数、T-t 图像和 Q、Δt 的计算结果；比较三条线的陡缓。',
        conclusion='同质量、同热源加热相同时间（吸热相同）：沙石升温最快、煤油次之、水最慢；水比热容大，升温慢、降温也慢。',
        pitfall='比热容是物质本身的性质，与质量、吸热多少无关；Q=cmΔt 中 Δt 是温度变化量，不是末温；液体沸腾时继续吸热但温度不变，此时不能用 Q=cmΔt 算 Δt。',
    ),
))

# ───────────────────────── 4. 电阻的影响因素实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/电阻的影响因素实验室.html',
    title='电阻的影响因素实验室',
    subject='物理', grade='初中', topic='电压电阻', difficulty='中', priority='A', cognitive='变换',
    desc='改变导体材料、长度和横截面积，观察电阻与电流的变化',
    sub='同一电压下，换一根更细更长的导线，电流会变小吗？',
    pedagogy='''V1 动态跃迁: 材料、长度、横截面积改变时电阻与电流实时变化
// PEDAGOGY V2 表征桥接: 导线粗细长短、电阻读数、电流表指针同步
// PEDAGOGY V6 动作-数学一致: 导线越长电阻越大、越粗电阻越小
// PEDAGOGY V7 单一认知动作: 变换（L、S、材料 → R）
// PEDAGOGY V8 概念反馈: 揭示“R 与 L 成正比、与 S 成反比、与材料有关”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">材料</div><div class="stat-val" id="matS" style="color:var(--blue)">镍铬合金</div></div>
    <div class="stat"><div class="stat-lbl">长度 L</div><div class="stat-val" id="lS">2.0 m</div></div>
    <div class="stat"><div class="stat-lbl">横截面积 S</div><div class="stat-val" id="sS">0.5 mm²</div></div>
    <div class="stat"><div class="stat-lbl">电阻 R</div><div class="stat-val" id="rS" style="color:var(--teal)">4.40 Ω</div></div>
    <div class="stat"><div class="stat-lbl">电流 I = U/R</div><div class="stat-val" id="iS" style="color:var(--amber)">1.36 A</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">导体长度 L</span><span class="ctrl-val" id="lV">2.0 m</span></div><input type="range" id="lSl" min="1" max="10" step="0.5" value="2"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">横截面积 S</span><span class="ctrl-val" id="sV">0.5 mm²</span></div><input type="range" id="sSl" min="0.2" max="2" step="0.1" value="0.5"></div>
  </div>
  <div class="btn-row">
    <button class="btn" data-mat="铜" data-rho="0.017">铜</button>
    <button class="btn" data-mat="铝" data-rho="0.028">铝</button>
    <button class="btn active" data-mat="镍铬合金" data-rho="1.1">镍铬合金</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 300;
let ctx, mat = '镍铬合金', rho = 1.1, L = 2, S = 0.5;
const U = 6;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const R = rho * L / S, I = U / R;
  // 导线（长度与粗细可视化）
  const wx = 60, wy = 120, wlen = 90 + (L / 10) * 240, wh = 6 + (S / 2) * 22;
  ctx.fillStyle = mat === '铜' ? '#b87333' : mat === '铝' ? '#9aa3ab' : '#7a6a5a';
  rr(ctx, wx, wy - wh / 2, wlen, wh, 4); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(wx, wy + 40); ctx.lineTo(wx + wlen, wy + 40); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('导体：' + mat + '，L=' + L.toFixed(1) + ' m，S=' + S.toFixed(1) + ' mm²', wx + wlen / 2, wy + 48);
  // 电路回路
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  const lx = 44, rx = W - 44, ty = 62, by = 210;
  ctx.beginPath(); ctx.moveTo(lx, wy); ctx.lineTo(lx, ty); ctx.lineTo(rx, ty); ctx.lineTo(rx, by); ctx.lineTo(wx + wlen, by); ctx.lineTo(wx + wlen, wy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(lx, wy); ctx.lineTo(wx, wy); ctx.moveTo(wx, wy); ctx.lineTo(lx, wy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(lx, wy); ctx.lineTo(lx, by); ctx.lineTo(wx, by); ctx.lineTo(wx, wy); ctx.stroke();
  // 电源
  ctx.fillStyle = C.blue; ctx.fillRect(rx - 8, ty + 22, 16, 4); ctx.fillRect(rx - 4, ty + 30, 8, 10);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  ctx.fillText('U=' + U + 'V', rx - 12, ty + 28);
  // 电流表
  const ax = W / 2 + 20, ay = by;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(ax, ay, 28, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const ang = -Math.PI * 0.75 + Math.min(1, I / 3) * Math.PI * 1.5;
  ctx.strokeStyle = C.red; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax + Math.cos(ang) * 20, ay + Math.sin(ang) * 20); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('A', ax, ay - 8);
  ctx.fillStyle = C.amber; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText(I.toFixed(2) + ' A', ax, ay - 34);
  // 右上角公式
  ctx.fillStyle = C.ink2; ctx.font = "13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('R = ρL/S = ' + rho + ' × ' + L.toFixed(1) + ' / ' + S.toFixed(1) + ' = ' + R.toFixed(2) + ' Ω', 120, 26);
  ctx.fillText('I = U/R = ' + U + ' / ' + R.toFixed(2) + ' = ' + I.toFixed(2) + ' A', 120, 50);
}
function update(){
  const R = rho * L / S, I = U / R;
  $('matS').textContent = mat;
  $('lS').textContent = L.toFixed(1) + ' m';
  $('sS').textContent = S.toFixed(1) + ' mm²';
  $('rS').textContent = R.toFixed(2) + ' Ω';
  $('iS').textContent = I.toFixed(2) + ' A';
  $('lV').textContent = L.toFixed(1) + ' m';
  $('sV').textContent = S.toFixed(1) + ' mm²';
  $('fb').innerHTML = '电阻是导体本身的性质：R = ρL/S。当前 ' + mat + ' 导线 R = <b>' + R.toFixed(2) + ' Ω</b>。' +
    '同种材料下，<b>长度越长电阻越大、横截面积越大电阻越小</b>；电压一定时，R 越大电流越小（I=' + I.toFixed(2) + ' A）。电阻还与温度有关。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('lSl', v => { L = v; update(); });
bind('sSl', v => { S = v; update(); });
document.querySelectorAll('[data-mat]').forEach(b => b.addEventListener('click', () => {
  mat = b.dataset.mat; rho = +b.dataset.rho;
  document.querySelectorAll('[data-mat]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('resetBtn').addEventListener('click', () => {
  mat = '镍铬合金'; rho = 1.1; L = 2; S = 0.5; $('lSl').value = 2; $('sSl').value = 0.5;
  document.querySelectorAll('[data-mat]').forEach(x => x.classList.toggle('active', x.dataset.mat === '镍铬合金')); update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/反比例函数.html', name='反比例函数',
                  note='R = ρL/S：材料与长度一定时，电阻 R 与横截面积 S 成反比例'),
    explain=dict(
        principle='导体的电阻由材料、长度、横截面积和温度决定：同种材料、温度一定时，R 与长度 L 成正比、与横截面积 S 成反比，R = ρL/S。电阻是导体本身的性质，与电压、电流无关。',
        howto='切换材料（铜/铝/镍铬合金），拖动长度 L 与横截面积 S 滑杆，观察导线粗细、电流表指针与 R、I 读数。',
        conclusion='L 增大 R 增大；S 增大 R 减小；镍铬合金电阻率最大，同尺寸电阻最大；电压一定时 R 越大电流越小。',
        pitfall='电阻不能由 R=U/I 说“与电压成正比、与电流成反比”；实验研究一个因素时要用控制变量法；通常导线温度升高电阻会变大。',
    ),
))

# ───────────────────────── 5. 电功率实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/电功率实验室.html',
    title='电功率实验室',
    subject='物理', grade='初中', topic='电功率', difficulty='中', priority='A', cognitive='变换',
    desc='改变电压和电阻，看灯泡亮度、实际功率与额定功率的关系',
    sub='调节电压，看灯泡什么时候正常发光、什么时候变暗或过亮',
    pedagogy='''V1 动态跃迁: 电压变化时灯泡亮度与功率连续变化
// PEDAGOGY V2 表征桥接: 灯泡发光、电压表、功率读数与公式同步
// PEDAGOGY V4 信号聚焦: 亮度只由实际功率决定（青绿=正常，红=过亮）
// PEDAGOGY V7 单一认知动作: 变换（U、R → P）
// PEDAGOGY V8 概念反馈: 揭示“实际电压等于额定电压时正常发光”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">实际电压 U</div><div class="stat-val" id="uS" style="color:var(--blue)">6.0 V</div></div>
    <div class="stat"><div class="stat-lbl">灯丝电阻 R</div><div class="stat-val" id="rS">6 Ω</div></div>
    <div class="stat"><div class="stat-lbl">实际功率 P实</div><div class="stat-val" id="pS" style="color:var(--teal)">6.0 W</div></div>
    <div class="stat"><div class="stat-lbl">额定功率 P额</div><div class="stat-val" id="pnS" style="color:var(--amber)">6.0 W</div></div>
    <div class="stat"><div class="stat-lbl">发光状态</div><div class="stat-val" id="stS">正常发光</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">实际电压 U</span><span class="ctrl-val" id="uV">6.0 V</span></div><input type="range" id="uSl" min="0" max="12" step="0.5" value="6"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">灯丝电阻 R</span><span class="ctrl-val" id="rV">6 Ω</span></div><input type="range" id="rSl" min="2" max="12" step="1" value="6"></div>
  </div>
  <div class="btn-row"><button class="btn" id="resetBtn">↺ 重置</button></div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 310;
let ctx, U = 6, R = 6;
const UR = 6;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const P = U * U / R, Pn = UR * UR / R, k = Math.min(1.6, P / Pn);
  // 电路
  const lx = 50, rx = W - 50, ty = 70, by = 230;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.strokeRect(lx, ty, rx - lx, by - ty);
  // 电源
  ctx.fillStyle = C.blue; ctx.fillRect(lx - 8, by / 2 + 12, 16, 4); ctx.fillRect(lx - 4, by / 2 + 20, 8, 12);
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('U=' + U.toFixed(1) + 'V', lx + 12, by / 2 + 18);
  // 灯泡
  const cx = W / 2, cy = ty + 82, r = 42;
  if(k > 0.05){
    const grd = ctx.createRadialGradient(cx, cy, 4, cx, cy, r * (2.2 + k));
    const col = k > 1.05 ? '255,200,80' : '255,225,140';
    grd.addColorStop(0, 'rgba(' + col + ',' + Math.min(0.95, 0.25 + k * 0.6) + ')');
    grd.addColorStop(1, 'rgba(' + col + ',0)');
    ctx.fillStyle = grd; ctx.beginPath(); ctx.arc(cx, cy, r * (2.2 + k), 0, Math.PI * 2); ctx.fill();
  }
  ctx.fillStyle = k > 0.05 ? 'rgba(255,220,120,' + Math.min(1, 0.25 + k * 0.7) + ')' : '#eee';
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  // 灯丝
  ctx.strokeStyle = k > 0.05 ? '#c47a10' : C.ink3; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx - 18, cy + 8); ctx.lineTo(cx - 9, cy - 10); ctx.lineTo(cx, cy + 8); ctx.lineTo(cx + 9, cy - 10); ctx.lineTo(cx + 18, cy + 8); ctx.stroke();
  // 状态文字
  const st = U === UR ? '正常发光' : U < UR ? (U === 0 ? '不发光' : '发光较暗') : '过亮（可能烧坏）';
  ctx.fillStyle = U === UR ? C.teal : U > UR ? C.red : C.ink2;
  ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(st, cx, by - 46);
  // 功率条
  const bx = W * 0.62, bw = W * 0.28, byy = 110;
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('实际功率 / 额定功率', bx, byy - 20);
  ctx.fillStyle = C.border; rr(ctx, bx, byy, bw, 12, 6); ctx.fill();
  ctx.fillStyle = U > UR ? C.red : C.teal; rr(ctx, bx, byy, Math.min(1, P / (Pn * 1.5)) * bw, 12, 6); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'JetBrains Mono',monospace";
  ctx.fillText('P实 = ' + P.toFixed(1) + ' W', bx, byy + 20);
  ctx.fillText('P额 = ' + Pn.toFixed(1) + ' W', bx, byy + 42);
  ctx.fillText('U额 = 6 V', bx, byy + 64);
  ctx.fillText('P = UI = U²/R', bx, byy + 92);
}
function update(){
  const P = U * U / R, Pn = UR * UR / R;
  $('uS').textContent = U.toFixed(1) + ' V';
  $('rS').textContent = R + ' Ω';
  $('pS').textContent = P.toFixed(1) + ' W';
  $('pnS').textContent = Pn.toFixed(1) + ' W';
  $('stS').textContent = U === UR ? '正常发光' : U < UR ? (U === 0 ? '不发光' : '较暗') : '过亮';
  $('uV').textContent = U.toFixed(1) + ' V';
  $('rV').textContent = R + ' Ω';
  let fb;
  if(U === UR) fb = '实际电压等于额定电压 6 V，灯泡<b>正常发光</b>，实际功率等于额定功率 <b>' + Pn.toFixed(1) + ' W</b>。';
  else if(U < UR) fb = '实际电压 ' + U.toFixed(1) + ' V 低于额定电压 6 V，实际功率 <b>' + P.toFixed(1) + ' W</b> 小于额定功率 ' + Pn.toFixed(1) + ' W，灯泡发光较暗。';
  else fb = '实际电压 ' + U.toFixed(1) + ' V 高于额定电压 6 V，实际功率 <b>' + P.toFixed(1) + ' W</b> 超过额定功率 ' + Pn.toFixed(1) + ' W，灯泡过亮，长时间会烧坏。';
  $('fb').innerHTML = fb + ' 公式：<b>P = UI = U²/R</b>；电压变为原来的 2 倍，功率变为原来的 4 倍。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('uSl', v => { U = v; update(); });
bind('rSl', v => { R = v; update(); });
$('resetBtn').addEventListener('click', () => { U = 6; R = 6; $('uSl').value = 6; $('rSl').value = 6; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/二次函数参数实验室.html', name='二次函数参数实验室',
                  note='P = U²/R：电阻一定时，电功率与电压的平方成正比，是二次函数关系'),
    explain=dict(
        principle='电功率 P = UI，结合欧姆定律 I = U/R 得 P = U²/R（纯电阻电路）。用电器在额定电压下正常工作的功率叫额定功率；实际电压低于额定电压时实际功率变小，高于时可能烧坏用电器。',
        howto='拖动实际电压 U 与灯丝电阻 R，观察灯泡亮度、实际功率与额定功率读数的变化。',
        conclusion='U = U额 = 6 V 时正常发光，P实 = P额；U 降低灯泡变暗，U 升高灯泡过亮；P 与 U² 成正比，与 R 成反比。',
        pitfall='灯泡的亮度由实际功率决定，不是由额定功率决定；“220V 60W”的灯泡接在 110V 电路中不会正常发光（实际功率约 15W）；灯丝电阻随温度升高而增大，计算时按题设取定值。',
    ),
))

# ───────────────────────── 6. 电与磁实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/电与磁实验室.html',
    title='电与磁实验室',
    subject='物理', grade='初中', topic='电与磁', difficulty='中', priority='A', cognitive='模拟',
    desc='改变电流方向、大小和匝数，观察通电螺线管的磁极与磁性强弱',
    sub='给螺线管通电，看小磁针怎样偏转、电磁铁能吸起多少大头针',
    pedagogy='''V1 动态跃迁: 电流方向、大小、匝数改变时磁极与磁性实时变化
// PEDAGOGY V2 表征桥接: 电流方向箭头、磁极标记、小磁针、吸针数同步
// PEDAGOGY V4 信号聚焦: 红=N 极、蓝=S 极，磁性强度用大头针数量表示
// PEDAGOGY V7 单一认知动作: 模拟（通电螺线管的磁场）
// PEDAGOGY V8 概念反馈: 揭示“电流方向决定磁极，电流越大、匝数越多磁性越强”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">电流 I</div><div class="stat-val" id="iS" style="color:var(--blue)">1.0 A</div></div>
    <div class="stat"><div class="stat-lbl">匝数 N</div><div class="stat-val" id="nS">200</div></div>
    <div class="stat"><div class="stat-lbl">铁芯</div><div class="stat-val" id="coreS">有</div></div>
    <div class="stat"><div class="stat-lbl">左端磁极</div><div class="stat-val" id="poleS" style="color:var(--red)">N 极</div></div>
    <div class="stat"><div class="stat-lbl">吸起大头针</div><div class="stat-val" id="pinS" style="color:var(--teal)">12 枚</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">电流 I</span><span class="ctrl-val" id="iV">1.0 A</span></div><input type="range" id="iSl" min="0.2" max="2" step="0.1" value="1"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">匝数 N</span><span class="ctrl-val" id="nV">200</span></div><input type="range" id="nSl" min="50" max="500" step="10" value="200"></div>
  </div>
  <div class="btn-row">
    <button class="btn" id="dirBtn">⇄ 改变电流方向</button>
    <button class="btn teal" id="coreBtn">抽走铁芯</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, I = 1, N = 200, dir = 1, core = true;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const cx = W / 2, cy = 150, cw = 250, ch = 62;
  const leftN = dir > 0;
  // 螺线管外框
  ctx.fillStyle = core ? '#d9d4c8' : '#f2f0ea';
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, cx - cw / 2, cy - ch / 2, cw, ch, 10); ctx.fill(); ctx.stroke();
  // 线圈（示意 8 匝）
  ctx.strokeStyle = C.blue; ctx.lineWidth = 3;
  const turns = 8;
  for(let i = 0; i < turns; i++){
    const x = cx - cw / 2 + 18 + i * (cw - 36) / (turns - 1);
    ctx.beginPath(); ctx.ellipse(x, cy, 8, ch / 2 + 10, 0, -Math.PI / 2, Math.PI / 2, dir < 0); ctx.stroke();
  }
  // 磁极标记
  const lc = leftN ? C.red : C.blue, rc = leftN ? C.blue : C.red;
  ctx.fillStyle = lc; ctx.font = "bold 16px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(leftN ? 'N' : 'S', cx - cw / 2 - 22, cy);
  ctx.fillStyle = rc; ctx.fillText(leftN ? 'S' : 'N', cx + cw / 2 + 22, cy);
  // 导线与电流方向
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  const yBot = cy + 92;
  ctx.beginPath(); ctx.moveTo(cx - cw / 2 + 8, cy + ch / 2 + 10); ctx.lineTo(cx - cw / 2 + 8, yBot); ctx.lineTo(cx - 40, yBot); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx + cw / 2 - 8, cy + ch / 2 + 10); ctx.lineTo(cx + cw / 2 - 8, yBot); ctx.lineTo(cx + 40, yBot); ctx.stroke();
  // 电池
  ctx.fillStyle = C.blue; ctx.fillRect(cx - 40, yBot - 12, 80, 24);
  ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(dir > 0 ? '＋ | －' : '－ | ＋', cx, yBot);
  // 电流箭头
  const ay = yBot - 30;
  if(dir > 0) arrow(ctx, cx - 70, ay, cx - 120, ay, C.blue, 2.5, 8); else arrow(ctx, cx - 120, ay, cx - 70, ay, C.blue, 2.5, 8);
  ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.fillText('电流方向', cx - 95, ay - 6);
  // 小磁针
  function compass(x, y){
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(x, y, 15, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    const a = leftN ? 0 : Math.PI;
    ctx.strokeStyle = C.red; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * 12, y + Math.sin(a) * 12); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('小磁针', x, y + 18);
  }
  compass(cx - cw / 2 - 72, cy - 40);
  compass(cx + cw / 2 + 72, cy - 40);
  // 大头针（磁性越强吸起越多）
  const pins = Math.round(I * N / 16 * (core ? 1 : 0.25));
  const show = Math.min(24, pins);
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('吸起大头针：' + pins + ' 枚' + (core ? '（有铁芯）' : '（无铁芯）'), cx - cw / 2, cy + 130);
  for(let i = 0; i < show; i++){
    const px = cx - cw / 2 + 24 + (i % 12) * 18, py = cy + 160 + Math.floor(i / 12) * 10;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + 10, py - 6); ctx.stroke();
  }
}
function update(){
  const pins = Math.round(I * N / 16 * (core ? 1 : 0.25));
  const leftN = dir > 0;
  $('iS').textContent = I.toFixed(1) + ' A';
  $('nS').textContent = N;
  $('coreS').textContent = core ? '有' : '无';
  $('poleS').textContent = (leftN ? 'N' : 'S') + ' 极';
  $('poleS').style.color = leftN ? 'var(--red)' : 'var(--blue)';
  $('pinS').textContent = pins + ' 枚';
  $('iV').textContent = I.toFixed(1) + ' A';
  $('nV').textContent = N;
  $('coreBtn').textContent = core ? '抽走铁芯' : '插入铁芯';
  $('fb').innerHTML = '通电螺线管外部的磁场与<b>条形磁铁</b>相似，左端为 <b>' + (leftN ? 'N' : 'S') + ' 极</b>，右端为 <b>' + (leftN ? 'S' : 'N') +
    ' 极</b>。用安培定则（右手螺旋）：右手握住螺线管，四指指向电流方向，大拇指所指的一端就是 N 极。电流越大、匝数越多、插入铁芯，磁性越强——当前吸起 <b>' + pins + ' 枚</b>大头针。';
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('iSl', v => { I = v; update(); });
bind('nSl', v => { N = v; update(); });
$('dirBtn').addEventListener('click', () => { dir = -dir; update(); });
$('coreBtn').addEventListener('click', () => { core = !core; update(); });
$('resetBtn').addEventListener('click', () => {
  I = 1; N = 200; dir = 1; core = true; $('iSl').value = 1; $('nSl').value = 200; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='奥斯特实验证明通电导线周围存在磁场；通电螺线管外部磁场与条形磁铁相似，磁极由电流方向决定（安培定则）；电磁铁磁性强弱与电流大小、线圈匝数、有无铁芯有关。',
        howto='拖动电流 I 与匝数 N 滑杆，点“改变电流方向”看磁极与磁针偏转，“抽走铁芯”看吸起大头针数量变化。',
        conclusion='电流方向改变，磁极对调；电流越大、匝数越多、插入铁芯，吸起大头针越多、磁性越强；通电螺线管相当于一个电磁铁。',
        pitfall='磁极由电流方向决定，与电流大小无关；电磁铁的优点是可以控制磁性的有无、强弱和极性；小磁针 N 极所指方向是该点磁场方向。',
    ),
))
