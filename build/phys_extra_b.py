# -*- coding: utf-8 -*-
"""物理 · 补齐（二）：高中必修一第一、三章；必修三第十、十一、十三章。"""
import mini

TOOLS = []

# ───────────────────────── 1. 运动的描述实验室（必修一 第一章 运动的描述）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/运动的描述实验室.html',
    title='运动的描述实验室', subject='物理', grade='高中', topic='运动的描述',
    difficulty='低', priority='A', cognitive='分解',
    desc='拖动时间滑杆，同步观察质点的位置、位移、瞬时速度与 v-t 图像，理解“位置—位移—速度—加速度”的关系',
    sub='速度是位置对时间的变化率，那加速度又是什么的变化率？',
    stats=[('a', '时间 t', '—'), ('b', '位置 x', '—'), ('c', '位移 Δx', '—'), ('d', '速度 v', '—'), ('e', '加速度 a', '—')],
    controls=[('buttons', 'kind', '运动类型', [('u', '匀速 v = 4 m/s'), ('acc', '匀加速 v₀ = 0, a = 2 m/s²'), ('dec', '匀减速 v₀ = 12 m/s, a = −2 m/s²')], 'u', 'grid-column:1/-1'),
              ('range', 't', '时间 t', 0, 6, 0.1, 3, ' s')],
    canvas_h=360,
    script=r'''
const K = {u:{v0:4, a:0, xmax:24, vmin:0, vmax:16}, acc:{v0:0, a:2, xmax:36, vmin:0, vmax:16}, dec:{v0:12, a:-2, xmax:36, vmin:-4, vmax:16}};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const k = K[S.kind], t = S.t, x = k.v0 * t + 0.5 * k.a * t * t, v = k.v0 + k.a * t;
  setStat('a', t.toFixed(1) + ' s'); setStat('b', x.toFixed(1) + ' m'); setStat('c', x.toFixed(1) + ' m（从原点出发）');
  setStat('d', v.toFixed(1) + ' m/s', v < 0 ? C.red : C.blue); setStat('e', k.a.toFixed(1) + ' m/s²');
  // 上：运动示意（位置轴）
  const ax = 40, aw = W - 80, ay = 72;
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('位置轴（x / m）', ax, 28);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax + aw, ay); ctx.stroke();
  arrow(ctx, ax + aw, ay, ax + aw + 8, ay, C.ink2, 2, 7);
  for(let i = 0; i <= 6; i++){
    const px = ax + aw * i / 6;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(px, ay - 4); ctx.lineTo(px, ay + 4); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText((i * k.xmax / 6).toFixed(0), px, ay + 16);
  }
  const px = ax + aw * Math.max(0, Math.min(x, k.xmax)) / k.xmax;
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 1.6; rr(ctx, px - 16, ay - 30, 32, 20, 5); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.blueD; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('质点', px, ay - 20);
  // 位移箭头
  if(x > 0.2) arrow(ctx, ax, ay - 46, px, ay - 46, C.teal, 2, 7);
  ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('位移 Δx = ' + x.toFixed(1) + ' m', Math.min(px + 8, W - 150), ay - 54);
  // 下：v-t 图
  const gx = 52, gy = 150, gw = W - 100, gh = 150, vmax = 16, vmin = -4;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh); ctx.stroke();
  const ty = y => gy + gh * (vmax - y) / (vmax - vmin);
  const tx = tt => gx + gw * tt / 6;
  // 网格与刻度
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3;
  for(let tt = 0; tt <= 6; tt++){
    ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(tx(tt), gy); ctx.lineTo(tx(tt), gy + gh); ctx.stroke();
    ctx.textAlign = 'center'; ctx.fillText(tt + 's', tx(tt), gy + gh + 14);
  }
  [0, 4, 8, 12, 16].forEach(y => { ctx.textAlign = 'right'; ctx.fillText(y + '', gx - 6, ty(y)); ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(gx, ty(y)); ctx.lineTo(gx + gw, ty(y)); ctx.stroke(); });
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('v-t 图像：图线斜率 = 加速度，图线与 t 轴围成的面积 = 位移', gx, 130);
  // v-t 直线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath();
  ctx.moveTo(tx(0), ty(k.v0)); ctx.lineTo(tx(6), ty(k.v0 + k.a * 6)); ctx.stroke();
  // 当前点
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(tx(t), ty(v), 5, 0, Math.PI * 2); ctx.fill();
  ctx.setLineDash([4, 4]); ctx.strokeStyle = C.blue; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(tx(t), ty(v)); ctx.lineTo(tx(t), gy + gh); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(tx(t), ty(v)); ctx.lineTo(gx, ty(v)); ctx.stroke(); ctx.setLineDash([]);
  // 面积提示
  ctx.fillStyle = 'rgba(15,110,86,.12)'; ctx.beginPath(); ctx.moveTo(tx(0), gy + gh); ctx.lineTo(tx(0), ty(k.v0)); ctx.lineTo(tx(t), ty(v)); ctx.lineTo(tx(t), gy + gh); ctx.closePath(); ctx.fill();
  $('fb').textContent = 't = ' + t.toFixed(1) + ' s 时：x = ' + x.toFixed(1) + ' m，v = ' + v.toFixed(1) + ' m/s，a = ' + k.a.toFixed(1) + ' m/s²；v-t 图线斜率恒为 ' + k.a.toFixed(1) + ' m/s²。';
}
''',
    explain=dict(
        principle='质点是用有质量的点代替物体的理想模型；位移 Δx = x − x₀ 是由初位置指向末位置的有向线段，是矢量；速度 v = Δx/Δt 描述位置变化快慢，加速度 a = Δv/Δt 描述速度变化快慢。匀变速直线运动满足 v = v₀ + at、x = v₀t + ½at²，其 v-t 图像是一条直线，斜率表示加速度，图线与 t 轴围成的面积表示位移。',
        howto='先选择匀速、匀加速或匀减速，再拖动时间滑杆：看上方质点位置与位移箭头，同时看下方 v-t 图上动点、投影线与阴影面积的变化。',
        conclusion='位移只与初末位置有关，路程与路径有关；v-t 图线的斜率等于加速度，面积等于位移；加速度大不代表速度大，速度变化快慢看加速度。',
        pitfall='位移是矢量，有方向（负号表示与正方向相反），路程是标量；v = 0 时加速度不一定为 0（如竖直上抛最高点）；a 为负不一定减速（要与 v 同号异号判断）。x-t 图像的斜率才是速度，不要与 v-t 图像混淆。',
    ),
))

