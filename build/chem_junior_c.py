# -*- coding: utf-8 -*-
"""化学 · 初中（补）：空气与氧气、水的净化与电解、碳的氧化物、燃烧与灭火。"""

TOOLS = []

# ───────────────────────── 1. 空气组成与氧气含量测定实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/空气组成与氧气含量测定实验室.html',
    title='空气组成与氧气含量测定实验室',
    subject='化学', grade='初中', topic='空气与氧气', difficulty='低', priority='A', cognitive='分解',
    desc='红磷燃烧消耗氧气，水倒吸约 1/5 体积，认识空气的组成',
    sub='红磷在集气瓶里燃烧，冷却后打开弹簧夹，水会进入多少？',
    pedagogy='''V1 动态跃迁: 燃烧消耗氧气、冷却后水倒吸的过程动态呈现
// PEDAGOGY V2 表征桥接: 集气瓶液面、体积分数读数与空气成分条形图同步
// PEDAGOGY V3 分步揭示: 先看燃烧现象，再看水倒吸，最后给出空气组成
// PEDAGOGY V7 单一认知动作: 分解（把空气分成氧气与其他成分）
// PEDAGOGY V8 概念反馈: 揭示“O₂ 约占空气体积的 1/5”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">瓶内剩余气体</div><div class="stat-val" id="gasS" style="color:var(--blue)">空气</div></div>
    <div class="stat"><div class="stat-lbl">水上升体积分数</div><div class="stat-val" id="pctS" style="color:var(--teal)">0%</div></div>
    <div class="stat"><div class="stat-lbl">消耗的气体</div><div class="stat-val" id="useS">—</div></div>
    <div class="stat"><div class="stat-lbl">实验结论</div><div class="stat-val" id="ccS">待实验</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn teal" id="playBtn">▶ 点燃红磷</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, phase = 0, prog = 0, last = 0; // 0 待开始 1 燃烧 2 冷却倒吸 3 完成
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 集气瓶
  const bx = 80, by = 60, bw = 150, bh = 200;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
  // 瓶内水（从底部上升）
  const waterH = phase >= 2 ? bh * 0.2 * Math.min(1, prog) : 0;
  if(waterH > 0){ ctx.fillStyle = 'rgba(42,92,143,.25)'; ctx.fillRect(bx + 2, by + bh - waterH, bw - 4, waterH - 2); }
  // 1/5 刻度线
  const lineY = by + bh * 0.8;
  ctx.strokeStyle = C.amber; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(bx - 14, lineY); ctx.lineTo(bx + bw + 14, lineY); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.amber; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('1/5 刻度', bx + bw + 18, lineY + 4);
  // 红磷与火焰/白烟
  if(phase === 1 || phase === 2){
    const burn = phase === 1;
    ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(bx + bw / 2, by + bh - 18, 7, 0, Math.PI * 2); ctx.fill();
    if(burn){
      const fl = 0.6 + Math.sin(performance.now() / 90) * 0.25;
      ctx.fillStyle = 'rgba(255,170,60,.9)'; ctx.beginPath();
      ctx.ellipse(bx + bw / 2, by + bh - 32, 11, 18 * fl, 0, 0, Math.PI * 2); ctx.fill();
      for(let i = 0; i < 12; i++){
        const a = i * 1.9 + performance.now() / 700;
        ctx.fillStyle = 'rgba(255,255,255,.75)';
        ctx.beginPath(); ctx.arc(bx + bw / 2 + Math.cos(a) * (20 + i * 2), by + bh - 60 - (i * 9) % 70, 4, 0, Math.PI * 2); ctx.fill();
      }
    }
  }
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('集气瓶（红磷 + 空气）', bx + bw / 2, by + bh + 10);
  // 导管与烧杯
  const tx = bx + bw + 80, ty = by + bh - 40;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(bx + bw, by + 30); ctx.lineTo(tx - 40, by + 30); ctx.lineTo(tx - 40, ty); ctx.stroke();
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(tx - 50, ty - 50); ctx.lineTo(tx - 50, ty + 50); ctx.lineTo(tx + 50, ty + 50); ctx.lineTo(tx + 50, ty - 50); ctx.stroke();
  ctx.fillStyle = 'rgba(42,92,143,.2)'; ctx.fillRect(tx - 48, ty - 10, 96, 58);
  ctx.fillStyle = C.ink2; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('烧杯（水）', tx, ty + 60);
  // 右侧：空气成分条形图
  const rx = W * 0.62, ry = 70, rw = Math.min(240, W * 0.32);
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'bottom';
  ctx.fillText('空气的成分（体积分数）', rx, ry - 6);
  const comp = [['氮气 N₂', 78, C.blue], ['氧气 O₂', 21, C.teal], ['稀有气体', 0.94, C.amber], ['二氧化碳', 0.03, C.ink3]];
  let yy = ry + 10;
  comp.forEach(([name, v, col]) => {
    ctx.fillStyle = col; ctx.fillRect(rx, yy, Math.max(2, rw * v / 100), 14);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(name + '  ' + v + '%', rx + Math.max(4, rw * v / 100) + 8, yy + 7);
    yy += 30;
  });
  // 水上升标注
  if(phase >= 2){
    ctx.fillStyle = C.teal; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('水上升约 1/5 体积', rx, yy + 16);
  }
}
function update(){
  const pct = phase >= 2 ? Math.round(20 * Math.min(1, prog)) : 0;
  $('gasS').textContent = phase === 0 ? '空气' : phase === 1 ? '燃烧中…' : phase === 2 ? '冷却中…' : '主要为 N₂（约 4/5）';
  $('pctS').textContent = pct + '%';
  $('useS').textContent = phase === 0 ? '—' : '氧气 O₂';
  $('ccS').textContent = phase >= 3 ? 'O₂ 约占 1/5' : '待实验';
  $('playBtn').textContent = phase === 0 ? '▶ 点燃红磷' : phase === 1 ? '燃烧中…' : phase === 2 ? '冷却中…' : '↻ 再做一次';
  let fb;
  if(phase === 0) fb = '红磷在密闭集气瓶中燃烧，消耗瓶内的氧气，生成五氧化二磷固体（白烟）。点击“点燃红磷”开始。';
  else if(phase === 1) fb = '红磷燃烧发出黄光、放出热量、产生大量<b>白烟</b>（P₂O₅ 固体）：4P + 5O₂ --点燃--> 2P₂O₅，瓶内氧气被消耗。';
  else if(phase === 2) fb = '燃烧停止后瓶内压强减小，冷却后打开弹簧夹，烧杯中的水被压入集气瓶。';
  else fb = '水上升约占集气瓶容积的 <b>1/5</b>，说明空气中<b>氧气约占体积的 1/5（21%）</b>；剩余气体主要是氮气（约 4/5），氮气不燃烧也不支持燃烧。';
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(phase === 1){
    prog += dt / 2.2;
    if(prog >= 1){ phase = 2; prog = 0; }
    update();
  } else if(phase === 2){
    prog += dt / 2.0;
    if(prog >= 1){ prog = 1; phase = 3; update(); }
  }
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
$('playBtn').addEventListener('click', () => {
  if(phase === 3){ phase = 0; prog = 0; }
  else if(phase === 0){ phase = 1; prog = 0; }
  update();
});
$('resetBtn').addEventListener('click', () => { phase = 0; prog = 0; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/小学/百分数折扣模拟器.html', name='百分数折扣模拟器',
                  note='氧气约占空气体积的 21%，水的倒吸体积约占 1/5，都是百分数/分数关系'),
    explain=dict(
        principle='测定空气中氧气含量：红磷在密闭容器中燃烧消耗氧气生成固体 P₂O₅（4P+5O₂→2P₂O₅），瓶内气体减少、压强减小，冷却后水倒吸约 1/5 体积，说明 O₂ 约占空气体积的 1/5。空气按体积约为 N₂ 78%、O₂ 21%、稀有气体 0.94%、CO₂ 0.03%。',
        howto='点“点燃红磷”观察燃烧现象（黄光、放热、大量白烟），等燃烧结束后看水倒吸到 1/5 刻度，对照右侧空气成分条形图。',
        conclusion='消耗的气体是氧气，约占空气体积 1/5；剩余约 4/5 主要是氮气，氮气不能燃烧也不支持燃烧、难溶于水。',
        pitfall='红磷必须过量（把氧气耗尽）；装置不能漏气，否则水倒吸不足 1/5；不能用木炭/硫代替红磷（生成气体，压强不减）；测得体积分数偏小还可能是未冷却就打开弹簧夹。',
    ),
))

# ───────────────────────── 2. 氧气的实验室制取实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/氧气的实验室制取实验室.html',
    title='氧气的实验室制取实验室',
    subject='化学', grade='初中', topic='空气与氧气', difficulty='中', priority='A', cognitive='模拟',
    desc='选择过氧化氢或高锰酸钾制取氧气，比较反应条件、装置与收集方法',
    sub='过氧化氢加二氧化锰，常温就能冒泡；加热高锰酸钾又需要什么装置？',
    pedagogy='''V1 动态跃迁: 气泡产生、气体收集过程随反应进行动态变化
