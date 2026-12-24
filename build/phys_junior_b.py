# -*- coding: utf-8 -*-
"""物理 · 初中（补）：声现象、物态变化、质量与密度、力、运动和力。"""

TOOLS = []

# ───────────────────────── 1. 声音的产生与传播实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/声音的产生与传播实验室.html',
    title='声音的产生与传播实验室',
    subject='物理', grade='初中', topic='声现象', difficulty='低', priority='A', cognitive='模拟',
    desc='改变介质与真空状态，看声波怎样传播，音调和响度怎样随频率、振幅变化',
    sub='敲响音叉，看声波在空气、水、钢中传播；抽成真空后还能听到声音吗？',
    pedagogy='''V1 动态跃迁: 声波随介质与频率连续变化，真空时停止传播
// PEDAGOGY V2 表征桥接: 音叉振动、声波波形、声速与频率读数同步
// PEDAGOGY V4 信号聚焦: 蓝色声波 + 青色"能传声"状态
// PEDAGOGY V6 动作-数学一致: 频率升高→波形变密、音调变高
// PEDAGOGY V7 单一认知动作: 模拟（声波的产生与传播）
// PEDAGOGY V8 概念反馈: 揭示"声音由振动产生、需要介质，真空不能传声"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">介质</div><div class="stat-val" id="medS" style="color:var(--blue)">空气</div></div>
    <div class="stat"><div class="stat-lbl">声速 v</div><div class="stat-val" id="vS">340 m/s</div></div>
    <div class="stat"><div class="stat-lbl">频率 f（音调）</div><div class="stat-val" id="fS">440 Hz</div></div>
    <div class="stat"><div class="stat-lbl">能否传声</div><div class="stat-val" id="okS" style="color:var(--teal)">能</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">频率 f（决定音调）</span><span class="ctrl-val" id="fV">440 Hz</span></div><input type="range" id="fSl" min="100" max="1000" step="10" value="440"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">振幅 A（决定响度）</span><span class="ctrl-val" id="aV">1.0</span></div><input type="range" id="aSl" min="0.2" max="1.6" step="0.1" value="1"></div>
  </div>
  <div class="btn-row">
    <button class="btn active" data-med="空气">空气</button>
    <button class="btn" data-med="水">水</button>
    <button class="btn" data-med="钢">钢</button>
    <button class="btn teal" id="vacBtn">抽成真空</button>
    <button class="btn" id="strikeBtn">▶ 敲击音叉</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, med = '空气', vacuum = false, f = 440, amp = 1, phase = 0, last = 0;
const SPEED = {'空气': 340, '水': 1500, '钢': 5200};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const v = SPEED[med], cy = 170;
  // 地面/介质背景
  ctx.fillStyle = vacuum ? '#eceae4' : '#eef4fb';
  rr(ctx, 20, 40, W - 40, 230, 14); ctx.fill();
  ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText(vacuum ? '真空罩：没有介质' : '介质：' + med, 34, 50);
  // 音叉
  const fx0 = 86, wig = Math.sin(phase * 2) * 5 * amp;
  ctx.strokeStyle = C.blue; ctx.lineWidth = 6; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(fx0 - 12, 130 + wig); ctx.lineTo(fx0 - 12, 210 + wig); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(fx0 + 12, 130 - wig); ctx.lineTo(fx0 + 12, 210 - wig); ctx.stroke();
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(fx0, 210); ctx.lineTo(fx0, 232); ctx.stroke();
  ctx.strokeStyle = C.blueD; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(fx0, 232); ctx.lineTo(fx0 + 20, 232); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('音叉（振动发声）', fx0, 240);
  // 接收者
  const rx = W - 92;
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(rx, cy, 26, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('耳', rx, cy);
  // 声波
  const x0 = 130, x1 = rx - 34;
  if(vacuum){
    ctx.strokeStyle = C.ink3; ctx.setLineDash([6, 6]); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x0, cy); ctx.lineTo(x1, cy); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.red; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('真空不能传声', (x0 + x1) / 2, cy - 48);
  } else {
    const lambda = Math.max(22, Math.min(200, 26 + 150 * (v / f) / 3.4));
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath();
    for(let x = x0; x <= x1; x += 2){
      const y = cy + amp * 26 * Math.sin((x - x0) / lambda * Math.PI * 2 - phase);
      if(x === x0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
    ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('声波（纵波示意）', (x0 + x1) / 2, cy - 40);
    arrow(ctx, (x0 + x1) / 2 - 30, cy + 56, (x0 + x1) / 2 + 30, cy + 56, C.teal, 2, 8);
    ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('传播方向', (x0 + x1) / 2 + 38, cy + 48);
  }
  // 底部说明
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('声音的传播需要介质：固体 > 液体 > 气体（声速）', 34, 292);
}
function update(){
  $('medS').textContent = med;
  $('vS').textContent = SPEED[med] + ' m/s';
  $('fS').textContent = f + ' Hz';
  $('okS').textContent = vacuum ? '不能' : '能';
  $('okS').style.color = vacuum ? 'var(--red)' : 'var(--teal)';
  $('fV').textContent = f + ' Hz';
  $('aV').textContent = amp.toFixed(1);
  $('vacBtn').textContent = vacuum ? '恢复空气' : '抽成真空';
  $('vacBtn').classList.toggle('active', vacuum);
  const fb = vacuum
    ? '真空罩里的空气被抽走后，<b>听不到</b>音叉的声音：声音的传播需要介质，<b>真空不能传声</b>。'
    : '声音是由物体<b>振动</b>产生的，通过' + med + '传到耳朵，当前声速 <b>' + SPEED[med] + ' m/s</b>。频率 ' + f + ' Hz 决定<b>音调</b>，振幅决定<b>响度</b>。';
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(!vacuum) phase += dt * 8;
  draw();
  requestAnimationFrame(loop);
}
function init(){
  ctx = fitCanvas(cvs, H);
  draw(); update();
  requestAnimationFrame(loop);
}
bind('fSl', v => { f = v; update(); });
bind('aSl', v => { amp = v; update(); });
document.querySelectorAll('[data-med]').forEach(b => b.addEventListener('click', () => {
  med = b.dataset.med; vacuum = false;
  document.querySelectorAll('[data-med]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('vacBtn').addEventListener('click', () => { vacuum = !vacuum; update(); });
$('strikeBtn').addEventListener('click', () => { phase = 0; });
$('resetBtn').addEventListener('click', () => {
  med = '空气'; vacuum = false; f = 440; amp = 1; phase = 0;
  $('fSl').value = 440; $('aSl').value = 1;
  document.querySelectorAll('[data-med]').forEach(x => x.classList.toggle('active', x.dataset.med === '空气'));
  update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='s = vt：介质一定（声速 v 一定）时，传播距离与时间成正比'),
    explain=dict(
        principle='声音由物体振动产生，传播需要介质（固体、液体、气体），真空不能传声；声速 v 固>液>气，15°C 空气中约 340 m/s。频率决定音调，振幅决定响度。',
        howto='先选介质（空气/水/钢），敲击音叉看声波传到耳朵；再点“抽成真空”，观察声波是否还能传播；拖动频率与振幅滑杆比较音调和响度。',
        conclusion='介质不同，声速不同（钢 5200 m/s > 水 1500 m/s > 空气 340 m/s）；抽成真空后声波消失、听不到声音；频率越高波形越密、音调越高。',
        pitfall='真空不能传声，但光可以在真空中传播；音调由频率决定、响度由振幅决定，两者不要混淆；声波是纵波，图中的正弦曲线只是示意。',
    ),
))

# ───────────────────────── 2. 熔化与沸腾温度图像实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/熔化与沸腾温度图像实验室.html',
    title='熔化与沸腾温度图像实验室',
    subject='物理', grade='初中', topic='物态变化', difficulty='中', priority='A', cognitive='变换',
    desc='加热海波、石蜡或水，绘制温度-时间图像，比较晶体与非晶体的熔化规律',
    sub='选择物质并开始加热，看温度-时间曲线上的熔点、沸点和水平平台',
    pedagogy='''V1 动态跃迁: 温度随加热时间连续变化，熔化/沸腾阶段出现水平平台