# ───────────────────────── 2. 相互作用与受力分析实验室（必修一 第三章 相互作用——力）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/相互作用与受力分析实验室.html',
    title='相互作用与受力分析实验室', subject='物理', grade='高中', topic='相互作用——力',
    difficulty='中', priority='A', cognitive='分解',
    desc='切换斜面、水平拉动、悬挂、叠放四种情景，调节倾角、摩擦因数与拉力，看受力箭头与平衡/滑动判断',
    sub='斜面上的物块什么时候会滑？静摩擦力和滑动摩擦力怎么区分？',
    stats=[('a', '重力 G', '20 N'), ('b', '支持力 / 拉力 N', '—'), ('c', '摩擦力 f', '—'), ('d', '运动状态', '—')],
    controls=[('buttons', 'scene', '情景', [('incline', '斜面'), ('pull', '水平拉动'), ('hang', '细绳悬挂'), ('stack', '叠放')], 'incline', 'grid-column:1/-1'),
              ('range', 'theta', '倾角 θ / 绳与竖直夹角', 0, 60, 1, 30, '°'),
              ('range', 'mu', '动摩擦因数 μ', 0, 0.8, 0.05, 0.3),
              ('range', 'F', '水平拉力 F', 0, 40, 1, 15, ' N')],
    script=r'''
const G = 20, M = 2;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const th = S.theta * Math.PI / 180, mu = S.mu, F = S.F;
  const ox = Math.min(W * 0.34, 260), oy = 232;
  let N, f, state, note, mode = S.scene;
  setStat('a', G + ' N');
  if(mode === 'incline'){
    N = G * Math.cos(th); const gs = G * Math.sin(th), fm = mu * N;
    if(gs <= fm){ state = '静止'; f = gs; note = 'G sinθ = ' + gs.toFixed(1) + ' N ≤ f静max = ' + fm.toFixed(1) + ' N'; }
    else { state = '加速下滑'; f = fm; const a = 10 * (Math.sin(th) - mu * Math.cos(th)); note = 'a = g(sinθ − μcosθ) = ' + a.toFixed(2) + ' m/s²'; }
    setStat('b', N.toFixed(1) + ' N'); setStat('c', f.toFixed(1) + ' N' + (state === '静止' ? '（静摩擦）' : '（滑动摩擦）'), C.teal);
    setStat('d', state, state === '静止' ? C.blue : C.red);
    // 斜面
    const bx = ox - 120, by = oy + 46, bw = 240, bh = 130;
    ctx.fillStyle = '#f2f0ea'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx + bw, by); ctx.lineTo(bx, by - bh * Math.tan(th)); ctx.closePath(); ctx.fill(); ctx.stroke();
    // 物块（贴在斜面上）
    const along = 120, nx = Math.sin(th), ny = -Math.cos(th), ux = Math.cos(th), uy = -Math.sin(th);
    const cx = bx + ux * along * 0.62, cy = by - Math.tan(th) * along * 0.62;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-th);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, -22, -40, 44, 40, 5); ctx.fill(); ctx.stroke();
    ctx.restore();
    const bx2 = cx + nx * 20, by2 = cy + ny * 20;
    // 力箭头
    arrow(ctx, bx2, by2, bx2, by2 + 46, C.red, 2.5, 8);
    ctx.fillStyle = C.red; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('G', bx2 + 12, by2 + 44);
    arrow(ctx, bx2, by2, bx2 + nx * 44, by2 + ny * 44, C.blue, 2.5, 8);
    ctx.fillStyle = C.blue; ctx.fillText('N', bx2 + nx * 54, by2 + ny * 54);
    arrow(ctx, bx2, by2, bx2 + ux * 44, by2 + uy * 44, C.teal, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.fillText('f', bx2 + ux * 54 + 8, by2 + uy * 54);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('θ = ' + S.theta + '°　G = mg = 20 N（m = 2 kg，g 取 10 m/s²）', 24, 34);
    ctx.fillText(note, 24, 56);
  } else if(mode === 'pull'){
    N = G; const fm = mu * N;
    if(F <= fm){ state = '静止'; f = F; note = 'F ≤ f静max = μN = ' + fm.toFixed(1) + ' N'; }
    else { state = '加速滑动'; f = fm; const a = (F - fm) / M; note = 'a = (F − μN)/m = ' + a.toFixed(2) + ' m/s²'; }
    setStat('b', N.toFixed(1) + ' N'); setStat('c', f.toFixed(1) + ' N' + (state === '静止' ? '（静摩擦）' : '（滑动摩擦）'), C.teal);
    setStat('d', state, state === '静止' ? C.blue : C.red);
    const bx = ox - 60, by = oy - 20;
    ctx.fillStyle = '#f2f0ea'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.fillRect(20, oy + 26, W - 40, 10);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, bx, by, 80, 46, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('m = 2 kg', bx + 40, by + 24);
    arrow(ctx, bx + 40, by + 24, bx + 40, by + 76, C.red, 2.5, 8); ctx.fillStyle = C.red; ctx.textAlign = 'left'; ctx.fillText('G', bx + 48, by + 74);
    arrow(ctx, bx + 40, by, bx + 40, by - 44, C.blue, 2.5, 8); ctx.fillStyle = C.blue; ctx.textAlign = 'left'; ctx.fillText('N', bx + 48, by - 36);
    arrow(ctx, bx + 80, by + 24, bx + 80 + F * 3, by + 24, C.amber, 2.5, 8); ctx.fillStyle = C.amber; ctx.fillText('F = ' + F + ' N', bx + 86 + F * 3, by + 14);
    arrow(ctx, bx, by + 24, bx - f * 3, by + 24, C.teal, 2.5, 8); ctx.fillStyle = C.teal; ctx.textAlign = 'right'; ctx.fillText('f = ' + f.toFixed(1) + ' N', bx - 6 - f * 3, by + 14);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('水平面：N = G = 20 N，f静max = μN = ' + (mu * G).toFixed(1) + ' N', 24, 34);
    ctx.fillText(note, 24, 56);
  } else if(mode === 'hang'){
    const T = G / (2 * Math.cos(th));
    N = T; f = 0;
    state = '静止平衡'; setStat('b', T.toFixed(1) + ' N（每根绳）'); setStat('c', '0（无摩擦）'); setStat('d', '静止平衡', C.blue);
    ctx.fillStyle = C.ink2; ctx.fillRect(ox - 110, 80, 220, 8);
    const bx = ox, by = 200;
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(ox - 80, 88); ctx.lineTo(bx, by); ctx.lineTo(ox + 80, 88); ctx.stroke();
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, bx - 30, by, 60, 46, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('G = 20 N', bx, by + 24);
    arrow(ctx, bx, by + 23, bx, by + 70, C.red, 2.5, 8); ctx.fillStyle = C.red; ctx.textAlign = 'left'; ctx.fillText('G', bx + 8, by + 66);
    arrow(ctx, bx, by, bx - Math.sin(th) * 90, by - Math.cos(th) * 90, C.teal, 2.5, 8);
    arrow(ctx, bx, by, bx + Math.sin(th) * 90, by - Math.cos(th) * 90, C.teal, 2.5, 8);
    ctx.fillStyle = C.teal; ctx.textAlign = 'center'; ctx.fillText('T₁', bx - Math.sin(th) * 102, by - Math.cos(th) * 102);
    ctx.fillText('T₂', bx + Math.sin(th) * 102, by - Math.cos(th) * 102);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('两绳对称悬挂，与竖直方向夹角均为 θ = ' + S.theta + '°', 24, 34);
    ctx.fillText('竖直方向平衡：2T cosθ = G → T = G / (2cosθ) = ' + T.toFixed(1) + ' N', 24, 56);
    note = 'θ 越大，cosθ 越小，绳中拉力 T 越大';
  } else {
    N = G; f = Math.min(F, mu * G); state = F > mu * G ? '上块滑动' : '整体静止';
    setStat('b', N.toFixed(1) + ' N（上块对下块）'); setStat('c', f.toFixed(1) + ' N');
    setStat('d', state, state === '整体静止' ? C.blue : C.red);
    const bx = ox - 50, by = oy - 46;
    ctx.fillStyle = '#f2f0ea'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.fillRect(20, oy + 26, W - 40, 10);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, bx - 14, by + 52, 108, 44, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('B（下块）', bx + 40, by + 74);
    ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal; rr(ctx, bx, by, 80, 44, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.teal; ctx.fillText('A（上块）', bx + 40, by + 22);
    arrow(ctx, bx + 80, by + 22, bx + 80 + Math.max(F * 2.5, 12), by + 22, C.amber, 2.5, 8);
    ctx.fillStyle = C.amber; ctx.textAlign = 'left'; ctx.fillText('F = ' + F + ' N', bx + 86 + Math.max(F * 2.5, 12), by + 12);
    arrow(ctx, bx + 40, by + 22, bx + 40, by + 66, C.red, 2, 7); ctx.fillStyle = C.red; ctx.fillText('G_A = 20 N', bx + 48, by + 60);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('A、B 各重 20 N，接触面 μ = ' + mu.toFixed(2), 24, 34);
    ctx.fillText('A 对 B 压力 = G_A = 20 N；B 对地面压力 = G_A + G_B = 40 N', 24, 56);
    ctx.fillText('水平拉 A：F ' + (F > mu * G ? '>' : '≤') + ' μG_A = ' + (mu * G).toFixed(1) + ' N → ' + state, 24, 78);
    note = '整体法与隔离法结合：先看整体，再看单个物体';
  }
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(note, 24, H - 18);
  $('fb').textContent = note;
}
''',
    explain=dict(
        principle='力是物体间的相互作用，常见三种性质力：重力 G = mg（竖直向下）、弹力（支持力/拉力，垂直于接触面或沿绳）、摩擦力（阻碍相对运动或相对运动趋势）。受力分析顺序：重力 → 接触面弹力 → 摩擦力 → 其他外力；正交分解后列平衡方程或牛顿第二定律方程。',
        howto='点选斜面/水平拉动/悬挂/叠放四种情景，再拖动倾角、摩擦因数、拉力滑杆，看物块上的力箭头与上方读数，判断静止还是滑动。',
        conclusion='斜面上：N = G cosθ，下滑分力 G sinθ，与最大静摩擦 μN 比较判断是否滑动；水平拉动：N = G，f静max = μN；悬挂：2T cosθ = G；叠放：接触面压力逐层传递。',
        pitfall='静摩擦力大小由平衡条件决定（0 < f ≤ f静max），不能用 f = μN 计算；μN 给出的是最大静摩擦（近似）或滑动摩擦。支持力 N 不一定等于 G（斜面上 N = G cosθ）。分析受力时不要把“下滑力”当成一个独立的力。',
    ),
))