// PEDAGOGY V2 表征桥接: 装置、气泡、收集方法、方程式同步
// PEDAGOGY V5 操作先于符号: 先看反应条件与装置，再看化学方程式
// PEDAGOGY V7 单一认知动作: 模拟（制取装置与收集过程）
// PEDAGOGY V8 概念反馈: 揭示“过氧化氢需催化剂、高锰酸钾需加热，O₂ 可用排水法/向上排空气法收集”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">药品</div><div class="stat-val" id="drugS" style="color:var(--blue)">过氧化氢 + MnO₂</div></div>
    <div class="stat"><div class="stat-lbl">反应条件</div><div class="stat-val" id="condS">常温、催化剂</div></div>
    <div class="stat"><div class="stat-lbl">收集方法</div><div class="stat-val" id="colS">排水法</div></div>
    <div class="stat"><div class="stat-lbl">收集到的 O₂</div><div class="stat-val" id="volS" style="color:var(--teal)">0%</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">制取方法</span><span class="ctrl-val" id="mthV">过氧化氢法</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-m="h2o2">H₂O₂ + MnO₂</button>
        <button class="btn" data-m="kmno4">加热 KMnO₄</button>
      </div>
    </div>
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">收集方法</span><span class="ctrl-val" id="colV">排水法</span></div>
      <div class="btn-row" style="margin-top:2px">
        <button class="btn active" data-c="water">排水法</button>
        <button class="btn" data-c="air">向上排空气法</button>
      </div>
    </div>
  </div>
  <div class="btn-row">
    <button class="btn teal" id="playBtn">▶ 开始制取</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, mth = 'h2o2', col = 'water', prog = 0, running = false, last = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 发生装置
  const fx = 90, fy = 150;
  if(mth === 'h2o2'){
    // 锥形瓶
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx - 46, fy + 100); ctx.lineTo(fx + 46, fy + 100); ctx.lineTo(fx, fy); ctx.stroke();
    ctx.fillStyle = 'rgba(42,92,143,.18)'; ctx.beginPath(); ctx.moveTo(fx - 8, fy + 44); ctx.lineTo(fx - 42, fy + 96); ctx.lineTo(fx + 42, fy + 96); ctx.lineTo(fx + 8, fy + 44); ctx.closePath(); ctx.fill();
    // 液体与气泡
    if(running){
      for(let i = 0; i < 14; i++){
        const t = performance.now() / 400 + i;
        const bx = fx - 28 + (i * 13) % 56, by = fy + 92 - (t % 1) * 46;
        ctx.fillStyle = 'rgba(42,92,143,.55)'; ctx.beginPath(); ctx.arc(bx, by, 3 + (i % 3), 0, Math.PI * 2); ctx.fill();
      }
    }
    // 分液漏斗/长颈漏斗
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx, fy - 40); ctx.stroke();
    ctx.fillStyle = C.blueL; ctx.beginPath(); ctx.ellipse(fx, fy - 56, 22, 18, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('H₂O₂ 溶液', fx, fy - 80);
    ctx.fillText('锥形瓶 + MnO₂', fx, fy + 108);
  } else {
    // 试管略向下倾斜 + 酒精灯
    ctx.save(); ctx.translate(fx, fy + 60); ctx.rotate(-0.18);
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
    rr(ctx, -70, -16, 140, 32, 14); ctx.stroke();
    ctx.fillStyle = '#d9d4c8'; ctx.beginPath(); ctx.arc(-52, 0, 10, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    // 酒精灯火焰
    const fl = 0.7 + Math.sin(performance.now() / 100) * 0.2;
    ctx.fillStyle = 'rgba(255,170,60,.9)'; ctx.beginPath(); ctx.ellipse(fx - 56, fy + 118, 10, 20 * fl, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink3; rr(ctx, fx - 68, fy + 134, 24, 22, 4); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('试管 + 酒精灯加热', fx, fy + 166);
  }
  // 导管到收集装置
  const cx = W * 0.68;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(fx + 46, fy + 10); ctx.lineTo(cx - 70, fy + 10); ctx.lineTo(cx - 70, fy + 60); ctx.stroke();
  if(col === 'water'){
    // 水槽 + 倒置集气瓶
    const ty = fy + 90;
    ctx.fillStyle = 'rgba(42,92,143,.18)'; ctx.fillRect(cx - 90, ty, 180, 70);
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.strokeRect(cx - 90, ty, 180, 70);
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; rr(ctx, cx - 30, ty - 70, 60, 100, 4); ctx.stroke();
    // 瓶内水被气体排出
    const gasH = 96 * prog;
    ctx.fillStyle = 'rgba(15,110,86,.25)'; ctx.fillRect(cx - 28, ty - 68, 56, gasH);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('排水法收集（O₂ 不易溶于水）', cx, ty + 78);
  } else {
    // 向上排空气法：正放集气瓶，导管伸到瓶底
    const by = fy + 40;
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, cx - 34, by, 68, 110, 4); ctx.stroke();
    ctx.fillStyle = 'rgba(15,110,86,.25)'; ctx.fillRect(cx - 32, by + 108 - 106 * prog, 64, 106 * prog);
    ctx.strokeStyle = C.ink2; ctx.beginPath(); ctx.moveTo(cx - 70, fy + 60); ctx.lineTo(cx - 70, by + 100); ctx.lineTo(cx, by + 100); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('向上排空气法（O₂ 密度比空气大）', cx, by + 118);
  }
  // 验满
  if(prog >= 1){
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'top';
    ctx.fillText('带火星的木条放瓶口 → 复燃，已集满', 24, 24);
  }
}
function update(){
  const isH = mth === 'h2o2';
  $('drugS').textContent = isH ? '过氧化氢 + MnO₂' : '高锰酸钾 KMnO₄';
  $('condS').textContent = isH ? '常温、催化剂' : '加热';
  $('colS').textContent = col === 'water' ? '排水法' : '向上排空气法';
  $('volS').textContent = Math.round(prog * 100) + '%';
  $('mthV').textContent = isH ? '过氧化氢法' : '高锰酸钾法';
  $('colV').textContent = col === 'water' ? '排水法' : '向上排空气法';
  $('playBtn').textContent = running ? '⏸ 暂停' : '▶ 开始制取';
  let eq = isH ? '2H₂O₂ --MnO₂--> 2H₂O + O₂↑（常温，MnO₂ 作催化剂）' : '2KMnO₄ --△--> K₂MnO₄ + MnO₂ + O₂↑（需要加热）';
  $('fb').innerHTML = '制取氧气：<b>' + eq + '</b>。氧气不易溶于水且密度比空气大，可用<b>排水法</b>或<b>向上排空气法</b>收集；验满方法：把带火星的木条放在集气瓶口，若复燃则已集满。' +
    (isH ? ' 过氧化氢法不需要加热，操作简便、节能。' : ' 高锰酸钾法需要加热，试管口要略向下倾斜并塞一团棉花，防止粉末进入导管。');
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(running){ prog = Math.min(1, prog + dt * 0.25); if(prog >= 1) running = false; update(); }
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
document.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => {
  mth = b.dataset.m; prog = 0; running = false;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
document.querySelectorAll('[data-c]').forEach(b => b.addEventListener('click', () => {
  col = b.dataset.c; prog = 0; running = false;
  document.querySelectorAll('[data-c]').forEach(x => x.classList.toggle('active', x === b)); update();
}));
$('playBtn').addEventListener('click', () => { if(prog >= 1) prog = 0; running = !running; update(); });
$('resetBtn').addEventListener('click', () => {
  mth = 'h2o2'; col = 'water'; prog = 0; running = false;
  document.querySelectorAll('[data-m]').forEach(x => x.classList.toggle('active', x.dataset.m === 'h2o2'));
  document.querySelectorAll('[data-c]').forEach(x => x.classList.toggle('active', x.dataset.c === 'water'));
  update();
});
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='实验室制取氧气：①过氧化氢在二氧化锰催化下常温分解 2H₂O₂→2H₂O+O₂↑；②加热高锰酸钾 2KMnO₄→K₂MnO₄+MnO₂+O₂↑。氧气不易溶于水、密度比空气大，可用排水法或向上排空气法收集。',
        howto='选制取方法（H₂O₂+MnO₂ 或加热 KMnO₄）与收集方法（排水法/向上排空气法），点“开始制取”，观察气泡、集气瓶内气体与验满提示。',
        conclusion='过氧化氢法常温即可、操作简便；高锰酸钾法需要加热；O₂ 可用排水法（不易溶于水）或向上排空气法（密度比空气大）收集；验满用带火星木条放瓶口看是否复燃。',
        pitfall='排水法收集时导管只需伸到集气瓶口，向上排空气法导管要伸到瓶底；加热高锰酸钾试管口略向下倾斜、塞棉花；过氧化氢法中 MnO₂ 是催化剂，反应前后质量和化学性质不变；不能写“MnO₂ 是反应物”。',
    ),
))

