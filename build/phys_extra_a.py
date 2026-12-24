# -*- coding: utf-8 -*-
"""物理 · 补齐（一）：初中九年级全一册 第十四、十九、二十一、二十二章。"""
import mini

TOOLS = []

# ───────────────────────── 1. 热机与热机效率实验室（九全 第十四章 内能的利用）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/初中/热机与热机效率实验室.html',
    title='热机与热机效率实验室', subject='物理', grade='初中', topic='内能的利用',
    difficulty='中', priority='A', cognitive='分析',
    desc='拖动曲轴转角看四冲程的吸气、压缩、做功、排气，再切换燃料比较热值与热机效率',
    sub='汽油机为什么每转两圈只对外做功一次？1 kg 燃料完全燃烧到底放出多少热？',
    stats=[('a', '当前冲程', '吸气'), ('b', '气门状态', '进气门开、排气门关'),
           ('c', '能量转化', '内能不变'), ('d', '热值 q', '4.6×10⁷ J/kg')],
    controls=[('buttons', 'mode', '模式', [('stroke', '四冲程工作循环'), ('eff', '热值 · 效率')], 'stroke', 'grid-column:1/-1'),
              ('buttons', 'fuel', '燃料', [('gas', '汽油'), ('diesel', '柴油'), ('h2', '氢气'), ('coal', '煤')], 'gas', 'grid-column:1/-1'),
              ('range', 'ang', '曲轴转角（四冲程模式）', 0, 720, 5, 0, '°'),
              ('range', 'eta', '热机效率（热值·效率模式）', 20, 45, 1, 30, '%')],
    script=r'''
const FUEL = {gas:{n:'汽油', q:4.6e7, eng:'汽油机'}, diesel:{n:'柴油', q:4.3e7, eng:'柴油机'},
              h2:{n:'氢气', q:1.4e8, eng:'氢燃料发动机'}, coal:{n:'煤', q:2.9e7, eng:'蒸汽机（燃煤）'}};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const f = FUEL[S.fuel];
  if(S.mode === 'stroke'){
    const ang = S.ang % 720;
    let st, valves, conv, col;
    if(ang < 180){ st = '吸气冲程'; valves = '进气门开、排气门关'; conv = '内能不变（吸入汽油和空气）'; col = C.blue; }
    else if(ang < 360){ st = '压缩冲程'; valves = '两气门都关闭'; conv = '机械能 → 内能'; col = C.amber; }
    else if(ang < 540){ st = '做功冲程'; valves = '两气门都关闭，火花塞点火'; conv = '内能 → 机械能'; col = C.red; }
    else { st = '排气冲程'; valves = '进气门关、排气门开'; conv = '内能随废气排出'; col = C.ink2; }
    setStat('a', st, col); setStat('b', valves); setStat('c', conv); setStat('d', f.q.toExponential(1).replace('e+', '×10^') + ' J/kg');
    // 气缸
    const cx = Math.min(W * 0.36, 240), top = 46, cw = 96, ch = 190;
    ctx.fillStyle = '#f6f4ef'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - cw / 2, top); ctx.lineTo(cx - cw / 2, top + ch);
    ctx.lineTo(cx + cw / 2, top + ch); ctx.lineTo(cx + cw / 2, top); ctx.stroke();
    // 活塞位置：吸气上→下，压缩下→上，做功上→下，排气下→上
    let ph = (ang % 180) / 180, down = (ang < 180) || (ang >= 360 && ang < 540);
    let p = down ? ph : 1 - ph;
    const py = top + 18 + p * (ch - 66);
    // 缸内气体
    ctx.fillStyle = st === '做功冲程' ? 'rgba(184,64,64,.28)' : (st === '压缩冲程' ? 'rgba(133,79,11,.25)' : 'rgba(42,92,143,.16)');
    ctx.fillRect(cx - cw / 2 + 3, top + 3, cw - 6, py - top - 3);
    // 活塞
    ctx.fillStyle = '#9aa0a6'; rr(ctx, cx - cw / 2 + 3, py, cw - 6, 26, 4); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('活塞', cx, py + 13);
    // 连杆 + 曲轴
    const cy2 = top + ch + 34, r = 24, th = ang * Math.PI / 180;
    const px2 = cx + Math.sin(th) * r, py2 = cy2 + Math.cos(th) * r;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(cx, py + 26); ctx.lineTo(px2, py2); ctx.stroke();
    ctx.fillStyle = C.surf; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(cx, cy2, r + 8, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(px2, py2, 6, 0, Math.PI * 2); ctx.fill();
    // 气门
    const vy = top - 8;
    const inOpen = ang < 180, exOpen = ang >= 540;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - 28, vy - 16); ctx.lineTo(cx - 28, vy + (inOpen ? 12 : 4)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cx + 28, vy - 16); ctx.lineTo(cx + 28, vy + (exOpen ? 12 : 4)); ctx.stroke();
    ctx.fillStyle = inOpen ? C.blue : C.ink3; rr(ctx, cx - 36, vy + (inOpen ? 10 : 2), 16, 5, 2); ctx.fill();
    ctx.fillStyle = exOpen ? C.red : C.ink3; rr(ctx, cx + 20, vy + (exOpen ? 10 : 2), 16, 5, 2); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('进气门', cx - 28, vy - 24); ctx.fillText('排气门', cx + 28, vy - 24);
    // 火花塞
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(cx, vy - 20); ctx.lineTo(cx, top + 2); ctx.stroke();
    if(st === '做功冲程'){
      ctx.fillStyle = '#e8a33d'; ctx.beginPath(); ctx.arc(cx, top + 6, 6 + 3 * Math.sin(ang), 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#e8a33d'; ctx.lineWidth = 1.5;
      for(let i = 0; i < 6; i++){ const a = i * Math.PI / 3; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * 8, top + 6 + Math.sin(a) * 8); ctx.lineTo(cx + Math.cos(a) * 15, top + 6 + Math.sin(a) * 15); ctx.stroke(); }
    }
    // 右侧说明
    const tx = Math.max(W * 0.52, 320), tw = W - tx - 24;
    ctx.textAlign = 'left';
    ctx.fillStyle = col; ctx.font = "bold 18px 'Noto Sans SC',sans-serif"; ctx.textBaseline = 'middle';
    ctx.fillText(st, tx, 56);
    ctx.fillStyle = C.ink; ctx.font = "13px 'Noto Sans SC',sans-serif";
    ctx.fillText('曲轴转角 ' + ang + '°（一个循环 720°，曲轴转 2 圈）', tx, 88);
    ctx.fillText('对外做功：每循环 1 次（只有做功冲程）', tx, 116);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('当前燃料：' + f.n + '（' + f.eng + '）', tx, 148);
    // 四冲程进度条
    const bx = tx, by = 190, bw = Math.min(tw, 360), bh = 30, names = ['吸气', '压缩', '做功', '排气'];
    for(let i = 0; i < 4; i++){
      const x = bx + i * bw / 4;
      ctx.fillStyle = Math.floor(ang / 180) === i ? col : '#efede6';
      rr(ctx, x + 2, by, bw / 4 - 4, bh, 6); ctx.fill();
      ctx.fillStyle = Math.floor(ang / 180) === i ? '#fff' : C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(names[i], x + bw / 8, by + bh / 2);
    }
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('吸气、压缩、排气靠飞轮惯性完成；做功冲程是唯一对外做功的冲程。', tx, by + bh + 30);
    ctx.fillText('压缩冲程：机械能→内能；做功冲程：内能→机械能。', tx, by + bh + 54);
    $('fb').textContent = '当前：' + st + '｜' + valves + '｜' + conv + '。拖动滑杆观察活塞与气门的变化。';
  } else {
    const eta = S.eta / 100, m = 1, Q = f.q * m, W = Q * eta;
    setStat('a', '热值 q', f.q.toExponential(1).replace('e+', '×10^') + ' J/kg');
    setStat('b', '1 kg 放热', (Q / 1e7).toFixed(2) + '×10⁷ J');
    setStat('c', '有用功 W', (W / 1e7).toFixed(2) + '×10⁷ J');
    setStat('d', '热机效率 η', S.eta + '%');
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('燃料完全燃烧放出的热量（100%）', 24, 34);
    const bx = 24, by = 56, bw = W - 48, bh = 46;
    const segs = [['有用机械功 ' + S.eta + '%', eta, C.teal], ['废气带走约 33%', 0.33, C.red],
                  ['冷却水损失约 25%', 0.25, C.amber], ['摩擦等损失 ' + (42 - S.eta) + '%', 0.42 - eta, C.ink3]];
    let x = bx;
    segs.forEach(s => {
      const w = bw * s[1];
      ctx.fillStyle = s[2]; rr(ctx, x, by, Math.max(0, w - 2), bh, 6); ctx.fill();
      x += w;
    });
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('η = ' + S.eta + '%', bx + bw * eta / 2, by + bh / 2);
    ctx.textAlign = 'left'; ctx.font = "13px 'Noto Sans SC',sans-serif";
    const y = by + bh + 44;
    ctx.fillStyle = C.ink; ctx.fillText('燃料：' + f.n + '（' + f.eng + '）　质量 m = 1 kg', bx, y);
    ctx.fillStyle = C.blue; ctx.fillText('放热 Q = qm = ' + f.q.toExponential(2).replace('e+', '×10^') + ' × 1 = ' + (Q / 1e7).toFixed(2) + '×10⁷ J', bx, y + 30);
    ctx.fillStyle = C.teal; ctx.fillText('有用功 W = ηQ = ' + S.eta + '% × Q = ' + (W / 1e7).toFixed(2) + '×10⁷ J', bx, y + 60);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('η = W有用 / Q放 × 100%；热机效率总小于 100%（能量损失不可避免）。', bx, y + 96);
    ctx.fillStyle = C.ink3;
    ctx.fillText('热值 q 是燃料本身的特性，与质量、是否完全燃烧无关；Q放 = qm（或 qV）。', bx, y + 120);
    $('fb').textContent = f.n + '的热值 q = ' + f.q.toExponential(1).replace('e+', '×10^') + ' J/kg，1 kg 完全燃烧放热 ' + (Q / 1e7).toFixed(2) + '×10⁷ J，效率 ' + S.eta + '% 时有用功 ' + (W / 1e7).toFixed(2) + '×10⁷ J。';
  }
}
''',
    explain=dict(
        principle='四冲程内燃机一个工作循环包括吸气、压缩、做功、排气四个冲程，活塞往复两次、曲轴转两圈，只有做功冲程对外做功。热值 q 表示 1 kg 某种燃料完全燃烧放出的热量，Q放 = qm；热机效率 η = W有用 / Q放 × 100%，总有废气、散热、摩擦等损失，所以 η < 100%。',
        howto='先在「四冲程工作循环」模式拖动曲轴转角滑杆（0°~720°），对照气缸剖面看活塞、两个气门和火花塞的动作；再切到「热值 · 效率」模式，选择汽油/柴油/氢气/煤并拖动效率滑杆，看能量流向条与 W = ηQ 的计算。',
        conclusion='一个循环曲轴转 2 圈、做功 1 次；压缩冲程机械能→内能，做功冲程内能→机械能；热值由燃料种类决定，效率由能量损失决定，两者都不可能是 100%。',
        pitfall='做功冲程不是靠惯性，而是靠高温高压燃气推动活塞；吸气、压缩、排气才靠飞轮惯性。热值 q 的单位是 J/kg（气体也用 J/m³），不要与比热容 c 的 J/(kg·℃) 混淆。效率提升靠减少损失（如废气余热利用），不能靠增大燃料质量。',
    ),
))