# ───────────────────────── 3. 静电场中的能量实验室（必修三 第十章 静电场中的能量）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/静电场中的能量实验室.html',
    title='静电场中的能量实验室', subject='物理', grade='高中', topic='静电场中的能量',
    difficulty='中', priority='A', cognitive='分解',
    desc='在平行板电场中移动电荷，观察电场力做功与电势能变化；切换电容器模式看 C、Q、U、E 的联动',
    sub='电场力做正功，电势能是增加还是减少？电容器充电后断开电源，改变板距会怎样？',
    stats=[('a', '场强 E = U/d', '—'), ('b', '电压 U', '—'), ('c', '板间距 d', '—'), ('d', '电场力做功 W', '—')],
    controls=[('buttons', 'mode', '模式', [('work', '匀强电场做功'), ('cap', '电容器与电容')], 'work', 'grid-column:1/-1'),
              ('range', 'U', '电压 U', 20, 200, 5, 100, ' V'),
              ('range', 'd', '板间距 d', 2, 10, 0.5, 5, ' cm'),
              ('range', 'pos', '电荷位置（下板→上板）', 0, 100, 1, 50, '%'),
              ('range', 's', '正对面积 S（电容模式）', 50, 400, 10, 200, ' cm²')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const U = S.U, d = S.d / 100, E = U / d, q = 1e-6;
  const px = 80, pw = Math.min(W * 0.36, 300), pyTop = 70, pyBot = 240;
  if(S.mode === 'work'){
    setStat('a', E.toFixed(0) + ' V/m', C.blue); setStat('b', U + ' V'); setStat('c', S.d.toFixed(1) + ' cm');
    const Wq = q * U;
    setStat('d', (Wq * 1e6).toFixed(0) + ' μJ（正电荷）', C.teal);
    // 极板
    ctx.fillStyle = '#b84040'; rr(ctx, px, pyTop - 8, pw, 8, 3); ctx.fill();
    ctx.fillStyle = '#2a5c8f'; rr(ctx, px, pyBot, pw, 8, 3); ctx.fill();
    ctx.fillStyle = C.red; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('+ 极板（高电势）', px + pw / 2, pyTop - 24);
    ctx.fillStyle = C.blue; ctx.fillText('− 极板（低电势）', px + pw / 2, pyBot + 26);
    // 电场线
    for(let i = 0; i < 6; i++){
      const x = px + pw * (i + 0.5) / 6;
      ctx.strokeStyle = 'rgba(42,92,143,.45)'; ctx.lineWidth = 1.3;
      ctx.beginPath(); ctx.moveTo(x, pyTop + 4); ctx.lineTo(x, pyBot - 2); ctx.stroke();
      arrow(ctx, x, pyBot - 14, x, pyBot - 2, 'rgba(42,92,143,.7)', 1.3, 6);
    }
    // 等势面
    ctx.setLineDash([6, 5]);
    for(let i = 1; i <= 4; i++){
      const y = pyTop + (pyBot - pyTop) * i / 5;
      ctx.strokeStyle = 'rgba(15,110,86,.55)'; ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(px, y); ctx.lineTo(px + pw, y); ctx.stroke();
      ctx.fillStyle = C.teal; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText((U * (1 - i / 5)).toFixed(0) + ' V', px + pw + 6, y);
    }
    ctx.setLineDash([]);
    // 电荷
    const cy = pyBot - (pyBot - pyTop) * S.pos / 100, cx = px + pw / 2;
    ctx.fillStyle = '#fbe9e9'; ctx.strokeStyle = C.red; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(cx, cy, 14, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.red; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('+', cx, cy + 1);
    // 受力箭头（向下）
    arrow(ctx, cx + 20, cy, cx + 20, cy + 36, C.amber, 2.5, 8);
    ctx.fillStyle = C.amber; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.fillText('F = qE', cx + 28, cy + 30);
    // 右侧说明
    const tx = px + pw + 70;
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('q = +1×10⁻⁶ C 从正极板移向负极板', tx, 84);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('W = qU = ' + (Wq * 1e6).toFixed(0) + ' μJ', tx, 112);
    ctx.fillText('U_AB = W / q = ' + U + ' V（电势差）', tx, 136);
    ctx.fillText('ΔEp = −W = −' + (Wq * 1e6).toFixed(0) + ' μJ（电势能减少）', tx, 160);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('等势面与电场线垂直，沿电场线方向电势降低。', tx, 190);
    ctx.fillText('E = U/d = ' + U + ' ÷ ' + d.toFixed(2) + ' = ' + E.toFixed(0) + ' V/m', tx, 212);
    $('fb').textContent = 'U = ' + U + ' V，d = ' + S.d + ' cm，E = U/d = ' + E.toFixed(0) + ' V/m；正电荷从正极板移到负极板，电场力做正功 W = qU = ' + (Wq * 1e6).toFixed(0) + ' μJ，电势能减少 ' + (Wq * 1e6).toFixed(0) + ' μJ。';
  } else {
    const Sarea = S.s / 1e4, eps0 = 8.85e-12;
    const Cc = eps0 * Sarea / d, Q = Cc * U;
    setStat('a', E.toFixed(0) + ' V/m', C.blue); setStat('b', U + ' V'); setStat('c', S.d.toFixed(1) + ' cm');
    setStat('d', (Cc * 1e12).toFixed(1) + ' pF ｜ Q = ' + (Q * 1e9).toFixed(2) + ' nC', C.teal);
    // 电容器
    ctx.fillStyle = '#b84040'; rr(ctx, px, pyTop - 8, pw, 8, 3); ctx.fill();
    ctx.fillStyle = '#2a5c8f'; rr(ctx, px, pyBot, pw, 8, 3); ctx.fill();
    ctx.fillStyle = C.red; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('+Q', px + pw / 2, pyTop - 22); ctx.fillStyle = C.blue; ctx.fillText('−Q', px + pw / 2, pyBot + 24);
    for(let i = 0; i < 6; i++){
      const x = px + pw * (i + 0.5) / 6;
      ctx.strokeStyle = 'rgba(42,92,143,.45)'; ctx.lineWidth = 1.3;
      ctx.beginPath(); ctx.moveTo(x, pyTop + 4); ctx.lineTo(x, pyBot - 2); ctx.stroke();
    }
    // 尺寸标注 d
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(px - 16, pyTop); ctx.lineTo(px - 16, pyBot); ctx.stroke();
    arrow(ctx, px - 16, pyTop + 10, px - 16, pyTop, C.ink2, 1.2, 5); arrow(ctx, px - 16, pyBot - 10, px - 16, pyBot, C.ink2, 1.2, 5);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.fillText('d = ' + S.d.toFixed(1) + ' cm', px - 22, (pyTop + pyBot) / 2);
    // 电池符号
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(px + pw / 2, pyTop - 8); ctx.lineTo(px + pw / 2, 34); ctx.lineTo(px + pw + 40, 34); ctx.lineTo(px + pw + 40, pyBot + 4); ctx.lineTo(px + pw / 2, pyBot + 4); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(px + pw + 30, 24); ctx.lineTo(px + pw + 50, 24); ctx.moveTo(px + pw + 35, 44); ctx.lineTo(px + pw + 45, 44); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.fillText('U = ' + U + ' V', px + pw + 56, 36);
    const tx = px + pw + 70;
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('C = ε₀S / (4πkd) ≈ ε₀S / d', tx, 84);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('S = ' + S.s + ' cm²，d = ' + S.d + ' cm', tx, 112);
    ctx.fillText('C = ' + (Cc * 1e12).toFixed(1) + ' pF', tx, 136);
    ctx.fillText('Q = CU = ' + (Q * 1e9).toFixed(2) + ' nC', tx, 160);
    ctx.fillText('E = U/d = ' + E.toFixed(0) + ' V/m', tx, 184);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('充电后断开电源：Q 不变，d 增大 → C 减小、U 增大、E 不变。', tx, 214);
    $('fb').textContent = 'S = ' + S.s + ' cm²、d = ' + S.d + ' cm 时 C ≈ ' + (Cc * 1e12).toFixed(1) + ' pF；接 ' + U + ' V 电源充电，Q = CU = ' + (Q * 1e9).toFixed(2) + ' nC，板间场强 E = U/d = ' + E.toFixed(0) + ' V/m。';
  }
}
''',
    explain=dict(
        principle='匀强电场中 U = Ed，电场力做功 W = qU（与路径无关），电势差 U_AB = W_AB/q；电场力做正功，电势能减少。电容器电容 C = Q/U，平行板电容器 C = εrS/(4πkd)，板间场强 E = U/d。',
        howto='在「匀强电场做功」模式拖动电压、板间距和电荷位置滑杆，看等势面数值、电荷受力与 W = qU；切到「电容器与电容」模式，拖动 S、d、U 看 C、Q、E 的变化。',
        conclusion='沿电场线方向电势降低，等势面与电场线垂直；W = qU 中 U 是两点电势差；C 由电容器本身结构决定（S 越大、d 越小 C 越大），Q = CU。',
        pitfall='E = U/d 只适用于匀强电场；W = qU 中的 U 是电势差而不是某点电势；电势能的变化看电场力做功（做正功减少、做负功增加）。断开电源时 Q 不变，E = U/d 随 d 的变化要结合 C 一起判断，不能想当然。',
    ),
))

# ───────────────────────── 4. 电路及其应用实验室（必修三 第十一章 电路及其应用）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/电路及其应用实验室.html',
    title='电路及其应用实验室', subject='物理', grade='高中', topic='电路及其应用',
    difficulty='中', priority='A', cognitive='分解',
    desc='切换串联、并联与电表改装三种电路，调节电阻与电压，看总电阻、电流分配和电表量程的计算',
    sub='为什么电压表要串联一个大电阻？电流表为什么要并联一个小电阻？',
    stats=[('a', '总电阻 R', '—'), ('b', '干路电流 I', '—'), ('c', '电压 / 分流', '—'), ('d', '说明', '—')],
    canvas_h=370,
    controls=[('buttons', 'mode', '电路类型', [('series', '串联电路'), ('parallel', '并联电路'), ('meter', '电表改装')], 'series', 'grid-column:1/-1'),
              ('range', 'R1', '电阻 R1（电表模式：电流表量程 ×10 mA）', 1, 50, 1, 10, ' Ω'),
              ('range', 'R2', '电阻 R2', 1, 50, 1, 20, ' Ω'),
              ('range', 'U', '电源电压 U（电表模式：电压表量程）', 1, 12, 0.5, 6, ' V')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const R1 = S.R1, R2 = S.R2, U = S.U;
  const bx = 60, by = 120, bw = 70, bh = 34;
  ctx.textBaseline = 'middle';
  if(S.mode !== 'meter'){
    let Rt, I, U1, U2, I1, I2;
    if(S.mode === 'series'){ Rt = R1 + R2; I = U / Rt; U1 = I * R1; U2 = I * R2; }
    else { Rt = R1 * R2 / (R1 + R2); I = U / Rt; I1 = U / R1; I2 = U / R2; }
    setStat('a', Rt.toFixed(2) + ' Ω', C.blue); setStat('b', I.toFixed(3) + ' A', C.blue);
    if(S.mode === 'series') setStat('c', 'U1 = ' + U1.toFixed(2) + ' V，U2 = ' + U2.toFixed(2) + ' V');
    else setStat('c', 'I1 = ' + I1.toFixed(3) + ' A，I2 = ' + I2.toFixed(3) + ' A');
    setStat('d', S.mode === 'series' ? '串联分压：U1:U2 = R1:R2' : '并联分流：I1:I2 = R2:R1');
    // 电池
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(40, by + bh / 2); ctx.lineTo(70, by + bh / 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(70, by + bh / 2 - 18); ctx.lineTo(70, by + bh / 2 + 18); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(80, by + bh / 2 - 10); ctx.lineTo(80, by + bh / 2 + 10); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(80, by + bh / 2); ctx.lineTo(110, by + bh / 2); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('U = ' + U + ' V', 70, by - 6);
    const rx = 130, rw = Math.min(W - 200, 360), ry = by;
    if(S.mode === 'series'){
      ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(110, ry + bh / 2); ctx.lineTo(rx, ry + bh / 2); ctx.stroke();
      ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; rr(ctx, rx, ry, bw, bh, 5); ctx.fill(); ctx.stroke();
      ctx.fillStyle = C.blueD; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.fillText('R1 = ' + R1 + 'Ω', rx + bw / 2, ry + bh / 2);
      ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(rx + bw, ry + bh / 2); ctx.lineTo(rx + bw + 40, ry + bh / 2); ctx.stroke();
      ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal; rr(ctx, rx + bw + 40, ry, bw, bh, 5); ctx.fill(); ctx.stroke();
      ctx.fillStyle = C.teal; ctx.fillText('R2 = ' + R2 + 'Ω', rx + bw + 40 + bw / 2, ry + bh / 2);
      ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(rx + bw * 2 + 40, ry + bh / 2); ctx.lineTo(rx + bw * 2 + 80, ry + bh / 2); ctx.lineTo(rx + bw * 2 + 80, ry + 70); ctx.lineTo(110, ry + 70); ctx.lineTo(110, ry + bh / 2); ctx.stroke();
      ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif";
      ctx.fillText('I = ' + I.toFixed(3) + ' A', rx + bw / 2, ry - 14);
      ctx.fillStyle = C.blue; ctx.fillText('U1 = ' + U1.toFixed(2) + ' V', rx + bw / 2, ry + bh + 18);
      ctx.fillStyle = C.teal; ctx.fillText('U2 = ' + U2.toFixed(2) + ' V', rx + bw + 40 + bw / 2, ry + bh + 18);
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('串联：电流处处相等 I = I1 = I2；U = U1 + U2；R = R1 + R2', 24, 40);
    } else {
      ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(110, ry + bh / 2); ctx.lineTo(rx, ry + bh / 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(rx, ry + bh / 2 - 50); ctx.lineTo(rx, ry + bh / 2 + 50); ctx.stroke();
      // 上支路 R1
      ctx.beginPath(); ctx.moveTo(rx, ry - 30); ctx.lineTo(rx + 30, ry - 30); ctx.stroke();
      ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; rr(ctx, rx + 30, ry - 48, bw, bh, 5); ctx.fill(); ctx.stroke();
      ctx.fillStyle = C.blueD; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.fillText('R1 = ' + R1 + 'Ω', rx + 30 + bw / 2, ry - 30);
      ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(rx + 30 + bw, ry - 30); ctx.lineTo(rx + 30 + bw + 40, ry - 30); ctx.lineTo(rx + 30 + bw + 40, ry + bh / 2); ctx.stroke();
      // 下支路 R2
      ctx.beginPath(); ctx.moveTo(rx, ry + 80); ctx.lineTo(rx + 30, ry + 80); ctx.stroke();
      ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal; rr(ctx, rx + 30, ry + 62, bw, bh, 5); ctx.fill(); ctx.stroke();
      ctx.fillStyle = C.teal; ctx.fillText('R2 = ' + R2 + 'Ω', rx + 30 + bw / 2, ry + 80);
      ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(rx + 30 + bw, ry + 80); ctx.lineTo(rx + 30 + bw + 40, ry + 80); ctx.lineTo(rx + 30 + bw + 40, ry + bh / 2); ctx.lineTo(rx + 30 + bw + 80, ry + bh / 2); ctx.lineTo(rx + 30 + bw + 80, ry + 70); ctx.lineTo(110, ry + 70); ctx.lineTo(110, ry + bh / 2); ctx.stroke();
      ctx.fillStyle = C.blue; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.fillText('I1 = ' + I1.toFixed(3) + ' A', rx + 30 + bw / 2, ry - 58);
      ctx.fillStyle = C.teal; ctx.fillText('I2 = ' + I2.toFixed(3) + ' A', rx + 30 + bw / 2, ry + 108);
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('并联：电压相等 U = U1 = U2；I = I1 + I2；1/R = 1/R1 + 1/R2', 24, 40);
      ctx.fillText('干路 I = ' + I.toFixed(3) + ' A', 24, 64);
    }
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('串联电阻越串越大（R = R1 + R2）；并联电阻越并越小（小于任一支路电阻）。', 24, H - 20);
    $('fb').textContent = (S.mode === 'series' ? '串联' : '并联') + '：R总 = ' + Rt.toFixed(2) + ' Ω，干路电流 I = ' + I.toFixed(3) + ' A。';
  } else {
    const Ig = 1e-3, Rg = 100, Rv = U / Ig - Rg, Irange = S.R1 * 10 / 1000, Ra = Ig * Rg / (Irange - Ig);
    setStat('a', '表头 Rg = 100 Ω，Ig = 1 mA', C.blue);
    setStat('b', '改装后：电压表量程 ' + U + ' V ｜ 电流表量程 ' + S.R1 * 10 + ' mA');
    setStat('c', '串联 R串 = ' + Rv.toFixed(0) + ' Ω ｜ 并联 R并 = ' + Ra.toFixed(3) + ' Ω', C.teal);
    setStat('d', 'R串 = U/Ig − Rg；R并 = IgRg / (I − Ig)');
    // 表头
    const gx = 90, gy = 56;
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, gx, gy, 90, 54, 8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('G', gx + 45, gy + 27);
    // 电压表串联
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(gx + 90, gy + 27); ctx.lineTo(gx + 130, gy + 27); ctx.stroke();
    ctx.fillStyle = C.amberL; ctx.strokeStyle = C.amber; rr(ctx, gx + 130, gy + 8, 110, 38, 5); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.fillText('R串 = ' + Rv.toFixed(0) + ' Ω', gx + 185, gy + 27);
    ctx.beginPath(); ctx.moveTo(gx + 240, gy + 27); ctx.lineTo(gx + 280, gy + 27); ctx.stroke();
    ctx.fillStyle = C.ink; ctx.textAlign = 'left'; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('改装成电压表：表头串联大电阻 R串', gx, 38);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('U = Ig(Rg + R串) → R串 = U/Ig − Rg = ' + U + ' ÷ 0.001 − 100 = ' + Rv.toFixed(0) + ' Ω', gx, gy + 70);
    ctx.fillText('量程 ' + U + ' V；内阻 Rv内 = Rg + R串 ≈ ' + (Rg + Rv).toFixed(0) + ' Ω', gx, gy + 92);
    // 电流表并联
    const gy2 = 196;
    ctx.fillStyle = C.ink; ctx.textAlign = 'left'; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('改装成电流表：表头并联小电阻 R并（量程 ' + S.R1 * 10 + ' mA）', gx, 172);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(gx, gy2 + 27); ctx.lineTo(gx + 40, gy2 + 27); ctx.stroke();
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; rr(ctx, gx + 40, gy2, 90, 54, 8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('G', gx + 85, gy2 + 27);
    // 并联电阻（与表头并联：上支路 R并，下支路导线）
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(gx + 130, gy2 + 27); ctx.lineTo(gx + 370, gy2 + 27); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(gx + 160, gy2 + 27); ctx.lineTo(gx + 160, gy2 + 8); ctx.lineTo(gx + 190, gy2 + 8); ctx.stroke();
    ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal; rr(ctx, gx + 190, gy2 - 10, 110, 36, 5); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.fillText('R并 = ' + Ra.toFixed(3) + ' Ω', gx + 245, gy2 + 8);
    ctx.strokeStyle = C.ink; ctx.beginPath(); ctx.moveTo(gx + 300, gy2 + 8); ctx.lineTo(gx + 330, gy2 + 8); ctx.lineTo(gx + 330, gy2 + 27); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('IgRg = (I − Ig)R并 → R并 = IgRg/(I − Ig) = 0.001×100 ÷ (' + Irange.toFixed(3) + ' − 0.001) ≈ ' + Ra.toFixed(3) + ' Ω', gx, gy2 + 74);
    ctx.fillText('表头满偏电流 Ig = 1 mA、内阻 Rg = 100 Ω；改装后表盘满偏对应新量程。', gx, gy2 + 96);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('电压表内阻大（并联测电压几乎不分流）；电流表内阻小（串联测电流几乎不分压）。', 24, H - 16);
    $('fb').textContent = '表头 Ig = 1 mA、Rg = 100 Ω：改装 ' + U + ' V 电压表需串联 ' + Rv.toFixed(0) + ' Ω；改装 ' + S.R1 * 10 + ' mA 电流表需并联 ' + Ra.toFixed(3) + ' Ω。';
  }
}
''',
    explain=dict(
        principle='串联电路电流处处相等，U = U1 + U2，R = R1 + R2；并联电路电压相等，I = I1 + I2，1/R = 1/R1 + 1/R2。电表改装利用串并联规律：表头串联大电阻改装成电压表（U = Ig(Rg + R串)），表头并联小电阻改装成电流表（IgRg = (I − Ig)R并）。',
        howto='点选串联/并联/电表改装，拖动 R1、R2、U 滑杆，看电路图上的电流电压读数与总电阻变化；电表模式里 R1 控制电流表量程、U 控制电压表量程。',
        conclusion='串联分压、并联分流；串联总电阻大于任一分电阻，并联总电阻小于任一支路电阻。改装电压表串联电阻越大，量程越大；改装电流表并联电阻越小，量程越大。',
        pitfall='并联总电阻不是 R1 + R2，也不是简单平均；电表改装后“量程”指的是改装后表盘的最大测量值，而表头本身满偏电流 Ig 不变。计算 R并 时分母是 (I − Ig)，不要漏掉 Ig。',
    ),
))