// PEDAGOGY V2 表征桥接: 温度计读数、温度-时间图像、状态标签同步更新
// PEDAGOGY V5 操作先于符号: 先看曲线形状，再由反馈归纳晶体/非晶体区别
// PEDAGOGY V7 单一认知动作: 变换（加热时间→温度图像）
// PEDAGOGY V8 概念反馈: 揭示"晶体熔化时吸热但温度不变"''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">物质</div><div class="stat-val" id="subS" style="color:var(--blue)">海波</div></div>
    <div class="stat"><div class="stat-lbl">温度 T</div><div class="stat-val" id="tS">30 °C</div></div>
    <div class="stat"><div class="stat-lbl">状态</div><div class="stat-val" id="stS" style="color:var(--teal)">固态</div></div>
    <div class="stat"><div class="stat-lbl">阶段</div><div class="stat-val" id="phS">升温</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">加热时间 t</span><span class="ctrl-val" id="tV">0.0 min</span></div><input type="range" id="tSl" min="0" max="10" step="0.1" value="0"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">选择物质</span><span class="ctrl-val" id="subV">海波（晶体）</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-sub="海波（晶体）">海波</button>
        <button class="btn" data-sub="石蜡（非晶体）">石蜡</button>
        <button class="btn" data-sub="水（沸腾）">水</button>
      </div>
    </div>
  </div>
  <div class="btn-row">
    <button class="btn teal" id="playBtn">▶ 加热</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, subKey = '海波（晶体）', t = 0, playing = false, last = 0;