# ───────────────────────── 2. 家庭电路与安全用电实验室（九全 第十九章 生活用电）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/初中/家庭电路与安全用电实验室.html',
    title='家庭电路与安全用电实验室', subject='物理', grade='初中', topic='生活用电',
    difficulty='中', priority='A', cognitive='分析',
    desc='切换短路、过载、漏电三种故障，看空气开关与漏电保护器如何跳闸，理解家庭电路的安全设计',
    sub='为什么开关要接在火线上？三孔插座上面那个孔为什么一定要接地？',
    stats=[('a', '电路状态', '正常'), ('b', '干路电流 I', '—'), ('c', '保护装置', '闭合'), ('d', '安全提示', '—')],
    controls=[('buttons', 'fault', '电路状况', [('ok', '正常'), ('short', '短路'), ('overload', '过载'), ('leak', '漏电')], 'ok', 'grid-column:1/-1'),
              ('range', 'n', '同时工作的用电器数量', 1, 6, 1, 3, ' 个')],
    script=r'''
const NAMES = ['照明灯', '电视机', '电饭锅', '电热水壶', '空调', '电暖器'];
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const n = S.n, P = n * 1000, I = P / 220;
  const tripped = S.fault !== 'ok' && (S.fault !== 'leak' || true);
  const yL = 58, yN = 82, yPE = 106, x0 = 60, x1 = W - 30;
  ctx.textBaseline = 'middle';
  // 三条进户线
  ctx.lineWidth = 3;
  ctx.strokeStyle = '#b84040'; ctx.beginPath(); ctx.moveTo(x0, yL); ctx.lineTo(x1, yL); ctx.stroke();
  ctx.strokeStyle = '#2a5c8f'; ctx.beginPath(); ctx.moveTo(x0, yN); ctx.lineTo(x1, yN); ctx.stroke();
  ctx.strokeStyle = '#0f6e56'; ctx.beginPath(); ctx.moveTo(x0, yPE); ctx.lineTo(x1, yPE); ctx.stroke();
  ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillStyle = '#b84040'; ctx.fillText('火线 L', x0 - 6, yL);
  ctx.fillStyle = '#2a5c8f'; ctx.fillText('零线 N', x0 - 6, yN);
  ctx.fillStyle = '#0f6e56'; ctx.fillText('地线 PE', x0 - 6, yPE);
  // 电能表
  ctx.fillStyle = C.surf; ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; rr(ctx, 78, yL - 16, 52, 56, 8); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('电能表', 104, yL + 12);
  // 总开关
  const sx = 150, open = tripped;
  ctx.fillStyle = C.surf; ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; rr(ctx, sx, yL - 12, 34, 44, 6); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = open ? C.red : C.ink; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(sx + 8, yN + 6);
  if(open) ctx.lineTo(sx + 26, yN - 6); else ctx.lineTo(sx + 26, yN + 2);
  ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillText('总开关', sx + 17, yL + 42);
  // 空气开关 / 漏电保护器
  const bx = 198;
  ctx.fillStyle = tripped ? '#fbe9e9' : C.surf; ctx.strokeStyle = tripped ? C.red : C.ink2; ctx.lineWidth = 1.6;
  rr(ctx, bx, yL - 12, 46, 44, 6); ctx.fill(); ctx.stroke();
  ctx.fillStyle = tripped ? C.red : C.ink2; ctx.font = "9.5px 'Noto Sans SC',sans-serif";
  ctx.fillText(S.fault === 'leak' ? '漏电保护器' : '空气开关', bx + 23, yL + 10);
  ctx.fillStyle = C.ink2; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillText(tripped ? '已跳闸' : '闭合', bx + 23, yL + 27);
  // 用电器支路
  const startX = 272, endX = W - 110, step = Math.min(86, (endX - startX) / 6), yb = 150, hh = 44;
  for(let i = 0; i < n; i++){
    const x = startX + i * step + step / 2;
    // 从火线经开关到用电器
    ctx.strokeStyle = '#b84040'; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(x, yL); ctx.lineTo(x, yb - 18); ctx.stroke();
    // 开关符号
    ctx.fillStyle = C.surf; ctx.strokeStyle = C.ink; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.arc(x, yb - 18, 3, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, yb - 18); ctx.lineTo(x + 12, yb - 30); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, yb - 15); ctx.lineTo(x, yb); ctx.stroke();
    // 用电器
    const on = !tripped;
    ctx.fillStyle = on ? C.blueL : '#eeece6'; ctx.strokeStyle = on ? C.blue : C.ink3; ctx.lineWidth = 1.6;
    rr(ctx, x - 24, yb, 48, hh, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = on ? C.blueD : C.ink3; ctx.font = "9.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText(NAMES[i], x, yb + hh / 2);
    ctx.strokeStyle = '#2a5c8f'; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(x, yb + hh); ctx.lineTo(x, yN); ctx.stroke();
  }
  // 三孔插座
  const px = W - 78, py = 178;
  ctx.fillStyle = '#f6f4ef'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; rr(ctx, px - 30, py - 34, 60, 58, 10); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "9.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('三孔插座', px, py - 22);
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(px - 11, py - 4, 3.5, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(px + 11, py - 4, 3.5, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(px, py + 12, 3.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.ink2; ctx.font = "9px 'Noto Sans SC',sans-serif";
  ctx.fillText('左零 右火 上接地', px, py + 36);
  // 故障特效
  if(S.fault === 'short'){
    ctx.strokeStyle = C.red; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(startX + 6, yL); ctx.lineTo(startX + 6, yN); ctx.stroke();
    ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('⚡ 火线与零线直接相连 → 电阻极小 → 电流剧增 → 空气开关立即跳闸', 30, H - 26);
    setStat('a', '短路（跳闸）', C.red); setStat('b', 'I 极大（危险）', C.red); setStat('c', '空气开关跳闸', C.red);
    setStat('d', '严禁用导线直接连接火线与零线', C.red);
    $('fb').textContent = '短路时火线与零线直接接通，电流远超过安全值，空气开关/保险丝会在极短时间内切断电路。';
  } else if(S.fault === 'overload'){
    ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('⚠ 总功率 ' + P + ' W > 安全上限（约 2200 W）→ 干路电流过大 → 空气开关跳闸', 30, H - 26);
    setStat('a', '过载（跳闸）', C.red); setStat('b', I.toFixed(1) + ' A（超过 10 A）', C.red); setStat('c', '空气开关跳闸', C.red);
    setStat('d', '大功率用电器不要同时使用', C.red);
    $('fb').textContent = '同时接入 ' + n + ' 个 1000 W 用电器，总功率 ' + P + ' W，干路电流 I = P/U ≈ ' + I.toFixed(1) + ' A，超过安全值就会过载跳闸。';
  } else if(S.fault === 'leak'){
    ctx.strokeStyle = C.teal; ctx.lineWidth = 2.5; ctx.setLineDash([6, 5]);
    ctx.beginPath(); ctx.moveTo(startX + 40, yb + 10); ctx.lineTo(startX + 40, yPE); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('漏电：火线电流一部分经人体/外壳流入大地 → 火线电流 ≠ 零线电流 → 漏电保护器跳闸', 30, H - 26);
    setStat('a', '漏电（跳闸）', C.teal); setStat('b', '火线电流 ≠ 零线电流', C.teal); setStat('c', '漏电保护器跳闸', C.teal);
    setStat('d', '家用电器外壳必须接地', C.teal);
    $('fb').textContent = '漏电保护器比较火线与零线的电流，差值超过阈值（约 30 mA）就跳闸，比空气开关更灵敏，专门防触电。';
  } else {
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('✓ 电路正常：各用电器并联，互不影响；开关接在火线上，断开后灯头不带电', 30, H - 26);
    setStat('a', '正常', C.teal); setStat('b', I.toFixed(2) + ' A', C.blue); setStat('c', '闭合（正常供电）', C.teal);
    setStat('d', '金属外壳接地、不用湿手碰开关', C.teal);
    $('fb').textContent = n + ' 个用电器并联，总功率约 ' + P + ' W，干路电流 I = P/U = ' + P + ' W ÷ 220 V ≈ ' + I.toFixed(2) + ' A。';
  }
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillText('U = 220 V，每个用电器按 1000 W 估算', W - 24, 28);
}
''',
    explain=dict(
        principle='家庭电路由进户线（火线、零线、地线）、电能表、总开关、保险装置（空气开关/漏电保护器）、用电器和插座组成。各用电器并联，干路电流 I = P总 / U。空气开关在电流过大（短路或过载）时跳闸；漏电保护器检测火线与零线电流之差，有人触电或外壳漏电时跳闸。',
        howto='点选「正常 / 短路 / 过载 / 漏电」观察电路变化，再拖动滑杆改变同时工作的用电器数量，读上方干路电流 I 与保护装置状态。',
        conclusion='短路和过载都会使干路电流过大，由空气开关切断；漏电靠漏电保护器检测电流差切断。开关必须接在火线上，三孔插座左零右火上接地，金属外壳接地。',
        pitfall='保险丝/空气开关不是接在零线上；不能用铜丝代替保险丝。短路是火线与零线不经过用电器直接相连，电阻很小、电流极大；过载是总功率过大但并非短路。发现有人触电应先切断电源或用绝缘物挑开电线，不能直接用手拉。',
    ),
))