# ───────────────────────── 5. 电磁感应与电磁波初步实验室（必修三 第十三章）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/电磁感应与电磁波初步实验室.html',
    title='电磁感应与电磁波初步实验室', subject='物理', grade='高中', topic='电磁感应与电磁波初步',
    difficulty='中', priority='B', cognitive='分解',
    desc='在磁场、电磁感应、电磁波三种模式间切换，看磁感线、磁体插入线圈产生电流以及电磁波的传播',
    sub='条形磁铁插入线圈时电流表为什么会偏转？变化的磁场和变化的电场如何形成电磁波？',
    stats=[('a', '当前模式', '磁场与磁感线'), ('b', '关键量 1', '—'), ('c', '关键量 2', '—'), ('d', '规律 / 应用', '—')],
    controls=[('buttons', 'mode', '模式', [('field', '磁场与磁感线'), ('induce', '电磁感应'), ('wave', '电磁波')], 'field', 'grid-column:1/-1'),
              ('range', 'v', '磁体位置 / 插入速度 v（0–10）', 0, 10, 0.5, 5),
              ('range', 'f', '电磁波频率 f（MHz）', 1, 100, 1, 30, ' MHz')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  ctx.textBaseline = 'middle';
  if(S.mode === 'field'){
    setStat('a', '磁场与磁感线', C.blue);
    setStat('b', '磁感线：从 N 极出发回到 S 极', C.ink2);
    setStat('c', '位置参数 x = ' + S.v, C.ink2);
    setStat('d', '奥斯特实验：电流周围存在磁场');
    // 条形磁铁
    const cx = W * 0.42, cy = 150, mw = 220, mh = 54;
    ctx.fillStyle = '#b84040'; rr(ctx, cx - mw / 2, cy - mh / 2, mw / 2, mh, 6); ctx.fill();
    ctx.fillStyle = '#2a5c8f'; rr(ctx, cx, cy - mh / 2, mw / 2, mh, 6); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 18px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('N', cx - mw / 4, cy); ctx.fillText('S', cx + mw / 4, cy);
    // 磁感线
    ctx.strokeStyle = 'rgba(107,104,96,.65)'; ctx.lineWidth = 1.5;
    for(let k = 1; k <= 3; k++){
      const r = 40 + k * 30;
      ctx.beginPath(); ctx.ellipse(cx, cy, mw / 2 + r * 0.6, r, 0, 0, Math.PI * 2); ctx.stroke();
    }
    // 方向箭头（上方 N→S，下方 S→N）
    arrow(ctx, cx - 70, cy - 78, cx - 20, cy - 78, C.ink2, 1.8, 7);
    arrow(ctx, cx + 20, cy + 78, cx + 70, cy + 78, C.ink2, 1.8, 7);
    // 小磁针
    const px = 80 + (W - 160) * S.v / 10, py = 260;
    ctx.strokeStyle = C.ink3; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py - 26); ctx.stroke();
    ctx.save(); ctx.translate(px, py - 26); ctx.rotate(Math.PI / 2 * (1 - Math.exp(-Math.abs(px - cx) / 160)));
    ctx.fillStyle = '#b84040'; ctx.beginPath(); ctx.moveTo(0, -20); ctx.lineTo(5, 0); ctx.lineTo(-5, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#2a5c8f'; ctx.beginPath(); ctx.moveTo(0, 20); ctx.lineTo(5, 0); ctx.lineTo(-5, 0); ctx.closePath(); ctx.fill();
    ctx.restore();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('小磁针（红色为 N 极）', px, py + 16);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('磁感线是闭合曲线，磁体外部由 N 极指向 S 极、内部由 S 极指向 N 极；磁感线的疏密表示磁场强弱。', 24, H - 18);
    $('fb').textContent = '拖动滑杆移动小磁针，观察它在地磁场/磁铁磁场中如何指向；磁感线越密的地方磁场越强。';
  } else if(S.mode === 'induce'){
    const v = S.v, emf = 0.4 * v, I = emf / 2;
    setStat('a', '电磁感应', C.blue);
    setStat('b', '感应电动势 E ≈ ' + emf.toFixed(1) + ' V', C.teal);
    setStat('c', '感应电流 I ≈ ' + I.toFixed(2) + ' A（v = ' + v + '）', C.teal);
    setStat('d', '法拉第电磁感应定律：E = nΔΦ/Δt');
    // 线圈
    const cx = W * 0.52, cy = 150, cw = 150, ch = 70;
    ctx.strokeStyle = C.amber; ctx.lineWidth = 3;
    for(let i = 0; i < 6; i++){
      ctx.beginPath(); ctx.ellipse(cx - cw / 2 + i * cw / 5, cy, 12, ch / 2, 0, 0, Math.PI * 2); ctx.stroke();
    }
    // 磁铁（从左侧插入，位置随 v）
    const mx = 80 + v * 14, my = cy;
    ctx.fillStyle = '#2a5c8f'; rr(ctx, mx - 40, my - 18, 40, 36, 4); ctx.fill();
    ctx.fillStyle = '#b84040'; rr(ctx, mx, my - 18, 40, 36, 4); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('S', mx - 20, my); ctx.fillText('N', mx + 20, my);
    // 电流表
    const gx = W - 130, gy = 240;
    ctx.fillStyle = C.surf; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(gx, gy, 34, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    const ang = Math.PI * (1 - 0.5 - Math.min(0.45, v / 22));
    ctx.strokeStyle = C.red; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + Math.cos(ang) * 26, gy - Math.sin(ang) * 26); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.fillText('电流表 G', gx, gy + 50);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - cw / 2 + 5 * cw / 5, cy); ctx.lineTo(cx + cw / 2 + 30, cy); ctx.lineTo(cx + cw / 2 + 30, gy - 34); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cx - cw / 2, cy); ctx.lineTo(cx - cw / 2 - 20, cy); ctx.lineTo(cx - cw / 2 - 20, gy - 34); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('磁体插入速度 v = ' + v + '（相对值），磁通量变化率越大，感应电动势越大', 24, 40);
    ctx.fillText('感应电流方向由楞次定律判断：阻碍磁通量的变化（“来拒去留”）', 24, 62);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('磁体静止（v = 0）时磁通量不变，没有感应电流。', 24, H - 18);
    $('fb').textContent = v === 0 ? '磁体静止时穿过线圈的磁通量不变，不产生感应电流。' : '插入速度 v = ' + v + ' 时产生感应电动势约 ' + emf.toFixed(1) + ' V，电流表指针偏转；速度越大，磁通量变化越快，电动势越大。';
  } else {
    const f = S.f * 1e6, lam = 3e8 / f;
    setStat('a', '电磁波', C.blue);
    setStat('b', '频率 f = ' + S.f + ' MHz', C.blue);
    setStat('c', '波长 λ = ' + (lam >= 1 ? lam.toFixed(2) + ' m' : (lam * 100).toFixed(1) + ' cm'), C.teal);
    setStat('d', 'c = λf = 3×10⁸ m/s');
    const cx = 60, cy = 160, cw = W - 120;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + cw, cy); ctx.stroke();
    // E 波（竖直）与 B 波（水平投影）
    const cycles = 1.5 + S.f / 25;
    ctx.strokeStyle = C.red; ctx.lineWidth = 2.5; ctx.beginPath();
    for(let i = 0; i <= cw; i += 2){
      const y = cy - Math.sin(i / cw * cycles * Math.PI * 2) * 52;
      i === 0 ? ctx.moveTo(cx + i, y) : ctx.lineTo(cx + i, y);
    }
    ctx.stroke();
    ctx.strokeStyle = 'rgba(42,92,143,.75)'; ctx.lineWidth = 2; ctx.beginPath();
    for(let i = 0; i <= cw; i += 2){
      const a = i / cw * cycles * Math.PI * 2;
      const x = cx + i + Math.sin(a) * 26 * 0.35, y = cy + Math.cos(a) * 22;
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.stroke();
    ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('E（电场，竖直振动）', cx, 62);
    ctx.fillStyle = C.blue; ctx.fillText('B（磁场，水平振动）', cx, 84);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('E 与 B 相互垂直、同相变化，传播方向垂直于二者 → 电磁波是横波', cx, 262);
    ctx.fillText('麦克斯韦电磁场理论：变化的磁场产生电场，变化的电场产生磁场', cx, 286);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('赫兹用实验证实了电磁波的存在；电磁波在真空中的速度等于光速 c。', 24, H - 16);
    $('fb').textContent = '频率 ' + S.f + ' MHz 的电磁波波长 λ = c/f = 3×10⁸ ÷ ' + f.toExponential(1).replace('e+', '×10^') + ' ≈ ' + (lam >= 1 ? lam.toFixed(2) + ' m' : (lam * 100).toFixed(1) + ' cm') + '；频率越高波长越短。';
  }
}
''',
    explain=dict(
        principle='磁体周围和电流周围都存在磁场，磁感线是闭合曲线，外部从 N 极到 S 极，疏密表示强弱。穿过闭合回路的磁通量发生变化时会产生感应电流（电磁感应），感应电动势 E = nΔΦ/Δt，感应电流方向由楞次定律判断。麦克斯韦指出变化的磁场产生电场、变化的电场产生磁场，交替变化形成电磁波；电磁波是横波，真空中速度等于光速 c = λf。',
        howto='在三种模式间切换：磁场模式拖动位置滑杆移动小磁针；电磁感应模式调节插入速度看电流表指针；电磁波模式调节频率看波长与波形疏密。',
        conclusion='磁感线闭合、N 出 S 入；磁通量变化才有感应电流，变化越快电动势越大；电磁波中 E ⊥ B ⊥ 传播方向，c = λf。',
        pitfall='磁感线不是真实存在的线，也不是“从 N 极到 S 极”的单向线（内部是 S→N）；磁体静止时磁通量不变，没有感应电流；电磁波不需要介质，电磁波不是只有无线电波，光也是电磁波。',
    ),
))