const SUBS = {
  '海波（晶体）': {pts: [[0, 30], [3, 48], [7, 48], [10, 68]], kind: 'crystal', label: '海波', melt: 48, color: '#2a5c8f'},
  '石蜡（非晶体）': {pts: [[0, 30], [4, 42], [8, 54], [10, 64]], kind: 'amorphous', label: '石蜡', color: '#854f0b'},
  '水（沸腾）': {pts: [[0, 20], [4, 100], [9, 100], [10, 100]], kind: 'boil', label: '水', boil: 100, color: '#0f6e56'}
};
function tempAt(sub, tt){
  const p = sub.pts;
  if(tt <= p[0][0]) return p[0][1];
  for(let i = 1; i < p.length; i++){
    if(tt <= p[i][0]){
      const [t0, y0] = p[i - 1], [t1, y1] = p[i];
      return y0 + (y1 - y0) * (tt - t0) / (t1 - t0);
    }
  }
  return p[p.length - 1][1];
}
function stageOf(sub, tt){
  if(sub.kind === 'crystal') return tt < 3 ? ['固态', '升温'] : tt < 7 ? ['固液共存', '熔化中（吸热，温度不变）'] : ['液态', '升温'];
  if(sub.kind === 'amorphous') return tt < 4 ? ['固态', '变软升温'] : ['液态', '继续升温'];
  return tt < 4 ? ['液态', '升温'] : tt < 9 ? ['液气共存', '沸腾中（吸热，温度不变）'] : ['气态', '沸腾'];
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const sub = SUBS[subKey], L = 52, R = W - 22, T = 24, B = H - 36;
  const x = tt => L + (R - L) * tt / 10;
  const y = v => B - (B - T) * v / 120;
  // 网格与坐标轴
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  for(let v = 0; v <= 120; v += 20){ ctx.beginPath(); ctx.moveTo(L, y(v)); ctx.lineTo(R, y(v)); ctx.stroke(); }
  for(let tt = 0; tt <= 10; tt += 1){ ctx.beginPath(); ctx.moveTo(x(tt), T); ctx.lineTo(x(tt), B); ctx.stroke(); }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let v = 0; v <= 120; v += 20) ctx.fillText(v + '', L - 6, y(v));
  ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let tt = 0; tt <= 10; tt += 2) ctx.fillText(tt + ' min', x(tt), B + 8);
  ctx.save(); ctx.translate(14, (T + B) / 2); ctx.rotate(-Math.PI / 2); ctx.textAlign = 'center'; ctx.fillText('温度 T / °C', 0, 0); ctx.restore();
  // 平台虚线
  if(sub.melt !== undefined){
    ctx.strokeStyle = C.amber; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(L, y(sub.melt)); ctx.lineTo(R, y(sub.melt)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom'; ctx.fillText('熔点 ' + sub.melt + '°C', L + 6, y(sub.melt) - 4);
  }
  if(sub.boil !== undefined){
    ctx.strokeStyle = C.amber; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.moveTo(L, y(sub.boil)); ctx.lineTo(R, y(sub.boil)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom'; ctx.fillText('沸点 ' + sub.boil + '°C', L + 6, y(sub.boil) - 4);
  }
  // 曲线（已加热部分）
  ctx.strokeStyle = sub.color; ctx.lineWidth = 3; ctx.beginPath();
  const n = Math.max(1, Math.round(t / 0.05));
  for(let i = 0; i <= n; i++){
    const tt = Math.min(t, i * 0.05), yy = tempAt(sub, tt);
    if(i === 0) ctx.moveTo(x(tt), y(yy)); else ctx.lineTo(x(tt), y(yy));
  }
  ctx.stroke();
  const curT = tempAt(sub, t);
  ctx.fillStyle = sub.color; ctx.beginPath(); ctx.arc(x(t), y(curT), 5, 0, Math.PI * 2); ctx.fill();
  // 温度计
  const thx = W - 46, thy0 = 46, thy1 = 260;
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, thx - 8, thy0, 16, thy1 - thy0, 8); ctx.stroke();
  ctx.fillStyle = C.red; ctx.fillRect(thx - 4, y2(curT), 8, thy1 - y2(curT));
  function y2(v){ return thy1 - (thy1 - thy0) * v / 120; }
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText(curT.toFixed(0) + '°C', thx, thy1 + 6);
}
function update(){
  const sub = SUBS[subKey];
  const curT = tempAt(sub, t), [st, ph] = stageOf(sub, t);
  $('subS').textContent = sub.label;
  $('tS').textContent = curT.toFixed(0) + ' °C';
  $('stS').textContent = st;
  $('phS').textContent = ph.split('（')[0];
  $('tV').textContent = t.toFixed(1) + ' min';
  $('subV').textContent = subKey;
  $('playBtn').textContent = playing ? '⏸ 暂停' : '▶ 加热';
  let fb;
  if(sub.kind === 'crystal'){
    fb = '海波是<b>晶体</b>：熔化时（3~7 min）虽然继续吸热，但温度保持在 <b>48°C</b> 不变，出现水平平台，这个温度就是<b>熔点</b>。';
  } else if(sub.kind === 'amorphous'){
    fb = '石蜡是<b>非晶体</b>：加热过程中先变软再变稀，温度<b>一直上升</b>，没有固定的熔点，曲线没有水平平台。';
  } else {
    fb = '水沸腾时（4~9 min）继续吸热，但温度保持在 <b>100°C</b> 不变，这个温度就是<b>沸点</b>；沸腾前温度持续上升。';
  }
  $('fb').innerHTML = fb + ' 当前 t=' + t.toFixed(1) + ' min，T=' + curT.toFixed(0) + '°C（' + st + '）。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(playing){
    t = Math.min(10, t + dt * 0.9);
    if(t >= 10) playing = false;
    $('tSl').value = t;
    update();
  }
  draw();
  requestAnimationFrame(loop);
}
function init(){
  ctx = fitCanvas(cvs, H);
  draw(); update(); requestAnimationFrame(loop);
}
bind('tSl', v => { t = v; playing = false; update(); });
document.querySelectorAll('[data-sub]').forEach(b => b.addEventListener('click', () => {
  subKey = b.dataset.sub; t = 0; playing = false; $('tSl').value = 0;
  document.querySelectorAll('[data-sub]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('playBtn').addEventListener('click', () => {
  if(t >= 10) t = 0;
  playing = !playing; update();
});
$('resetBtn').addEventListener('click', () => {
  t = 0; playing = false; $('tSl').value = 0; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/分段函数编辑器.html', name='分段函数编辑器',
                  note='晶体熔化曲线是“升温—水平—再升温”的分段函数，平台对应熔点'),
    explain=dict(
        principle='晶体有固定熔点：熔化时继续吸热但温度不变（图像出现水平平台）；非晶体没有固定熔点，温度持续上升；液体沸腾时吸热但温度保持在沸点。',
        howto='选择海波、石蜡或水，拖动“加热时间”或点“加热”，观察温度计读数、状态变化与温度-时间曲线上的平台。',
        conclusion='海波在 48°C 出现熔化平台（固液共存）；石蜡曲线没有平台；水在 100°C 出现沸腾平台。平台说明“吸热但温度不变”。',
        pitfall='熔化/沸腾时温度不变，但物体仍在吸热（内能增加）；熔点与沸点还与气压有关（标准大气压下水沸点 100°C）；海波熔化是固液共存，不是“没有液态”。',
    ),
))

# ───────────────────────── 3. 密度测量实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/密度测量实验室.html',
    title='密度测量实验室',
    subject='物理', grade='初中', topic='质量与密度', difficulty='中', priority='A', cognitive='变换',
    desc='调节质量与体积，用 ρ=m/V 计算密度并与常见物质比较',
    sub='用天平测质量、量筒测体积，算一算这块物质可能是什么',
    pedagogy='''V1 动态跃迁: 质量或体积改变时密度读数实时变化
// PEDAGOGY V2 表征桥接: 天平读数、量筒液面、密度公式同步更新
// PEDAGOGY V5 操作先于符号: 先调质量与体积，再看 ρ=m/V 的计算结果
// PEDAGOGY V7 单一认知动作: 变换（m、V → ρ）
// PEDAGOGY V8 概念反馈: 揭示“同种物质 m 与 V 成正比，比值 ρ 不变”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">质量 m</div><div class="stat-val" id="mS" style="color:var(--blue)">270 g</div></div>
    <div class="stat"><div class="stat-lbl">体积 V</div><div class="stat-val" id="vS">100 cm³</div></div>
    <div class="stat"><div class="stat-lbl">密度 ρ = m/V</div><div class="stat-val" id="rhoS" style="color:var(--teal)">2.70 g/cm³</div></div>
    <div class="stat"><div class="stat-lbl">可能是</div><div class="stat-val" id="idS">铝</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">质量 m</span><span class="ctrl-val" id="mV">270 g</span></div><input type="range" id="mSl" min="10" max="800" step="5" value="270"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">体积 V</span><span class="ctrl-val" id="vV">100 cm³</span></div><input type="range" id="vSl" min="10" max="300" step="5" value="100"></div>
  </div>
  <div class="btn-row">
    <button class="btn active" data-mat="铝">铝 2.7</button>
    <button class="btn" data-mat="铁">铁 7.9</button>
    <button class="btn" data-mat="水">水 1.0</button>
    <button class="btn" data-mat="酒精">酒精 0.8</button>
    <button class="btn" data-mat="木块">木块 0.6</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 300;
let ctx, m = 270, v = 100;
const MATS = [['木块', 0.6], ['酒精', 0.8], ['水', 1.0], ['铝', 2.7], ['铁', 7.9]];
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const rho = m / v;
  // 左：天平
  const bx = W * 0.27, by = 190;
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(bx, 70); ctx.lineTo(bx, by); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(bx - 62, 92); ctx.lineTo(bx + 62, 92); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.beginPath(); ctx.moveTo(bx - 34, by); ctx.lineTo(bx + 34, by); ctx.lineTo(bx + 46, by + 18); ctx.lineTo(bx - 46, by + 18); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(bx - 58, 94); ctx.lineTo(bx - 58, 130); ctx.moveTo(bx + 58, 94); ctx.lineTo(bx + 58, 130); ctx.stroke();
  ctx.fillStyle = C.blueL; rr(ctx, bx - 78, 130, 40, 10, 4); ctx.fill();
  ctx.fillStyle = C.blue; rr(ctx, bx - 66, 112, 16, 18, 3); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('天平：质量 ' + m + ' g', bx, by + 26);
  // 右：量筒
  const cx = W * 0.72, ctop = 62, cbot = 232, cw = 84;
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, cx - cw / 2, ctop, cw, cbot - ctop, 8); ctx.stroke();
  const maxV = 300, lvl = cbot - (cbot - ctop - 10) * Math.min(1, v / maxV);
  ctx.fillStyle = 'rgba(42,92,143,.18)'; ctx.fillRect(cx - cw / 2 + 3, lvl, cw - 6, cbot - lvl - 2);
  ctx.fillStyle = C.blue; ctx.fillRect(cx - cw / 2 + 3, lvl - 4, cw - 6, 5);
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.fillStyle = C.ink2; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  for(let q = 0; q <= maxV; q += 50){
    const yy = cbot - (cbot - ctop - 10) * q / maxV;
    ctx.beginPath(); ctx.moveTo(cx - cw / 2, yy); ctx.lineTo(cx - cw / 2 + 10, yy); ctx.stroke();
    ctx.fillText(q + '', cx - cw / 2 - 5, yy);
  }
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('量筒：体积 ' + v + ' cm³', cx, cbot + 14);
  // 中间公式
  ctx.fillStyle = C.teal; ctx.font = "bold 16px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('ρ = m / V = ' + m + ' / ' + v + ' = ' + rho.toFixed(2) + ' g/cm³', W / 2, 36);
}
function update(){
  const rho = m / v;
  let best = MATS[0], bd = 1e9;
  MATS.forEach(([n, d]) => { const dd = Math.abs(d - rho); if(dd < bd){ bd = dd; best = [n, d]; } });
  const ok = bd < 0.25;
  $('mS').textContent = m + ' g';
  $('vS').textContent = v + ' cm³';
  $('rhoS').textContent = rho.toFixed(2) + ' g/cm³';
  $('idS').textContent = ok ? best[0] : '未知';
  $('mV').textContent = m + ' g';
  $('vV').textContent = v + ' cm³';
  $('fb').innerHTML = '密度 ρ = m/V = ' + m + ' g ÷ ' + v + ' cm³ = <b>' + rho.toFixed(2) + ' g/cm³</b>。' +
    (ok ? '与 <b>' + best[0] + '</b>（' + best[1] + ' g/cm³）接近，这块物质可能是' + best[0] + '。' : '与常见物质密度都不接近，可能是混合物或测量有误差。') +
    ' 同种物质质量与体积成正比，比值 ρ 不变。';
}
function init(){
  ctx = fitCanvas(cvs, H); draw(); update();
}
bind('mSl', x => { m = x; update(); });
bind('vSl', x => { v = x; update(); });
document.querySelectorAll('[data-mat]').forEach(b => b.addEventListener('click', () => {
  const rho = {铝: 2.7, 铁: 7.9, 水: 1.0, 酒精: 0.8, 木块: 0.6}[b.dataset.mat];
  v = 100; m = Math.max(10, Math.min(800, Math.round(rho * v / 5) * 5));
  $('mSl').value = m; $('vSl').value = v;
  document.querySelectorAll('[data-mat]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('resetBtn').addEventListener('click', () => {
  m = 270; v = 100; $('mSl').value = m; $('vSl').value = v;
  document.querySelectorAll('[data-mat]').forEach(x => x.classList.toggle('active', x.dataset.mat === '铝'));
  update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/一次函数滑杆实验室.html', name='一次函数滑杆实验室',
                  note='m = ρV 是过原点的正比例函数，斜率就是密度 ρ'),
    explain=dict(
        principle='密度是物质的一种特性：ρ = m/V，同种物质质量与体积成正比（m-V 图是过原点的直线，斜率是 ρ）；不同物质密度一般不同。',
        howto='拖动质量 m 与体积 V 滑杆（或点常见物质按钮），观察天平、量筒读数与 ρ=m/V 的计算结果，判断它可能是哪种物质。',
        conclusion='质量与体积的比值 ρ 与 m、V 大小无关，反映物质种类：铝 2.7、铁 7.9、水 1.0、酒精 0.8、木块 0.6 g/cm³。',
        pitfall='密度是比值定义式，不能说“密度与质量成正比”；单位要统一（g 与 cm³ 对应 g/cm³，kg 与 m³ 对应 kg/m³）；测量顺序应先测质量再测体积，否则物块沾水会使质量偏大。',
    ),
))

# ───────────────────────── 4. 力的三要素实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/力的三要素实验室.html',
    title='力的三要素实验室',
    subject='物理', grade='初中', topic='力', difficulty='低', priority='A', cognitive='变换',
    desc='改变力的大小、方向和作用点，看门绕轴转动的效果怎样变化',
    sub='拖一拖力的箭头，看同样大小的力作用在门的不同位置、不同方向会怎样',
    pedagogy='''V1 动态跃迁: 力的三要素改变，门的转动效果实时变化
// PEDAGOGY V2 表征桥接: 力的箭头、作用点、转动效果与读数同步
// PEDAGOGY V4 信号聚焦: 蓝色力箭头 + 青色转动效果
// PEDAGOGY V6 动作-数学一致: 力越大/力臂越长→转动效果越明显
// PEDAGOGY V7 单一认知动作: 变换（三要素 → 作用效果）
// PEDAGOGY V8 概念反馈: 揭示“力的作用效果由大小、方向、作用点共同决定”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">力 F</div><div class="stat-val" id="fS" style="color:var(--blue)">10 N</div></div>
    <div class="stat"><div class="stat-lbl">方向 θ（与门面夹角）</div><div class="stat-val" id="thS">90°</div></div>
    <div class="stat"><div class="stat-lbl">作用点到轴距离 L</div><div class="stat-val" id="lS">50 cm</div></div>
    <div class="stat"><div class="stat-lbl">转动效果 F·L·sinθ</div><div class="stat-val" id="eS" style="color:var(--teal)">5.0</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">力 F</span><span class="ctrl-val" id="fV">10 N</span></div><input type="range" id="fSl" min="0" max="20" step="1" value="10"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">方向 θ（相对门面）</span><span class="ctrl-val" id="thV">90°</span></div><input type="range" id="thSl" min="-90" max="90" step="5" value="90"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">作用点位置 L</span><span class="ctrl-val" id="lV">50 cm</span></div><input type="range" id="lSl" min="10" max="100" step="5" value="50"></div>
    <div class="ctrl" style="justify-content:flex-end"><button class="btn" id="resetBtn">↺ 重置</button></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, F = 10, th = 90, L = 50;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const hinge = {x: W * 0.24, y: 200};
  const doorLen = Math.min(360, W * 0.52);
  const eff = F * (L / 100) * Math.sin(th * Math.PI / 180);
  const rot = Math.max(-0.55, Math.min(0.55, eff / 14));
  // 地面线
  ctx.strokeStyle = C.border; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(30, 250); ctx.lineTo(W - 30, 250); ctx.stroke();
  // 门（绕铰链旋转）
  ctx.save(); ctx.translate(hinge.x, hinge.y); ctx.rotate(rot);
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  rr(ctx, 0, -26, doorLen, 52, 6); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(doorLen - 18, 0, 5, 0, Math.PI * 2); ctx.fill();
  // 作用点
  const px = doorLen * L / 100;
  ctx.fillStyle = C.amber; ctx.beginPath(); ctx.arc(px, 0, 6, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  // 力箭头（从作用点按世界角度 θ 画出，长度随 F）
  const ang = rot + th * Math.PI / 180;
  const ox = hinge.x + Math.cos(rot) * doorLen * L / 100;
  const oy = hinge.y + Math.sin(rot) * doorLen * L / 100;
  const len = 18 + F * 7;
  const tx = ox + Math.cos(ang) * len, ty = oy + Math.sin(ang) * len;
  if(F > 0) arrow(ctx, ox, oy, tx, ty, C.blue, 3, 10);
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  if(F > 0) ctx.fillText('F=' + F + 'N', tx + 8, ty);
  // 标注
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('门（俯视图，左端为转轴）', hinge.x + doorLen / 2, 260);
  ctx.fillText('作用点', ox, oy + 26);
  // 转动方向提示
  ctx.fillStyle = C.teal; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(Math.abs(eff) < 0.2 ? '没有转动效果' : (eff > 0 ? '逆时针转动 ↺' : '顺时针转动 ↻'), W / 2, 46);
}
function update(){
  const eff = F * (L / 100) * Math.sin(th * Math.PI / 180);
  $('fS').textContent = F + ' N';
  $('thS').textContent = th + '°';
  $('lS').textContent = L + ' cm';
  $('eS').textContent = eff.toFixed(1);
  $('fV').textContent = F + ' N';
  $('thV').textContent = th + '°';
  $('lV').textContent = L + ' cm';
  let fb = '力的三要素是<b>大小、方向、作用点</b>，它们都会影响力的作用效果。';
  if(F === 0) fb += ' 现在 F=0，门不会被推动。';
  else if(th === 0) fb += ' 力的方向正好沿着门面（θ=0°），力的作用线通过转轴，<b>不能使门转动</b>。';
  else fb += ' 当前转动效果 = F·L·sinθ = ' + F + '×' + (L / 100).toFixed(2) + '×sin' + th + '° = <b>' + eff.toFixed(1) + '</b>；力越大、作用点离轴越远、力越垂直于门面，转动效果越明显。';
  $('fb').innerHTML = fb;
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); }
bind('fSl', v => { F = v; update(); });
bind('thSl', v => { th = v; update(); });
bind('lSl', v => { L = v; update(); });
$('resetBtn').addEventListener('click', () => {
  F = 10; th = 90; L = 50; $('fSl').value = 10; $('thSl').value = 90; $('lSl').value = 50; update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/初中/三角函数坡度实验室.html', name='三角函数坡度实验室',
                  note='转动效果 F·L·sinθ 中，方向角 θ 的正弦值决定“垂直于门面”的那部分力'),
    explain=dict(
        principle='力的三要素：大小、方向、作用点，它们共同影响力的作用效果（力可以改变物体的形状，也可以改变物体的运动状态）。画力的示意图时，用带箭头的线段表示力，箭头方向表示力的方向，起点表示作用点。',
        howto='拖动 F、θ、L 三个滑杆，看门绕转轴转动角度与转动效果读数怎样变化；试试把 θ 调到 0°（力沿门面）会怎样。',
        conclusion='力越大、作用点离转轴越远、力的方向越垂直于门面，转动效果越明显；当力的作用线通过转轴（θ=0°）时不能使门转动。',
        pitfall='力的作用效果不只由大小决定，方向和作用点同样重要；力的示意图要标出作用点、箭头和符号（如 F=10 N），不能只画一条线；转动效果 F·L·sinθ 是高中力矩的雏形，初中只需知道“方向、作用点会影响效果”。',
    ),
))