# ───────────────────────── 3. 电解水与水的净化实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/电解水与水的净化实验室.html',
    title='电解水与水的净化实验室',
    subject='化学', grade='初中', topic='自然界的水', difficulty='中', priority='A', cognitive='分解',
    desc='通电分解水，观察正负极气体体积比 2:1，认识水的组成',
    sub='通电后两个电极都冒气泡，为什么负极的气体体积是正极的两倍？',
    pedagogy='''V1 动态跃迁: 通电后两极气泡与气体体积连续增长
// PEDAGOGY V2 表征桥接: 两极气体体积、比例读数与化学方程式同步
// PEDAGOGY V6 动作-数学一致: 通电时间越长，气体体积按 2:1 成比例增加
// PEDAGOGY V7 单一认知动作: 分解（水分解为氢气与氧气）
// PEDAGOGY V8 概念反馈: 揭示“正氧负氢，体积比 1:2；水由氢、氧元素组成”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">通电时间</div><div class="stat-val" id="tS" style="color:var(--blue)">0.0 s</div></div>
    <div class="stat"><div class="stat-lbl">负极（H₂）体积</div><div class="stat-val" id="hS" style="color:var(--teal)">0.0 mL</div></div>
    <div class="stat"><div class="stat-lbl">正极（O₂）体积</div><div class="stat-val" id="oS" style="color:var(--amber)">0.0 mL</div></div>
    <div class="stat"><div class="stat-lbl">体积比 V(H₂):V(O₂)</div><div class="stat-val" id="rS">—</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="controls">
    <div class="ctrl"><div class="ctrl-head"><span class="ctrl-lbl">电解时间</span><span class="ctrl-val" id="tV">0.0 s</span></div><input type="range" id="tSl" min="0" max="20" step="0.5" value="0"></div>
    <div class="ctrl" style="justify-content:flex-end"><div class="btn-row"><button class="btn teal" id="playBtn">▶ 通电</button><button class="btn" id="resetBtn">↺ 重置</button></div></div>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 360;
let ctx, t = 0, playing = false, last = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 霍夫曼电解器：两根竖直管 + 中间漏斗
  const cx = W / 2, topY = 46, botY = 300, tubeH = 200, tubeW = 56;
  const leftX = cx - 120, rightX = cx + 120;
  // 连通底座
  ctx.fillStyle = 'rgba(42,92,143,.16)'; rr(ctx, leftX - 20, botY - 34, rightX - leftX + 40, 34, 8); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, leftX - 20, botY - 34, rightX - leftX + 40, 34, 8); ctx.stroke();
  // 中间漏斗
  ctx.fillStyle = 'rgba(42,92,143,.12)'; ctx.beginPath(); ctx.moveTo(cx - 26, topY + 20); ctx.lineTo(cx + 26, topY + 20); ctx.lineTo(cx + 8, botY - 34); ctx.lineTo(cx - 8, botY - 34); ctx.closePath(); ctx.fill(); ctx.stroke();
  // 两根管
  function tube(x, gasH, color, label, gasName){
    ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; rr(ctx, x - tubeW / 2, topY, tubeW, tubeH, 6); ctx.stroke();
    // 管内水（下部）
    ctx.fillStyle = 'rgba(42,92,143,.18)'; ctx.fillRect(x - tubeW / 2 + 2, topY + gasH, tubeW - 4, tubeH - gasH - 2);
    // 气体（上部）
    ctx.fillStyle = color; ctx.globalAlpha = .35; ctx.fillRect(x - tubeW / 2 + 2, topY + 2, tubeW - 4, Math.max(0, gasH - 2)); ctx.globalAlpha = 1;
    // 刻度
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.fillStyle = C.ink3; ctx.font = "9px 'JetBrains Mono',monospace"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    for(let q = 0; q <= 4; q++){
      const yy = topY + tubeH * q / 4;
      ctx.beginPath(); ctx.moveTo(x + tubeW / 2 - 8, yy); ctx.lineTo(x + tubeW / 2, yy); ctx.stroke();
    }
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText(label, x, topY + tubeH + 14);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
    ctx.fillText(gasName, x, topY + tubeH + 34);
  }
  const hGas = Math.min(tubeH - 20, t * 5.5);
  const oGas = hGas / 2;
  tube(leftX, hGas, C.teal, '负极（−）', '氢气 H₂');
  tube(rightX, oGas, C.amber, '正极（+）', '氧气 O₂');
  // 电极
  ctx.fillStyle = C.ink3; ctx.fillRect(leftX - 3, botY - 60, 6, 30); ctx.fillRect(rightX - 3, botY - 60, 6, 30);
  // 气泡动画
  if(playing || t > 0){
    const now = performance.now() / 300;
    for(let i = 0; i < 10; i++){
      const ph = (now + i * 0.37) % 1;
      const ly = botY - 30 - ph * hGas, oy = botY - 30 - ph * oGas;
      ctx.fillStyle = 'rgba(15,110,86,.7)'; ctx.beginPath(); ctx.arc(leftX - 10 + (i % 3) * 10, ly, 2.5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = 'rgba(133,79,11,.7)'; ctx.beginPath(); ctx.arc(rightX - 10 + (i % 3) * 10, oy, 2.5, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 顶部标题
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('电解水装置（水中加少量 Na₂SO₄ 增强导电性）', cx, 16);
  // 方程式
  ctx.fillStyle = C.blue; ctx.font = "bold 13px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('2H₂O --通电--> 2H₂↑ + O₂↑', cx, H - 20);
}
function update(){
  const vH = t * 5.5, vO = vH / 2;
  $('tS').textContent = t.toFixed(1) + ' s';
  $('hS').textContent = vH.toFixed(1) + ' mL';
  $('oS').textContent = vO.toFixed(1) + ' mL';
  $('rS').textContent = t > 0 ? '2 : 1' : '—';
  $('tV').textContent = t.toFixed(1) + ' s';
  $('playBtn').textContent = playing ? '⏸ 暂停' : '▶ 通电';
  $('fb').innerHTML = '电解水：<b>2H₂O --通电--> 2H₂↑ + O₂↑</b>。与电源负极相连的试管产生 <b>H₂</b>，正极产生 <b>O₂</b>，体积比 <b>V(H₂):V(O₂) ≈ 2:1</b>（口诀“正氧负氢，氢二氧一”）。' +
    ' 氢气在负极燃烧产生淡蓝色火焰，氧气能使带火星木条复燃；该实验证明<b>水由氢、氧两种元素组成</b>。';
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(playing){ t = Math.min(20, t + dt * 2); if(t >= 20) playing = false; $('tSl').value = t; update(); }
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
bind('tSl', v => { t = v; playing = false; update(); });
$('playBtn').addEventListener('click', () => { if(t >= 20) t = 0; playing = !playing; update(); });
$('resetBtn').addEventListener('click', () => { t = 0; playing = false; $('tSl').value = 0; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/小学/分数条比较器.html', name='分数条比较器',
                  note='H₂ 与 O₂ 体积比 2:1，用分数条看“部分与整体”的比例关系'),
    explain=dict(
        principle='电解水：2H₂O --通电--> 2H₂↑ + O₂↑。负极产生氢气、正极产生氧气，体积比 V(H₂):V(O₂)=2:1（质量比 1:8）。实验证明水由氢、氧两种元素组成。',
        howto='点“通电”或拖动电解时间滑杆，观察两极气泡、管内气体体积与 2:1 的体积比读数；也可手动拖到不同时间看比例是否保持。',
        conclusion='正氧负氢、氢二氧一：负极气体体积是正极的 2 倍；O₂ 能使带火星木条复燃，H₂ 能燃烧产生淡蓝色火焰；水分解说明水不是一种元素，而是由氢、氧元素组成的化合物。',
        pitfall='水中加少量 Na₂SO₄ 或 NaOH 是为了增强导电性，不是改变生成物；电解水是化学变化（分子改变），而水的蒸发/蒸馏是物理变化；氧气体积偏小可能是因为氧气微溶于水或电极被氧化消耗。',
    ),
))

# ───────────────────────── 4. 碳和碳的氧化物实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/碳和碳的氧化物实验室.html',
    title='碳和碳的氧化物实验室',
    subject='化学', grade='初中', topic='碳和碳的氧化物', difficulty='中', priority='A', cognitive='模拟',
    desc='大理石与稀盐酸反应制取二氧化碳，并通入澄清石灰水检验',
    sub='大理石滴加稀盐酸冒出的气体，通入澄清石灰水会变成什么样？',
    pedagogy='''V1 动态跃迁: 反应产生气泡、石灰水变浑浊的过程动态呈现