# ───────────────────────── 3. 电磁波与信息传递实验室（九全 第二十一章 信息的传递）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/初中/电磁波与信息传递实验室.html',
    title='电磁波与信息传递实验室', subject='物理', grade='初中', topic='信息的传递',
    difficulty='中', priority='B', cognitive='归纳',
    desc='在电磁波谱上移动频率，看波长随之变化，并比较广播、电视、手机、卫星与光纤的传播方式',
    sub='手机信号、Wi-Fi、可见光和 X 光有什么共同点？为什么 5G 要用更高的频率？',
    stats=[('a', '频率 f', '—'), ('b', '波长 λ = c/f', '—'), ('c', '所在波段', '—'), ('d', '典型应用', '—')],
    controls=[('buttons', 'app', '通信方式', [('radio', '无线电广播'), ('tv', '电视'), ('phone', '移动电话'), ('sat', '卫星通信'), ('fiber', '光纤通信')], 'radio', 'grid-column:1/-1'),
              ('range', 'f', '频率（对数刻度）', 0, 100, 1, 35)],
    script=r'''
const APPS = {
  radio: {f:35, n:'无线电广播（调频 FM）', use:'广播电台把声音信号加载到电磁波上发射，收音机接收后还原声音', via:'电磁波（可经电离层反射/直线传播）'},
  tv: {f:39, n:'电视', use:'图像和声音信号一起调制到电磁波上，由电视台发射', via:'电磁波（直线传播，需中继）'},
  phone: {f:47, n:'移动电话（4G/5G）', use:'手机既是发射台又是接收台，靠基站组成蜂窝网络', via:'电磁波（微波，需基站）'},
  sat: {f:50, n:'卫星通信', use:'通信卫星转发微波信号，覆盖范围大、可越洋通信', via:'电磁波（微波，穿透大气层）'},
  fiber: {f:88, n:'光纤通信', use:'把光信号注入光导纤维，经全反射传输，容量大、损耗小', via:'激光（光导纤维内全反射）'}
};
const BANDS = [
  {a:4, b:8, n:'无线电波（长/中/短波）', c:'#2a5c8f'},
  {a:8, b:11.5, n:'微波', c:'#3f7fb5'},
  {a:11.5, b:14.1, n:'红外线', c:'#b84040'},
  {a:14.1, b:14.8, n:'可见光', c:'#e8a33d'},
  {a:14.8, b:16.5, n:'紫外线', c:'#7a5ca8'},
  {a:16.5, b:18.5, n:'X 射线', c:'#0f6e56'},
  {a:18.5, b:20, n:'γ 射线', c:'#6b6860'}
];
function onBtn(g, v){ if(g === 'app'){ const el = $('c_f'); el.value = APPS[v].f; } }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const idx = S.f, logf = 4 + idx * 0.115, f = Math.pow(10, logf), lam = 3e8 / f;
  const band = BANDS.find(b => logf >= b.a && logf < b.b) || BANDS[BANDS.length - 1];
  const ap = APPS[S.app];
  setStat('a', f >= 1e9 ? (f / 1e9).toFixed(2) + ' GHz' : (f >= 1e6 ? (f / 1e6).toFixed(1) + ' MHz' : (f / 1e3).toFixed(1) + ' kHz'));
  setStat('b', lam >= 1 ? lam.toFixed(lam >= 10 ? 1 : 3) + ' m' : (lam * 100 >= 1 ? (lam * 100).toFixed(1) + ' cm' : (lam * 1000).toFixed(1) + ' mm'));
  setStat('c', band.n); setStat('d', ap.n);
  // 波谱条
  const bx = 24, bw = W - 48, by = 44, bh = 34, lo = 4, hi = 15.5;
  BANDS.forEach(b => {
    const xa = bx + (Math.min(b.a, hi) - lo) / (hi - lo) * bw, xb = bx + (Math.min(b.b, hi) - lo) / (hi - lo) * bw;
    if(xb <= xa) return;
    ctx.fillStyle = b.c; ctx.globalAlpha = 0.85; rr(ctx, xa + 1, by, xb - xa - 2, bh, 5); ctx.fill(); ctx.globalAlpha = 1;
  });
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('电磁波谱（按频率由低到高）', bx, 26);
  // 指针
  const mx = bx + (Math.min(logf, hi) - lo) / (hi - lo) * bw;
  ctx.fillStyle = C.ink; ctx.beginPath(); ctx.moveTo(mx, by + bh + 2); ctx.lineTo(mx - 7, by + bh + 14); ctx.lineTo(mx + 7, by + bh + 14); ctx.closePath(); ctx.fill();
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillStyle = C.ink2;
  ctx.fillText('无线电波', bx + bw * 0.16, by + bh + 28);
  ctx.fillText('微波', bx + bw * 0.34, by + bh + 28);
  ctx.fillText('红外线', bx + bw * 0.53, by + bh + 28);
  ctx.fillText('可见光', bx + bw * 0.62, by + bh + 28);
  ctx.fillText('紫外线', bx + bw * 0.72, by + bh + 28);
  ctx.fillText('X 射线', bx + bw * 0.86, by + bh + 28);
  ctx.fillText('γ 射线', bx + bw * 0.97, by + bh + 28);
  // 波形
  const wy = 172, wh = 64;
  ctx.fillStyle = '#f6f4ef'; rr(ctx, 24, wy - 32, W - 48, wh + 44, 10); ctx.fill();
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(34, wy); ctx.lineTo(W - 34, wy); ctx.stroke();
  // 波长显示：按对数压缩到固定几个周期
  const cycles = Math.max(1.2, 4 - (logf - 4) * 0.28);
  ctx.strokeStyle = band.c; ctx.lineWidth = 2.5; ctx.beginPath();
  for(let x = 34; x <= W - 34; x += 2){
    const y = wy + Math.sin((x - 34) / (W - 68) * cycles * Math.PI * 2) * 24;
    x === 34 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
  }
  ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('波速 c = 3×10⁸ m/s（真空中），λ = c / f = 3×10⁸ ÷ ' + f.toExponential(2).replace('e+', '×10^') + ' Hz ≈ ' + (lam >= 1 ? lam.toFixed(3) + ' m' : (lam * 1000).toFixed(2) + ' mm'), 30, wy + 62);
  // 应用信息
  const ty = wy + 108;
  ctx.fillStyle = C.blue; ctx.font = "bold 15px 'Noto Sans SC',sans-serif";
  ctx.fillText('当前通信方式：' + ap.n, 28, ty);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('传播方式：' + ap.via, 28, ty + 26);
  ctx.fillText('应用：' + ap.use, 28, ty + 50);
  ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText('所有电磁波在真空中的速度都等于光速 c；频率越高，波长越短，能量越大。', 28, H - 20);
  $('fb').textContent = '当前频率 ' + (f >= 1e9 ? (f / 1e9).toFixed(2) + ' GHz' : (f / 1e6).toFixed(1) + ' MHz') + '，波长约 ' + (lam >= 1 ? lam.toFixed(3) + ' m' : (lam * 100).toFixed(2) + ' cm') + '，属于' + band.n + '。';
}
''',
    explain=dict(
        principle='变化的电流产生电磁波，电磁波在真空中的传播速度等于光速 c = 3×10⁸ m/s，且 λ = c/f。按频率从低到高，电磁波谱分为无线电波、微波、红外线、可见光、紫外线、X 射线、γ 射线。广播、电视、移动电话、卫星通信都用电磁波传递信息；光纤通信用激光在光导纤维中全反射传输。',
        howto='先点选一种通信方式（自动跳到它的典型频率），再拖动频率滑杆在电磁波谱上移动指针，观察波长读数与波形疏密的变化。',
        conclusion='频率越高波长越短；通信方式不同，使用的波段不同：广播/电视用无线电波，手机/卫星用微波，光纤用光。电磁波既可以在介质中传播，也可以在真空中传播。',
        pitfall='声波不能在真空中传播，电磁波可以；电磁波不是只有无线电波，可见光也是电磁波。波长与频率成反比（λf = c），不是频率越高波长越长。手机通信靠基站和电磁波，不是靠声波。',
    ),
))