# ───────────────────────── 5. 二力平衡与惯性实验室 ─────────────────────────
TOOLS.append(dict(
    path='物理/初中/二力平衡与惯性实验室.html',
    title='二力平衡与惯性实验室',
    subject='物理', grade='初中', topic='运动和力', difficulty='中', priority='A', cognitive='比较',
    desc='让小车在不同粗糙程度的水平面上滑行，比较滑行距离并推理牛顿第一定律',
    sub='同一小车从斜面滑下，水平面越光滑，它能滑多远？',
    pedagogy='''V1 动态跃迁: 阻力不同，小车滑行距离明显不同
// PEDAGOGY V2 表征桥接: 阻力标签、滑行轨迹、距离读数同步
// PEDAGOGY V3 分步揭示: 先比较三种表面，再给出“理想光滑”的推理
// PEDAGOGY V7 单一认知动作: 比较（不同阻力下的滑行距离）
// PEDAGOGY V8 概念反馈: 揭示“阻力为零时小车将永远匀速运动”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">水平面</div><div class="stat-val" id="surfS" style="color:var(--blue)">木板</div></div>
    <div class="stat"><div class="stat-lbl">阻力系数 μ</div><div class="stat-val" id="muS">0.10</div></div>
    <div class="stat"><div class="stat-lbl">滑行距离 s</div><div class="stat-val" id="dS" style="color:var(--teal)">0.0 m</div></div>
    <div class="stat"><div class="stat-lbl">运动状态</div><div class="stat-val" id="stS">静止</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">释放高度 h（决定初速度）</span><span class="ctrl-val" id="hV">0.6 m</span></div><input type="range" id="hSl" min="0.2" max="1.0" step="0.1" value="0.6"></div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">水平面材料</span><span class="ctrl-val" id="surfV">木板</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn" data-s="毛巾" data-mu="0.40">毛巾</button>
        <button class="btn" data-s="棉布" data-mu="0.25">棉布</button>
        <button class="btn active" data-s="木板" data-mu="0.10">木板</button>
        <button class="btn teal" data-s="理想光滑" data-mu="0">理想光滑</button>
      </div>
    </div>
  </div>
  <div class="btn-row">
    <button class="btn teal" id="playBtn">▶ 释放小车</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 330;
let ctx, surf = '木板', mu = 0.10, h = 0.6;
let phase = 'idle', pos = 0, vel = 0, dist = 0, last = 0;
const G = 10, PX_PER_M = 70;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const groundY = 262, rampTop = {x: 46, y: 120}, rampBot = {x: 190, y: groundY};
  // 水平面
  ctx.fillStyle = mu === 0 ? '#dff3ec' : '#efece4';
  ctx.fillRect(rampBot.x, groundY, W - rampBot.x - 16, 16);
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(rampBot.x, groundY); ctx.lineTo(W - 16, groundY); ctx.stroke();
  if(mu > 0){
    ctx.strokeStyle = mu >= 0.4 ? '#b08b6a' : mu >= 0.25 ? '#c9b79c' : '#d8cfbf'; ctx.lineWidth = 2;
    for(let x = rampBot.x + 6; x < W - 20; x += 10){
      ctx.beginPath(); ctx.moveTo(x, groundY + 16); ctx.lineTo(x + 4, groundY + 10); ctx.stroke();
    }
  }
  // 斜面
  ctx.fillStyle = '#e8e4d8'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(rampTop.x, rampTop.y); ctx.lineTo(rampBot.x, groundY); ctx.lineTo(rampTop.x, groundY); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('斜面 h=' + h.toFixed(1) + ' m', 28, 270);
  ctx.textAlign = 'center';
  ctx.fillText('水平面：' + surf + (mu === 0 ? '（无阻力）' : '（μ=' + mu.toFixed(2) + '）'), (rampBot.x + W - 16) / 2, groundY + 26);
  // 刻度尺
  ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.fillStyle = C.ink3; ctx.font = "10px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  for(let d = 0; d <= 10; d++){
    const x = rampBot.x + d * PX_PER_M;
    if(x > W - 20) break;
    ctx.beginPath(); ctx.moveTo(x, groundY - 4); ctx.lineTo(x, groundY); ctx.stroke();
    ctx.fillText(d + 'm', x, groundY + 40);
  }
  // 小车位置
  let cx, cy, ang = 0;
  if(phase === 'ramp'){
    const u = pos;
    cx = rampTop.x + (rampBot.x - rampTop.x) * u; cy = rampTop.y + (rampBot.y - rampTop.y) * u;
    ang = Math.atan2(rampBot.y - rampTop.y, rampBot.x - rampTop.x);
  } else if(phase === 'flat' || phase === 'stop'){
    cx = rampBot.x + pos * PX_PER_M; cy = groundY - 2; ang = 0;
  } else {
    cx = rampTop.x + 10; cy = rampTop.y - 2; ang = Math.atan2(rampBot.y - rampTop.y, rampBot.x - rampTop.x);
  }
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.fillStyle = C.blue; rr(ctx, -16, -16, 32, 16, 4); ctx.fill();
  ctx.fillStyle = C.blueD; ctx.beginPath(); ctx.arc(-9, 0, 4, 0, Math.PI * 2); ctx.arc(9, 0, 4, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  // 距离标注
  if(dist > 0.05){
    const x2 = rampBot.x + dist * PX_PER_M;
    ctx.strokeStyle = C.teal; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(rampBot.x, groundY - 30); ctx.lineTo(Math.min(x2, W - 18), groundY - 30); ctx.stroke();
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('s=' + dist.toFixed(1) + ' m', Math.min(x2, W - 18), groundY - 34);
  }
}
function update(){
  $('surfS').textContent = surf;
  $('muS').textContent = mu === 0 ? '0（理想）' : mu.toFixed(2);
  $('dS').textContent = dist.toFixed(1) + ' m';
  $('stS').textContent = phase === 'idle' ? '静止' : phase === 'ramp' ? '加速下滑' : phase === 'flat' ? '减速滑行' : '停止';
  $('hV').textContent = h.toFixed(1) + ' m';
  $('surfV').textContent = surf;
  let fb;
  if(phase === 'idle') fb = '让同一小车从同一高度由静止滑下，到达水平面时速度相同；改变水平面粗糙程度，比较它滑行的距离。';
  else if(mu === 0) fb = '理想光滑水平面上没有阻力，小车速度不再减小，将<b>一直做匀速直线运动</b>——这就是牛顿第一定律的推理。';
  else fb = surf + '表面阻力系数 μ=' + mu.toFixed(2) + '，小车滑行 <b>' + dist.toFixed(1) + ' m</b> 后停下。表面越光滑、阻力越小，滑行越远。';
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.04, (ts - last) / 1000 || 0); last = ts;
  if(phase === 'ramp'){
    pos += dt * 1.6;
    if(pos >= 1){ phase = 'flat'; pos = 0; vel = Math.sqrt(2 * G * h * 0.8); }
  } else if(phase === 'flat'){
    if(mu === 0){
      pos += vel * dt * 0.55; dist = pos;
      if(rampBotX() + pos * PX_PER_M > cvs.getBoundingClientRect().width - 30){ pos = (cvs.getBoundingClientRect().width - 40 - rampBotX()) / PX_PER_M; dist = pos; }
    } else {
      vel -= mu * G * dt;
      if(vel <= 0){ vel = 0; phase = 'stop'; }
      else { pos += vel * dt * 0.55; dist = pos; }
    }
  }
  update(); draw();
  requestAnimationFrame(loop);
}
function rampBotX(){ return 190; }
function start(){
  phase = 'ramp'; pos = 0; vel = 0; dist = 0;
  update();
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('hSl', v => { h = v; phase = 'idle'; pos = 0; dist = 0; vel = 0; update(); });
document.querySelectorAll('[data-s]').forEach(b => b.addEventListener('click', () => {
  surf = b.dataset.s; mu = +b.dataset.mu; phase = 'idle'; pos = 0; dist = 0; vel = 0;
  document.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('active', x === b));
  update();
}));
$('playBtn').addEventListener('click', start);
$('resetBtn').addEventListener('click', () => {
  surf = '木板'; mu = 0.10; h = 0.6; phase = 'idle'; pos = 0; dist = 0; vel = 0;
  $('hSl').value = 0.6;
  document.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('active', x.dataset.s === '木板'));
  update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='力是改变物体运动状态的原因，不是维持运动的原因；物体在不受力或受平衡力时保持静止或匀速直线运动（牛顿第一定律）。惯性是物体保持原来运动状态不变的性质。',
        howto='选水平面材料（毛巾/棉布/木板/理想光滑），调释放高度 h，点“释放小车”，比较小车滑行距离；再试“理想光滑”看小车会不会停。',
        conclusion='同一高度滑下时小车到达水平面的初速度相同；水平面越光滑、阻力越小，滑行距离越远；推理到阻力为零，小车将永远做匀速直线运动。',
        pitfall='惯性不是力，不能说“受到惯性作用”；牛顿第一定律是在实验基础上通过推理得出的，不能用实验直接验证；小车滑行距离还与初速度（释放高度）有关，比较时要控制变量。',
    ),
))