// PEDAGOGY V2 表征桥接: 装置现象、离子/化学方程式与检验结论同步
// PEDAGOGY V3 分步揭示: 先看反应冒泡，再通入石灰水，最后给方程式
// PEDAGOGY V7 单一认知动作: 模拟（CO₂ 的制取与检验）
// PEDAGOGY V8 概念反馈: 揭示“CO₂ 使澄清石灰水变浑浊，可用于检验 CO₂”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">反应物</div><div class="stat-val" id="rS" style="color:var(--blue)">大理石 + 稀盐酸</div></div>
    <div class="stat"><div class="stat-lbl">发生装置现象</div><div class="stat-val" id="pS">待反应</div></div>
    <div class="stat"><div class="stat-lbl">澄清石灰水</div><div class="stat-val" id="lS" style="color:var(--teal)">澄清</div></div>
    <div class="stat"><div class="stat-lbl">结论</div><div class="stat-val" id="cS">—</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn teal" id="playBtn">▶ 滴加稀盐酸</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 340;
let ctx, phase = 0, prog = 0, last = 0; // 0 待开始 1 反应产气 2 通入石灰水
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  // 发生装置：锥形瓶 + 长颈漏斗 + 导管
  const fx = 130, fy = 130;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx - 56, fy + 120); ctx.lineTo(fx + 56, fy + 120); ctx.lineTo(fx, fy); ctx.stroke();
  // 大理石
  if(phase >= 1){
    for(let i = 0; i < 8; i++){
      ctx.fillStyle = '#c9c4b6'; ctx.beginPath(); ctx.arc(fx - 34 + i * 10, fy + 108 - (i % 3) * 6, 6, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 稀盐酸
  ctx.fillStyle = 'rgba(42,92,143,.16)'; ctx.beginPath(); ctx.moveTo(fx - 12, fy + 50); ctx.lineTo(fx - 50, fy + 114); ctx.lineTo(fx + 50, fy + 114); ctx.lineTo(fx + 12, fy + 50); ctx.closePath(); ctx.fill();
  // 长颈漏斗
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(fx, fy - 50); ctx.stroke();
  ctx.fillStyle = C.blueL; ctx.beginPath(); ctx.ellipse(fx, fy - 66, 22, 16, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('稀盐酸', fx, fy - 90);
  ctx.fillText('锥形瓶（大理石 CaCO₃）', fx, fy + 128);
  // 气泡
  if(phase === 1){
    const now = performance.now() / 300;
    for(let i = 0; i < 16; i++){
      const ph = (now + i * 0.31) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.55)'; ctx.beginPath(); ctx.arc(fx - 34 + (i * 17) % 68, fy + 108 - ph * 50, 2 + (i % 3), 0, Math.PI * 2); ctx.fill();
    }
  }
  // 导管到石灰水试管
  const tx = W * 0.68, ty = 120;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(fx + 10, fy); ctx.lineTo(fx + 10, fy - 30); ctx.lineTo(tx, fy - 30); ctx.lineTo(tx, ty + 96); ctx.stroke();
  // 试管 + 澄清石灰水
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink3; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(tx - 34, ty - 40); ctx.lineTo(tx - 34, ty + 110); ctx.quadraticCurveTo(tx - 34, ty + 124, tx - 20, ty + 124); ctx.lineTo(tx + 20, ty + 124); ctx.quadraticCurveTo(tx + 34, ty + 124, tx + 34, ty + 110); ctx.lineTo(tx + 34, ty - 40); ctx.stroke();
  const turb = phase === 2 ? Math.min(1, prog) : 0;
  ctx.fillStyle = 'rgba(255,255,255,1)'; ctx.fillRect(tx - 31, ty + 20, 62, 92);
  ctx.fillStyle = 'rgba(15,110,86,' + (0.1 + turb * 0.35) + ')'; ctx.fillRect(tx - 31, ty + 20, 62, 92);
  if(turb > 0.15){
    for(let i = 0; i < 26; i++){
      ctx.fillStyle = 'rgba(255,255,255,' + (0.5 + turb * 0.4) + ')';
      ctx.beginPath(); ctx.arc(tx - 26 + (i * 13) % 52, ty + 30 + (i * 23) % 78, 2.5, 0, Math.PI * 2); ctx.fill();
    }
  }
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('澄清石灰水 Ca(OH)₂', tx, ty + 132);
  // 气泡通入
  if(phase === 2 && prog < 0.9){
    const now = performance.now() / 350;
    for(let i = 0; i < 6; i++){
      const ph = (now + i * 0.5) % 1;
      ctx.fillStyle = 'rgba(42,92,143,.5)'; ctx.beginPath(); ctx.arc(tx + Math.sin(ph * 6) * 8, ty + 96 - ph * 70, 3, 0, Math.PI * 2); ctx.fill();
    }
  }
  // 方程式
  ctx.fillStyle = C.blue; ctx.font = "12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  ctx.fillText('CaCO₃ + 2HCl = CaCl₂ + H₂O + CO₂↑', fx, H - 38);
  ctx.fillText('CO₂ + Ca(OH)₂ = CaCO₃↓ + H₂O', tx, H - 38);
}
function update(){
  $('pS').textContent = phase === 0 ? '待反应' : phase === 1 ? '固体溶解、大量气泡' : '持续产生气泡';
  $('lS').textContent = phase === 0 ? '澄清' : phase === 1 ? '澄清' : prog > 0.3 ? '变浑浊' : '通入中…';
  $('cS').textContent = phase === 2 && prog > 0.5 ? '该气体是 CO₂' : '—';
  $('playBtn').textContent = phase === 0 ? '▶ 滴加稀盐酸' : phase === 1 ? '继续通入石灰水 →' : '↻ 再做一次';
  let fb;
  if(phase === 0) fb = '大理石（主要成分 CaCO₃）与稀盐酸反应，产生能使澄清石灰水变浑浊的气体。点击“滴加稀盐酸”开始。';
  else if(phase === 1) fb = '锥形瓶内固体表面产生大量<b>气泡</b>：<b>CaCO₃ + 2HCl = CaCl₂ + H₂O + CO₂↑</b>。收集的气体通入澄清石灰水检验。';
  else fb = '澄清石灰水<b>变浑浊</b>（生成白色 CaCO₃ 沉淀）：<b>CO₂ + Ca(OH)₂ = CaCO₃↓ + H₂O</b>，说明该气体是 <b>CO₂</b>。CO₂ 密度比空气大、能溶于水，收集时用向上排空气法；实验室制 CO₂ 不用稀硫酸（生成微溶 CaSO₄ 覆盖大理石）也不用浓盐酸（挥发 HCl 气体）。';
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(phase === 1){ prog += dt / 1.5; if(prog >= 1){ phase = 2; prog = 0; update(); } }
  else if(phase === 2){ prog = Math.min(1, prog + dt / 2); if(prog >= 1) update(); }
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
$('playBtn').addEventListener('click', () => {
  if(phase === 0){ phase = 1; prog = 0; }
  else if(phase === 1){ phase = 2; prog = 0; }
  else { phase = 0; prog = 0; }
  update();
});
$('resetBtn').addEventListener('click', () => { phase = 0; prog = 0; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    explain=dict(
        principle='实验室制取 CO₂：大理石/石灰石（CaCO₃）与稀盐酸反应 CaCO₃+2HCl=CaCl₂+H₂O+CO₂↑；检验 CO₂：通入澄清石灰水，变浑浊 CO₂+Ca(OH)₂=CaCO₃↓+H₂O。',
        howto='点“滴加稀盐酸”看锥形瓶内气泡，再点“继续通入石灰水”看澄清石灰水变浑浊，注意两支试管的颜色与沉淀变化。',
        conclusion='CO₂ 能使澄清石灰水变浑浊，这是检验 CO₂ 的方法；CO₂ 密度比空气大、能溶于水，用向上排空气法收集；验满用燃着的木条放瓶口看是否熄灭。',
        pitfall='制 CO₂ 不用稀硫酸（生成微溶 CaSO₄ 覆盖大理石表面阻止反应）也不用浓盐酸（挥发 HCl 使气体不纯）；检验 CO₂ 用澄清石灰水，验满用燃着木条；CO 有毒、难溶于水，CO 还原 CuO 的实验尾气要处理（点燃或收集）。',
    ),
))

# ───────────────────────── 5. 燃烧与灭火实验室 ─────────────────────────
TOOLS.append(dict(
    path='化学/初中/燃烧与灭火实验室.html',
    title='燃烧与灭火实验室',
    subject='化学', grade='初中', topic='燃烧与灭火', difficulty='低', priority='A', cognitive='模拟',
    desc='点燃蜡烛并逐一移除燃烧条件，观察火焰熄灭，理解燃烧三条件与灭火原理',
    sub='燃烧需要同时满足哪三个条件？拿走其中一个，火会怎样？',
    pedagogy='''V1 动态跃迁: 移除任一燃烧条件，火焰立即熄灭
// PEDAGOGY V2 表征桥接: 蜡烛火焰、条件状态灯与反馈文字同步
// PEDAGOGY V4 信号聚焦: 青绿=条件满足，灰=不满足，红=已熄灭
// PEDAGOGY V7 单一认知动作: 模拟（燃烧与灭火条件）
// PEDAGOGY V8 概念反馈: 揭示“燃烧需三条件同时满足，灭火只需破坏其一”''',
    body=r'''
  <div class="stat-row">
    <div class="stat"><div class="stat-lbl">可燃物（蜡烛）</div><div class="stat-val" id="c1" style="color:var(--teal)">有</div></div>
    <div class="stat"><div class="stat-lbl">氧气（空气）</div><div class="stat-val" id="c2" style="color:var(--teal)">有</div></div>
    <div class="stat"><div class="stat-lbl">温度达到着火点</div><div class="stat-val" id="c3" style="color:var(--teal)">是</div></div>
    <div class="stat"><div class="stat-lbl">燃烧状态</div><div class="stat-val" id="st" style="color:var(--teal)">燃烧中</div></div>
  </div>
  <canvas id="cvs"></canvas>
  <div class="btn-row">
    <button class="btn" id="bO2">罩上烧杯（隔绝氧气）</button>
    <button class="btn" id="bT">喷水降温</button>
    <button class="btn" id="bFuel">移走蜡烛（清除可燃物）</button>
    <button class="btn" id="resetBtn">↺ 重置</button>
  </div>
  <div class="fb" id="fb"></div>''',
    script=r'''
const cvs = $('cvs'), H = 320;
let ctx, fuel = true, o2 = true, hot = true, smoke = 0, last = 0;
function burning(){ return fuel && o2 && hot; }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const cx = W / 2, baseY = 240;
  // 桌面
  ctx.fillStyle = '#efece4'; ctx.fillRect(60, baseY, W - 120, 14);
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(60, baseY); ctx.lineTo(W - 60, baseY); ctx.stroke();
  // 蜡烛
  if(fuel){
    ctx.fillStyle = C.amberL; ctx.strokeStyle = C.amber; ctx.lineWidth = 2;
    rr(ctx, cx - 18, baseY - 96, 36, 96, 4); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, baseY - 96); ctx.lineTo(cx, baseY - 110); ctx.stroke();
    if(burning()){
      const fl = 0.75 + Math.sin(performance.now() / 100) * 0.22;
      const grd = ctx.createRadialGradient(cx, baseY - 128, 3, cx, baseY - 128, 60);
      grd.addColorStop(0, 'rgba(255,200,80,.55)'); grd.addColorStop(1, 'rgba(255,200,80,0)');
      ctx.fillStyle = grd; ctx.beginPath(); ctx.arc(cx, baseY - 128, 60, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.ellipse(cx, baseY - 130, 11, 24 * fl, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff3c4'; ctx.beginPath(); ctx.ellipse(cx, baseY - 124, 5, 12 * fl, 0, 0, Math.PI * 2); ctx.fill();
    } else if(smoke > 0){
      for(let i = 0; i < 5; i++){
        const ph = (performance.now() / 900 + i * 0.2) % 1;
        ctx.fillStyle = 'rgba(150,150,150,' + (0.35 * (1 - ph)) + ')';
        ctx.beginPath(); ctx.arc(cx + Math.sin(ph * 5 + i) * 12, baseY - 110 - ph * 80, 6 + ph * 10, 0, Math.PI * 2); ctx.fill();
      }
    }
  }
  // 烧杯（隔绝氧气时罩上）
  if(!o2 && fuel){
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.globalAlpha = .7;
    ctx.beginPath(); ctx.moveTo(cx - 58, baseY - 160); ctx.lineTo(cx - 58, baseY - 4); ctx.lineTo(cx + 58, baseY - 4); ctx.lineTo(cx + 58, baseY - 160); ctx.stroke();
    ctx.globalAlpha = 1;
    ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('罩上烧杯：隔绝氧气', cx, baseY - 184);
  }
  // 喷水（降温）
  if(!hot && fuel){
    ctx.strokeStyle = C.teal; ctx.lineWidth = 2;
    for(let i = 0; i < 7; i++){
      const sx = cx - 46 + i * 14, sy = 70 + (i % 3) * 12;
      ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx - 2, sy + 34); ctx.stroke();
      ctx.fillStyle = 'rgba(42,92,143,.5)'; ctx.beginPath(); ctx.arc(sx - 2, sy + 38, 3, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('喷水：温度降到着火点以下', cx, 40);
  }
  if(!fuel){
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    ctx.fillText('蜡烛已被移走（清除可燃物）', cx, baseY - 40);
  }
  // 状态
  ctx.fillStyle = burning() ? C.teal : C.red; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(burning() ? '燃烧中' : '已熄灭', cx, 40);
}
function update(){
  const on = burning();
  $('c1').textContent = fuel ? '有' : '无'; $('c1').style.color = fuel ? 'var(--teal)' : 'var(--red)';
  $('c2').textContent = o2 ? '有' : '无'; $('c2').style.color = o2 ? 'var(--teal)' : 'var(--red)';
  $('c3').textContent = hot ? '是' : '否'; $('c3').style.color = hot ? 'var(--teal)' : 'var(--red)';
  $('st').textContent = on ? '燃烧中' : '已熄灭';
  $('st').style.color = on ? 'var(--teal)' : 'var(--red)';
  $('bO2').textContent = o2 ? '罩上烧杯（隔绝氧气）' : '拿开烧杯（恢复氧气）';
  $('bT').textContent = hot ? '喷水降温' : '重新加热（达到着火点）';
  $('bFuel').textContent = fuel ? '移走蜡烛（清除可燃物）' : '放回蜡烛（恢复可燃物）';
  let fb;
  if(on) fb = '燃烧的三个条件<b>同时满足</b>：可燃物、氧气（或空气）、温度达到着火点，所以蜡烛正在燃烧。';
  else {
    const reasons = [];
    if(!fuel) reasons.push('清除了<b>可燃物</b>');
    if(!o2) reasons.push('<b>隔绝了氧气</b>（罩上烧杯）');
    if(!hot) reasons.push('把温度<b>降到着火点以下</b>（喷水）');
    fb = '火焰熄灭，因为' + reasons.join('、') + '。燃烧需要三个条件同时满足，<b>灭火只需破坏其中一个条件</b>：清除可燃物、隔绝氧气、降温到着火点以下。';
  }
  $('fb').innerHTML = fb;
}
function loop(ts){
  const dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
  if(!burning()) smoke = Math.min(1, smoke + dt * 2); else smoke = 0;
  draw();
  requestAnimationFrame(loop);
}
function init(){ ctx = fitCanvas(cvs, H); draw(); update(); requestAnimationFrame(loop); }
$('bO2').addEventListener('click', () => { o2 = !o2; update(); });
$('bT').addEventListener('click', () => { hot = !hot; update(); });
$('bFuel').addEventListener('click', () => { fuel = !fuel; update(); });
$('resetBtn').addEventListener('click', () => { fuel = true; o2 = true; hot = true; update(); });
window.addEventListener('resize', () => { ctx = fitCanvas(cvs, H); draw(); });
init();''',
    mathlink=dict(href='../../数学/高中/充分必要条件判断器.html', name='充分必要条件判断器',
                  note='“可燃物、氧气、温度达着火点”同时满足才能燃烧：三个条件都是燃烧的必要条件'),
    explain=dict(
        principle='燃烧需要同时满足三个条件：①有可燃物；②有氧气（或空气）；③温度达到可燃物的着火点。灭火只需破坏其中一个条件：清除或隔离可燃物、隔绝氧气、降低温度到着火点以下。',
        howto='分别点“罩上烧杯”“喷水降温”“移走蜡烛”，观察火焰是否熄灭与三个条件状态灯的变化；再点一次恢复条件看火焰重新燃烧。',
        conclusion='三个条件缺一不可；任意破坏一个条件火焰就熄灭。例如用灯帽盖灭酒精灯是隔绝氧气，用水灭火是降温，森林火灾开辟隔离带是清除可燃物。',
        pitfall='着火点是物质本身的性质，一般不能改变，“降低着火点”的说法错误（只能降温到着火点以下）；CO₂ 灭火器既隔绝氧气又降温；油锅着火不能用水浇（油比水轻会浮在水面继续燃烧），应盖锅盖。',
    ),
))