# ───────────────────────── 4. 能源与可持续发展实验室（九全 第二十二章 能源与可持续发展）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/初中/能源与可持续发展实验室.html',
    title='能源与可持续发展实验室', subject='物理', grade='初中', topic='能源与可持续发展',
    difficulty='易', priority='B', cognitive='分类',
    desc='点选九种常见能源，看它属于一次/二次能源、可再生/不可再生，并追踪它的能量转化链',
    sub='电能为什么是二次能源？太阳能、风能、核能分别从哪里来？',
    stats=[('a', '当前能源', '煤'), ('b', '分类', '一次能源 · 不可再生'), ('c', '能量转化', '—'), ('d', '优点 / 局限', '—')],
    controls=[('buttons', 'src', '选择能源', [('coal', '煤'), ('oil', '石油'), ('gas', '天然气'), ('hydro', '水能'), ('wind', '风能'), ('solar', '太阳能'), ('nuclear', '核能'), ('geo', '地热能'), ('bio', '生物质能'), ('elec', '电能')], 'coal', 'grid-column:1/-1')],
    script=r'''
const E = {
  coal:{n:'煤', once:true, renew:false, chain:['煤的化学能', '燃烧→内能', '蒸汽→机械能', '发电机→电能'], good:'储量较大、技术成熟、成本较低', bad:'不可再生；燃烧排放 CO₂、SO₂ 和粉尘，污染空气'},
  oil:{n:'石油', once:true, renew:false, chain:['石油的化学能', '燃烧→内能', '内燃机→机械能', '驱动汽车/发电机'], good:'能量密度高、易运输储存，化工原料丰富', bad:'不可再生；燃烧排放尾气，泄漏污染土壤与水源'},
  gas:{n:'天然气', once:true, renew:false, chain:['天然气的化学能', '燃烧→内能', '加热/发电→机械能或电能'], good:'相对清洁（主要成分甲烷），热值较高', bad:'不可再生；仍是化石燃料，燃烧产生 CO₂'},
  hydro:{n:'水能', once:true, renew:true, chain:['水的重力势能', '下落→动能', '水轮机→机械能', '发电机→电能'], good:'可再生、清洁无污染、发电成本低', bad:'受地形和季节影响大；建坝淹没土地、影响生态'},
  wind:{n:'风能', once:true, renew:true, chain:['空气的动能', '风轮机→机械能', '发电机→电能'], good:'可再生、清洁、不消耗燃料', bad:'不稳定、受天气影响；有噪声，占地较大'},
  solar:{n:'太阳能', once:true, renew:true, chain:['太阳辐射能', '集热器→内能 或 光伏板→电能'], good:'可再生、分布广、清洁', bad:'受昼夜、天气影响；能量分散，转换效率有限'},
  nuclear:{n:'核能', once:true, renew:false, chain:['核燃料的核能', '裂变→内能', '蒸汽→机械能', '发电机→电能'], good:'能量密度极大、不排放 CO₂', bad:'铀矿不可再生；有放射性废物与核泄漏风险，投资大'},
  geo:{n:'地热能', once:true, renew:true, chain:['地球内部的内能', '蒸汽/热水→机械能或内能', '发电机→电能或直接供暖'], good:'可再生、利用稳定、受天气影响小', bad:'受地质条件限制，开发成本较高'},
  bio:{n:'生物质能', once:true, renew:true, chain:['植物储存的化学能', '燃烧/发酵→内能或燃气', '机械能或电能'], good:'可再生、可制沼气/乙醇，废物利用', bad:'大规模种植占用土地；燃烧仍会产生烟尘和 CO₂'},
  elec:{n:'电能', once:false, renew:false, chain:['煤/水/风/核等一次能源', '发电厂→电能', '用电器→内能/机械能/光能'], good:'方便输送、使用清洁、易于转化为其他形式能量', bad:'属于二次能源；是否清洁取决于发电方式'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const e = E[S.src];
  setStat('a', e.n, C.blue); setStat('b', (e.once ? '一次能源' : '二次能源') + ' · ' + (e.once ? (e.renew ? '可再生' : '不可再生') : '由一次能源转化'), e.once ? (e.renew ? C.teal : C.amber) : C.blue);
  setStat('c', e.chain.join(' → ')); setStat('d', '优：' + e.good + '；限：' + e.bad);
  // 分类矩阵
  const mx = 24, my = 46, cw = Math.min((W - 48) * 0.46, 330), ch = 86;
  ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('能源分类（一次/二次 × 可再生/不可再生）', mx, 26);
  ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  const quads = [
    {t:'一次能源 · 可再生', x:0, y:0, c:C.tealL, col:C.teal, items:['水能、风能、太阳能', '地热能、生物质能'], hit: e.once && e.renew},
    {t:'一次能源 · 不可再生', x:1, y:0, c:C.amberL, col:C.amber, items:['煤、石油、天然气', '核能（铀矿）'], hit: e.once && !e.renew}
  ];
  quads.forEach(q => {
    const x = mx + q.x * (cw + 12), y = my + q.y * ch;
    ctx.fillStyle = q.c; rr(ctx, x, y, cw, ch, 10); ctx.fill();
    if(q.hit){ ctx.strokeStyle = q.col; ctx.lineWidth = 2.5; rr(ctx, x, y, cw, ch, 10); ctx.stroke(); }
    ctx.fillStyle = q.hit ? q.col : C.ink; ctx.font = "bold 12.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText(q.t, x + cw / 2, y + 20);
    ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink2;
    q.items.forEach((it, i) => ctx.fillText(it, x + cw / 2, y + 44 + i * 19));
  });
  // 第二行：二次能源
  const y2 = my + ch + 12;
  ctx.fillStyle = C.blueL; rr(ctx, mx, y2, cw * 2 + 12, 58, 10); ctx.fill();
  if(!e.once){ ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; rr(ctx, mx, y2, cw * 2 + 12, 58, 10); ctx.stroke(); }
  ctx.fillStyle = !e.once ? C.blueD : C.ink; ctx.font = "bold 12.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText('二次能源（由一次能源转化而来）', mx + cw + 6, y2 + 18);
  ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('电能、汽油、柴油、沼气、焦炭……', mx + cw + 6, y2 + 40);
  // 右侧：能量转化链
  const rx = mx + cw * 2 + 36, rw = W - rx - 24;
  if(rw > 120){
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText(e.n + ' 的能量转化链', rx, 26);
    e.chain.forEach((s, i) => {
      const y = 42 + i * 42;
      ctx.fillStyle = i === e.chain.length - 1 ? C.tealL : C.blueL;
      rr(ctx, rx, y, rw, 28, 8); ctx.fill();
      ctx.fillStyle = i === e.chain.length - 1 ? C.teal : C.blueD; ctx.font = "bold 11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText(s, rx + 10, y + 14);
      if(i < e.chain.length - 1) arrow(ctx, rx + rw / 2, y + 29, rx + rw / 2, y + 41, C.ink3, 1.8, 6);
    });
  }
  // 底部优缺点
  const by = y2 + 88;
  ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('优点：' + e.good, 24, by);
  ctx.fillStyle = C.red; ctx.font = "12px 'Noto Sans SC',sans-serif";
  ctx.fillText('局限：' + e.bad, 24, by + 22);
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('按获取方式分一次能源和二次能源；按能否在短期内从自然界得到补充分可再生能源和不可再生能源。', 24, H - 16);
  $('fb').textContent = e.n + '属于' + (e.once ? '一次能源' : '二次能源') + '、' + (e.once ? (e.renew ? '可再生' : '不可再生') : '由一次能源转化') + '；' + e.chain.join(' → ') + '。';
}
''',
    explain=dict(
        principle='一次能源是直接从自然界获得的能源（煤、石油、天然气、水能、风能、太阳能、核能、地热能、生物质能）；二次能源是由一次能源转化而来的能源（电能、汽油、柴油、沼气等）。可再生能源能在自然界不断得到补充（水能、风能、太阳能等），化石能源和核燃料不可再生。',
        howto='点选上方任意一种能源，看分类象限高亮位置、右侧能量转化链和底部优缺点；重点比较“一次能源/二次能源”和“可再生/不可再生”两对概念。',
        conclusion='煤、石油、天然气、核能是一次能源且不可再生；水能、风能、太阳能、地热能、生物质能是一次能源且可再生；电能是二次能源。能量转化遵循能量守恒定律，但能量品质会降低。',
        pitfall='电能是二次能源，不是一次能源；“可再生”与“清洁”不是同一个概念——生物质能可再生但燃烧有污染，核能清洁但不属可再生。核能不是“新能源”里可再生的那一类。',
    ),
))
