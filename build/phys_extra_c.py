# -*- coding: utf-8 -*-
"""物理 · 补齐（三）：高中选必二第四、五章；选必三第一、三、五章。"""
import mini

TOOLS = []

# ───────────────────────── 1. 电磁振荡与电磁波实验室（选必二 第四章）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/电磁振荡与电磁波实验室.html',
    title='电磁振荡与电磁波实验室', subject='物理', grade='高中', topic='电磁振荡与电磁波',
    difficulty='中', priority='A', cognitive='分解',
    desc='调节电感 L 与电容 C，看 LC 振荡周期、频率、波长与电场能/磁场能的交替变化',
    sub='LC 回路中电荷和电流为什么此消彼长？发射的电磁波波长由什么决定？',
    stats=[('a', '周期 T = 2π√(LC)', '—'), ('b', '频率 f = 1/T', '—'), ('c', '波长 λ = c/f', '—'), ('d', '当前能量', '—')],
    controls=[('range', 'L', '电感 L', 1, 100, 1, 10, ' mH'),
              ('range', 'C', '电容 C', 1, 100, 1, 10, ' μF'),
              ('range', 't', '振荡相位（一个周期内）', 0, 100, 1, 20, '%')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const L = S.L * 1e-3, Cc = S.C * 1e-6, T = 2 * Math.PI * Math.sqrt(L * Cc), f = 1 / T, lam = 3e8 / f;
  const ph = S.t / 100 * Math.PI * 2, q = Math.cos(ph), i = -Math.sin(ph);
  const eE = q * q, eB = i * i;
  setStat('a', (T * 1e6).toFixed(2) + ' μs', C.blue);
  setStat('b', f >= 1e6 ? (f / 1e6).toFixed(2) + ' MHz' : (f / 1e3).toFixed(1) + ' kHz', C.blue);
  setStat('c', lam >= 1000 ? (lam / 1000).toFixed(2) + ' km' : lam.toFixed(1) + ' m', C.teal);
  setStat('d', eE >= eB ? '电场能为主（q 最大时电流为 0）' : '磁场能为主（i 最大时电荷为 0）', C.amber);
  // 左：LC 回路
  const cx = Math.min(W * 0.24, 200), cy = 150, r = 62;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx - 50, cy - r); ctx.lineTo(cx - 50, cy + r); ctx.lineTo(cx - 18, cy + r); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 18, cy + r - 14); ctx.lineTo(cx - 18, cy + r + 14); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 8, cy + r - 14); ctx.lineTo(cx - 8, cy + r + 14); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 8, cy + r); ctx.lineTo(cx + 40, cy + r); ctx.stroke();
  // 线圈
  for(let k = 0; k < 4; k++){
    ctx.beginPath(); ctx.arc(cx + 48 + k * 16, cy + r, 8, Math.PI, 0, true); ctx.stroke();
  }
  ctx.beginPath(); ctx.moveTo(cx + 112, cy + r); ctx.lineTo(cx + 130, cy + r); ctx.lineTo(cx + 130, cy - r); ctx.lineTo(cx - 50, cy - r); ctx.stroke();
  // 电容电荷
  ctx.fillStyle = q >= 0 ? C.red : C.blue; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText(q >= 0 ? '+q' : '−q', cx - 26, cy + r - 22);
  ctx.fillStyle = q >= 0 ? C.blue : C.red;
  ctx.fillText(q >= 0 ? '−q' : '+q', cx - 6, cy + r + 24);
  // 电流方向
  const dir = i >= 0 ? 1 : -1;
  arrow(ctx, cx + 70, cy - r + 14, cx + 70 + dir * 28, cy - r + 14, C.teal, 2, 7);
  ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.fillText('i', cx + 70, cy - r - 4);
  ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('L = ' + S.L + ' mH', cx + 40, cy + r + 34);
  ctx.fillText('C = ' + S.C + ' μF', cx - 30, cy + r + 46);
  // 右：q(t)、i(t) 曲线
  const gx = Math.max(W * 0.42, 300), gy = 60, gw = W - gx - 30, gh = 120;
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(gx, gy + gh / 2); ctx.lineTo(gx + gw, gy + gh / 2); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.stroke();
  const wave = (fn, col, lw) => {
    ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.beginPath();
    for(let k = 0; k <= gw; k += 2){
      const y = gy + gh / 2 - fn(k / gw * Math.PI * 2) * gh * 0.42;
      k === 0 ? ctx.moveTo(gx + k, y) : ctx.lineTo(gx + k, y);
    }
    ctx.stroke();
  };
  wave(a => Math.cos(a), C.blue, 2.2);
  wave(a => -Math.sin(a), C.teal, 2.2);
  // 动点
  const px = gx + gw * S.t / 100;
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(px, gy + gh / 2 - q * gh * 0.42, 4.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(px, gy + gh / 2 - i * gh * 0.42, 4.5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.blue; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('q（电荷，蓝）', gx, gy - 8);
  ctx.fillStyle = C.teal; ctx.fillText('i（电流，青）', gx + 110, gy - 8);
  ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('q 与 i 相位差 90°：电荷最大时电流为 0，电荷为 0 时电流最大', gx, gy + gh + 22);
  // 能量条
  const by = 268, bw = W - 80, bx = 40;
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('能量转化（电场能 ⇌ 磁场能，总量守恒）', bx, by - 10);
  ctx.fillStyle = C.blue; rr(ctx, bx, by, bw * eE, 22, 5); ctx.fill();
  ctx.fillStyle = C.teal; rr(ctx, bx + bw * eE, by, bw * eB, 22, 5); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  if(eE > 0.15) ctx.fillText('电场能 ' + (eE * 100).toFixed(0) + '%', bx + bw * eE / 2, by + 11);
  if(eB > 0.15) ctx.fillText('磁场能 ' + (eB * 100).toFixed(0) + '%', bx + bw * eE + bw * eB / 2, by + 11);
  $('fb').textContent = 'L = ' + S.L + ' mH、C = ' + S.C + ' μF → T = 2π√(LC) ≈ ' + (T * 1e6).toFixed(2) + ' μs，f ≈ ' + (f >= 1e6 ? (f / 1e6).toFixed(2) + ' MHz' : (f / 1e3).toFixed(1) + ' kHz') + '，对应电磁波波长 λ = c/f ≈ ' + (lam >= 1000 ? (lam / 1000).toFixed(2) + ' km' : lam.toFixed(1) + ' m') + '。';
}
''',
    explain=dict(
        principle='LC 振荡回路中，电容器的电场能与线圈的磁场能相互转化，电荷 q 与电流 i 都按正弦规律变化且相位差 90°。振荡周期 T = 2π√(LC)，频率 f = 1/(2π√(LC))；振荡电路向外辐射电磁波，波长 λ = c/f（c = 3×10⁸ m/s）。',
        howto='拖动 L、C 滑杆看周期、频率、波长读数变化；再拖动相位滑杆，看电容器极板电荷、电流方向以及 q(t)、i(t) 动点与电场能/磁场能比例的变化。',
        conclusion='L、C 越大，周期越长、频率越低、波长越长；电场能最大时磁场能为零，反之亦然，两者之和守恒；要发射波长较长的电磁波，需要较大的 L 或 C。',
        pitfall='q 最大时电流为 0（不是最大）；电流最大时电容器电荷为 0、电场能为 0；电磁振荡的频率由 LC 决定，与电荷量大小无关；λ = c/f 中的 c 是电磁波速度，不是电荷速度。',
    ),
))

# ───────────────────────── 2. 传感器实验室（选必二 第五章 传感器）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/传感器实验室.html',
    title='传感器实验室', subject='物理', grade='高中', topic='传感器',
    difficulty='中', priority='B', cognitive='比较',
    desc='点选光敏、热敏、压敏、霍尔、电容式传感器，拖动外界条件看电阻或电压输出曲线与典型应用',
    sub='路灯天黑自动亮、电子秤称重、手机屏幕触控——它们分别用了什么传感器？',
    stats=[('a', '传感器', '光敏电阻'), ('b', '输入量', '—'), ('c', '输出 / 电阻', '—'), ('d', '典型应用', '—')],
    controls=[('buttons', 'type', '传感器类型', [('light', '光敏电阻'), ('heat', '热敏电阻'), ('force', '压敏电阻'), ('hall', '霍尔元件'), ('cap', '电容式位移')], 'light', 'grid-column:1/-1'),
              ('range', 'x', '外界条件（光照 / 温度 / 压力 / 磁场 / 位移）', 0, 100, 1, 50, '%')],
    script=r'''
const TYPES = {
  light:{n:'光敏电阻', inName:'光照强度', unit:'%', outName:'电阻 R', app:'光控路灯、光电计数器、照相机测光',
         f:x => 1000 * Math.exp(-x / 22), yUnit:'Ω', yFmt:v => v >= 100 ? v.toFixed(0) + ' Ω' : v.toFixed(1) + ' Ω', yMax:1000,
         note:'光照越强，电阻越小（半导体载流子增多，导电性增强）'},
  heat:{n:'热敏电阻（NTC）', inName:'温度', unit:'%', outName:'电阻 R', app:'电子体温计、温控风扇、火灾报警器',
        f:x => 1000 * Math.exp(-(x - 20) / 20), yUnit:'Ω', yFmt:v => v.toFixed(0) + ' Ω', yMax:2200,
        note:'温度升高，电阻减小（负温度系数）；还有正温度系数 PTC 型'},
  force:{n:'压敏电阻', inName:'压力', unit:'%', outName:'电阻 R', app:'电子秤、压力报警器、触摸按键',
         f:x => 520 - 4.2 * x, yUnit:'Ω', yFmt:v => v.toFixed(0) + ' Ω', yMax:600,
         note:'压力越大，电阻越小（受压后接触电阻减小）'},
  hall:{n:'霍尔元件', inName:'磁感应强度 B', unit:'%', outName:'霍尔电压 U_H', app:'无接触开关、转速测量、电流传感器',
        f:x => 0.005 * x, yUnit:'V', yFmt:v => (v * 1000).toFixed(0) + ' mV', yMax:0.55,
        note:'U_H = kIB/d，霍尔电压与磁感应强度成正比（线性）'},
  cap:{n:'电容式位移传感器', inName:'极板间距 d（位移）', unit:'%', outName:'电容 C', app:'手机触摸屏、微位移测量、液位计',
       f:x => 20 / (0.4 + x * 0.012), yUnit:'pF', yFmt:v => v.toFixed(1) + ' pF', yMax:50,
       note:'C = εS/(4πkd)，极板间距越小（或正对面积越大），电容越大'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const t = TYPES[S.type], x = S.x, val = t.f(x);
  setStat('a', t.n, C.blue); setStat('b', t.inName + ' ' + x + t.unit);
  setStat('c', t.yFmt(val), C.teal); setStat('d', t.app);
  // 坐标图
  const gx = 66, gy = 50, gw = Math.min(W * 0.56, 480), gh = 200;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText(t.outName + ' — ' + t.inName + ' 特性曲线', gx, 26);
  const mapY = v => gy + gh - Math.max(0, Math.min(v / t.yMax, 1.05)) * gh;
  // 网格
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3;
  for(let k = 0; k <= 4; k++){
    const yy = gy + gh * k / 4;
    ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(gx, yy); ctx.lineTo(gx + gw, yy); ctx.stroke();
    ctx.textAlign = 'right'; ctx.fillText(t.yFmt(t.yMax * (1 - k / 4)), gx - 6, yy);
  }
  for(let k = 0; k <= 4; k++){
    const xx = gx + gw * k / 4;
    ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(xx, gy); ctx.lineTo(xx, gy + gh); ctx.stroke();
    ctx.textAlign = 'center'; ctx.fillText((k * 25) + '', xx, gy + gh + 14);
  }
  ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
  ctx.fillText(t.inName + '（' + t.unit + '）', gx + gw / 2, gy + gh + 30);
  // 曲线
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4; ctx.beginPath();
  for(let k = 0; k <= 100; k++){
    const xx = gx + gw * k / 100, yy = mapY(t.f(k));
    k === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();
  // 动点
  const px = gx + gw * x / 100, py = mapY(val);
  ctx.setLineDash([4, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, gy + gh); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(gx, py); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
  // 右侧电路 + 应用
  const rx = gx + gw + 28, rw = W - rx - 20;
  if(rw > 130){
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('工作电路', rx, 34);
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
    ctx.strokeRect(rx, 52, Math.min(rw, 190), 82);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; rr(ctx, rx + 20, 72, 62, 40, 6); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.font = "bold 10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('传感器', rx + 51, 92);
    ctx.fillStyle = C.ink2; ctx.font = "10.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('→ 转换电路', rx + 112, 92);
    ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('输出信号：', rx, 168);
    ctx.fillStyle = C.teal; ctx.font = "bold 15px 'Noto Sans SC',sans-serif";
    ctx.fillText(t.yFmt(val), rx, 192);
    ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('应用：' + t.app, rx, 222);
  }
  // 说明
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(t.note, 28, 290);
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('传感器 = 敏感元件 + 转换电路：把光、热、力、磁、位移等非电学量转换为电压、电流等电学量。', 28, H - 16);
  $('fb').textContent = t.n + '：' + t.inName + '为 ' + x + t.unit + ' 时，' + t.outName + ' = ' + t.yFmt(val) + '；' + t.note + '。';
}
''',
    explain=dict(
        principle='传感器是把非电学量（光、温度、压力、磁感应强度、位移等）转换为电学量的装置，一般由敏感元件和转换电路组成。光敏电阻：光照增强电阻减小；NTC 热敏电阻：温度升高电阻减小；压敏电阻：压力增大电阻减小；霍尔元件：U_H = kIB/d，与 B 成正比；电容式传感器：C = εS/(4πkd)。',
        howto='点选五种传感器，拖动外界条件滑杆，看特性曲线上动点的移动与右侧输出电压/电阻读数，并对照下方说明与应用。',
        conclusion='传感器把非电学量转成电学量，便于测量、显示和自动控制；不同传感器的特性曲线不同：光敏、热敏（NTC）、压敏电阻都是“外界量越大电阻越小”，霍尔电压与 B 线性正比，电容随极板间距增大而减小。',
        pitfall='热敏电阻有 NTC（负温度系数）和 PTC（正温度系数）两类，本实验是 NTC；霍尔元件输出的是电压不是电阻；电容式传感器 C 与 d 成反比而不是正比；传感器本身只是转换元件，实际使用还需要转换电路把信号变成标准电压/电流。',
    ),
))

# ───────────────────────── 3. 分子动理论实验室（选必三 第一章 分子动理论）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/分子动理论实验室.html',
    title='分子动理论实验室', subject='物理', grade='高中', topic='分子动理论',
    difficulty='中', priority='A', cognitive='分解',
    desc='在分子热运动、布朗运动、分子间作用力、气体压强四种视图间切换，调节温度与分子间距看微观图像的变化',
    sub='温度越高分子运动越剧烈吗？分子间引力与斥力为什么同时存在？',
    stats=[('a', '当前视图', '分子热运动'), ('b', '温度 T', '300 K'), ('c', '分子间距 r', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'mode', '视图', [('motion', '分子热运动'), ('brown', '布朗运动'), ('force', '分子间作用力'), ('pressure', '气体压强')], 'motion', 'grid-column:1/-1'),
              ('range', 'T', '温度 T', 200, 600, 10, 300, ' K'),
              ('range', 'r', '分子间距 r / r₀（分子力视图）', 0.8, 3, 0.05, 1.2)],
    script=r'''
function rnd(i){ const v = Math.sin(i * 12.9898 + 4.1414) * 43758.5453; return v - Math.floor(v); }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const T = S.T, r = S.r, sp = Math.sqrt(T / 300);
  ctx.textBaseline = 'middle';
  if(S.mode === 'motion' || S.mode === 'pressure'){
    setStat('a', S.mode === 'motion' ? '分子热运动' : '气体压强', C.blue);
    setStat('b', T + ' K');
    setStat('c', '—');
    setStat('d', '温度是分子平均动能的标志', C.teal);
    // 容器
    const bx = 60, by = 54, bw = Math.min(W * 0.5, 340), bh = 210;
    ctx.fillStyle = '#f6f4ef'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; rr(ctx, bx, by, bw, bh, 10); ctx.fill(); ctx.stroke();
    const n = S.mode === 'motion' ? 34 : 46;
    for(let k = 0; k < n; k++){
      const x = bx + 14 + rnd(k) * (bw - 28), y = by + 14 + rnd(k + 100) * (bh - 28);
      const vx = (rnd(k + 200) - 0.5) * 22 * sp, vy = (rnd(k + 300) - 0.5) * 22 * sp;
      ctx.fillStyle = S.mode === 'pressure' ? (k % 3 === 0 ? C.amber : C.blue) : C.blue;
      ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = S.mode === 'pressure' ? 'rgba(184,64,64,.55)' : 'rgba(42,92,143,.55)'; ctx.lineWidth = 1.4;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + vx, y + vy); ctx.stroke();
    }
    if(S.mode === 'pressure'){
      // 碰撞壁面的压力示意
      for(let k = 0; k < 7; k++){
        const x = bx + 30 + k * (bw - 60) / 6;
        arrow(ctx, x, by + 18, x, by + 2, C.red, 1.6, 6);
      }
      ctx.fillStyle = C.red; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('大量分子频繁碰撞器壁 → 产生压强 p ∝ nT（分子数密度 × 温度）', 28, 36);
    } else {
      ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      ctx.fillText('分子永不停息地做无规则热运动；温度越高，箭头越长，运动越剧烈', 28, 36);
    }
    // 右侧说明
    const rx = bx + bw + 34, rw = W - rx - 24;
    if(rw > 110){
      ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
      ctx.fillText(S.mode === 'motion' ? '分子动理论三要点' : '气体压强的微观解释', rx, 70);
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
      const lines = S.mode === 'motion' ? ['① 物质由大量分子组成', '② 分子永不停息地做无规则运动', '③ 分子之间同时存在引力和斥力', '', '扩散现象和布朗运动都说明', '分子在不停地运动。'] :
        ['① 气体分子频繁碰撞器壁', '② 单位面积碰撞次数越多、', '　每次撞击越猛烈，压强越大', '③ 温度升高 → 撞击更猛烈', '　体积减小 → 密度增大', '', 'p 由分子数密度和温度决定'];
      lines.forEach((s, i) => ctx.fillText(s, rx, 100 + i * 24));
    }
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('分子平均动能 ∝ T（绝对温度）：T 升高，平均动能增大。', 28, H - 16);
    $('fb').textContent = '温度 T = ' + T + ' K 时，分子平均动能约为 300 K 时的 ' + (T / 300).toFixed(2) + ' 倍，分子热运动更剧烈。';
  } else if(S.mode === 'brown'){
    setStat('a', '布朗运动', C.blue); setStat('b', T + ' K'); setStat('c', '—');
    setStat('d', '布朗运动是分子热运动的间接反映', C.teal);
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('悬浮微粒受周围液体分子不平衡撞击而做无规则运动（温度越高、微粒越小越明显）', 28, 36);
    const bx = 70, by = 60, bw = W - 140, bh = 210;
    ctx.fillStyle = '#f6f4ef'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; rr(ctx, bx, by, bw, bh, 10); ctx.fill(); ctx.stroke();
    // 随机折线路径（确定性伪随机，步长随温度增大）
    let x = bx + bw * 0.3, y = by + bh * 0.5;
    ctx.strokeStyle = C.blue; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(x, y);
    const pts = [];
    for(let k = 0; k < 70; k++){
      const a = rnd(k + 7) * Math.PI * 2, len = (4 + rnd(k + 77) * 16) * sp;
      x = Math.max(bx + 12, Math.min(bx + bw - 12, x + Math.cos(a) * len));
      y = Math.max(by + 12, Math.min(by + bh - 12, y + Math.sin(a) * len));
      ctx.lineTo(x, y);
      if(k % 9 === 0) pts.push([x, y, k]);
    }
    ctx.stroke();
    pts.forEach(p => {
      ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.arc(p[0], p[1], 4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    });
    ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(x, y, 5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('图中记录的是每隔 30 s 微粒的位置连线（不是运动轨迹）', 28, H - 16);
    $('fb').textContent = '温度 T = ' + T + ' K：温度越高，液体分子运动越剧烈，对微粒的撞击越不平衡，布朗运动越明显；微粒越小，布朗运动也越明显。';
  } else {
    // 分子力 F-r 曲线
    setStat('a', '分子间作用力', C.blue); setStat('b', T + ' K');
    setStat('c', 'r = ' + r.toFixed(2) + ' r₀', C.blue);
    let state, col;
    if(r < 0.999){ state = '斥力为主（合力表现为斥力）'; col = C.red; }
    else if(r < 1.001){ state = '引力 = 斥力，合力为 0（平衡位置）'; col = C.teal; }
    else { state = '引力为主（合力表现为引力）'; col = C.blue; }
    setStat('d', state, col);
    const gx = 70, gy = 60, gw = Math.min(W * 0.52, 420), gh = 190, cy = gy + gh * 0.62;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(gx, cy); ctx.lineTo(gx + gw, cy); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.stroke();
    ctx.fillStyle = C.ink2; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('r →', gx + gw - 12, cy + 16);
    ctx.fillText('F', gx - 18, gy + 6);
    ctx.fillText('斥力', gx + gw * 0.92, gy + 14); ctx.fillText('引力', gx + gw * 0.92, gy + gh - 14);
    // 斥力、引力曲线
    const xOf = rr => gx + gw * (rr - 0.8) / 2.2;
    ctx.strokeStyle = 'rgba(184,64,64,.5)'; ctx.lineWidth = 1.5; ctx.beginPath();
    for(let k = 0; k <= 200; k++){ const rr2 = 0.8 + 2.2 * k / 200; const f = 1 / Math.pow(rr2, 12); const yy = cy - Math.min(f, 8) * 12; k === 0 ? ctx.moveTo(xOf(rr2), yy) : ctx.lineTo(xOf(rr2), yy); }
    ctx.stroke();
    ctx.strokeStyle = 'rgba(42,92,143,.5)'; ctx.beginPath();
    for(let k = 0; k <= 200; k++){ const rr2 = 0.8 + 2.2 * k / 200; const f = 1 / Math.pow(rr2, 6); const yy = cy + Math.min(f, 8) * 12; k === 0 ? ctx.moveTo(xOf(rr2), yy) : ctx.lineTo(xOf(rr2), yy); }
    ctx.stroke();
    // 合力曲线（Lennard-Jones 型）
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2.6; ctx.beginPath();
    for(let k = 0; k <= 240; k++){
      const rr2 = 0.8 + 2.2 * k / 240;
      const f = Math.pow(1 / rr2, 13) - Math.pow(1 / rr2, 7);
      const yy = cy - Math.max(-3, Math.min(4, f * 2.2)) * 14;
      k === 0 ? ctx.moveTo(xOf(rr2), yy) : ctx.lineTo(xOf(rr2), yy);
    }
    ctx.stroke();
    // r0 标记
    ctx.setLineDash([5, 4]); ctx.strokeStyle = C.teal; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(xOf(1), gy); ctx.lineTo(xOf(1), gy + gh); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.teal; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('r₀', xOf(1), gy + gh + 14);
    // 当前点
    const fr = Math.pow(1 / r, 13) - Math.pow(1 / r, 7);
    const yy2 = cy - Math.max(-3, Math.min(4, fr * 2.2)) * 14;
    ctx.fillStyle = col; ctx.beginPath(); ctx.arc(xOf(r), yy2, 6, 0, Math.PI * 2); ctx.fill();
    // 右侧说明
    const rx = gx + gw + 28, rw = W - rx - 20;
    if(rw > 120){
      ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
      ctx.fillText('分子力随距离的变化', rx, 70);
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
      const lines = ['r < r₀：斥力 > 引力，合力为斥力', 'r = r₀：引力 = 斥力，合力为 0', 'r > r₀：引力 > 斥力，合力为引力', 'r > 10r₀：分子力可忽略不计', '', '分子势能：r = r₀ 时最小'];
      lines.forEach((s, i) => ctx.fillText(s, rx, 100 + i * 24));
    }
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('引力和斥力都随距离增大而减小，但斥力减小得更快；合力曲线在 r₀ 处过零点。', 28, H - 16);
    $('fb').textContent = 'r = ' + r.toFixed(2) + ' r₀ 时，' + state + '；分子在 r₀ 处势能最小、最稳定。';
  }
}
''',
    explain=dict(
        principle='分子动理论：物体由大量分子组成；分子永不停息地做无规则热运动（温度越高越剧烈，温度是分子平均动能的标志）；分子间同时存在引力和斥力，都随距离增大而减小，斥力减小得更快，合力在 r = r₀ 时为 0。布朗运动是悬浮微粒的无规则运动，是液体分子无规则运动的间接反映。气体压强是大量分子频繁碰撞器壁产生的，p ∝ nT。',
        howto='点选四种视图：分子热运动看温度对分子速度箭头的影响；布朗运动看折线路径的剧烈程度；分子间作用力拖动 r 滑杆看合力曲线上的动点与状态；气体压强看分子碰撞器壁。',
        conclusion='温度是分子平均动能的标志；r < r₀ 表现为斥力、r > r₀ 表现为引力、r = r₀ 平衡且势能最小；布朗运动不是分子的运动，而是微粒的运动；压强由分子数密度和温度共同决定。',
        pitfall='布朗运动是悬浮微粒的运动，不是液体分子的运动；分子力曲线中 r 很大时合力趋近于 0，不是“只有引力”；温度升高，分子平均动能增大，但不是每个分子速率都增大；扩散现象是分子运动，布朗运动是微粒运动，两者都间接或直接说明分子在运动。',
    ),
))

# ───────────────────────── 4. 热力学定律实验室（选必三 第三章 热力学定律）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/热力学定律实验室.html',
    title='热力学定律实验室', subject='物理', grade='高中', topic='热力学定律',
    difficulty='中', priority='A', cognitive='分解',
    desc='调节吸放热 Q 与做功 W，实时计算内能变化 ΔU = Q + W；再看热机效率与第二定律的方向性',
    sub='气体吸收热量，内能一定增加吗？热机效率为什么不可能达到 100%？',
    stats=[('a', '热量 Q', '—'), ('b', '做功 W', '—'), ('c', '内能变化 ΔU', '—'), ('d', '过程判断', '—')],
    controls=[('buttons', 'mode', '视图', [('first', '热力学第一定律'), ('engine', '热机效率'), ('second', '第二定律')], 'first', 'grid-column:1/-1'),
              ('range', 'Q', '吸热 Q（负值表示放热）', -50, 100, 5, 30, ' J'),
              ('range', 'W', '外界对气体做功 W（负值表示气体对外做功）', -50, 100, 5, 20, ' J'),
              ('range', 'T2', '低温热源温度 T₂（高温 T₁ = 800 K）', 200, 600, 10, 300, ' K')],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const Q = S.Q, Wk = S.W, dU = Q + Wk;
  ctx.textBaseline = 'middle';
  if(S.mode === 'first'){
    setStat('a', Q + ' J', Q >= 0 ? C.blue : C.amber);
    setStat('b', Wk + ' J', Wk >= 0 ? C.blue : C.amber);
    setStat('c', (dU >= 0 ? '+' : '') + dU + ' J', dU >= 0 ? C.red : C.blue);
    const judge = (Q > 0 ? '吸热' : Q < 0 ? '放热' : '不吸不放') + '、' + (Wk > 0 ? '外界做功' : Wk < 0 ? '对外做功' : '不做功') + ' → ' + (dU > 0 ? '内能增加、温度升高' : dU < 0 ? '内能减少、温度降低' : '内能不变');
    setStat('d', judge, C.ink2);
    // 气缸
    const cx = W * 0.3, top = 70, cw = 130, ch = 170;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(cx - cw / 2, top); ctx.lineTo(cx - cw / 2, top + ch); ctx.lineTo(cx + cw / 2, top + ch); ctx.lineTo(cx + cw / 2, top); ctx.stroke();
    ctx.fillStyle = 'rgba(42,92,143,.14)'; ctx.fillRect(cx - cw / 2 + 2, top + 2, cw - 4, ch - 30);
    ctx.fillStyle = '#9aa0a6'; rr(ctx, cx - cw / 2 + 2, top + 4, cw - 4, 26, 4); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('活塞', cx, top + 17);
    // 热量箭头
    if(Q !== 0) arrow(ctx, cx - cw / 2 - 70, top + ch - 50, cx - cw / 2 - 10, top + ch - 50, Q > 0 ? C.red : C.amber, 3, 9);
    ctx.fillStyle = Q >= 0 ? C.red : C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
    ctx.fillText('Q = ' + Q + ' J（' + (Q > 0 ? '吸热' : Q < 0 ? '放热' : '无热交换') + '）', cx - cw / 2 - 14, top + ch - 72);
    // 做功箭头
    if(Wk !== 0) arrow(ctx, cx, top + (Wk > 0 ? 46 : 34), cx, top + (Wk > 0 ? 76 : 8), Wk > 0 ? C.blue : C.teal, 3, 9);
    ctx.fillStyle = C.blue; ctx.textAlign = 'left';
    ctx.fillText('W = ' + Wk + ' J（' + (Wk > 0 ? '外界对气体做功' : Wk < 0 ? '气体对外做功' : '不做功') + '）', cx + cw / 2 + 16, top + 44);
    // 公式与能量条
    const rx = cx + cw / 2 + 16, rw = W - rx - 24;
    ctx.font = "bold 14px 'Noto Sans SC',sans-serif";
    ctx.fillText('ΔU = Q + W', rx, top + 90);
    ctx.fillStyle = C.ink2; ctx.font = "13px 'Noto Sans SC',sans-serif";
    ctx.fillText('= ' + Q + ' + (' + Wk + ') = ' + dU + ' J', rx, top + 116);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('符号规定：吸热 Q > 0、放热 Q < 0；', rx, top + 148);
    ctx.fillText('外界对气体做功 W > 0、气体对外做功 W < 0', rx, top + 168);
    ctx.fillText('理想气体内能只由温度决定：ΔU > 0 温度升高', rx, top + 188);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('热力学第一定律是能量守恒定律在热现象中的具体表达：ΔU = Q + W。', 28, H - 16);
    $('fb').textContent = 'Q = ' + Q + ' J，W = ' + Wk + ' J，ΔU = Q + W = ' + dU + ' J → ' + (dU > 0 ? '内能增加' : dU < 0 ? '内能减少' : '内能不变') + '。';
  } else if(S.mode === 'engine'){
    const T1 = 800, T2 = S.T2, eta = 1 - T2 / T1;
    setStat('a', '高温 T₁ = ' + T1 + ' K', C.red);
    setStat('b', '低温 T₂ = ' + T2 + ' K', C.blue);
    setStat('c', '理论最大效率 η = 1 − T₂/T₁ = ' + (eta * 100).toFixed(1) + '%', C.teal);
    setStat('d', '实际热机效率还受摩擦、散热等影响，低于理论值', C.ink2);
    // 热机能量流
    const bx = 70, by = 80, bw = W - 140;
    ctx.fillStyle = C.red; rr(ctx, bx + bw * 0.3, 56, bw * 0.4, 36, 8); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('高温热源 T₁ = ' + T1 + ' K（吸热 Q₁）', bx + bw / 2, 74);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, bx + bw * 0.3, 180, bw * 0.4, 44, 8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.fillText('热机（工作物质）', bx + bw / 2, 202);
    arrow(ctx, bx + bw / 2, 94, bx + bw / 2, 176, C.red, 3, 9);
    ctx.fillStyle = C.red; ctx.textAlign = 'left'; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.fillText('Q₁', bx + bw / 2 + 12, 130);
    // 有用功
    arrow(ctx, bx + bw * 0.3, 202, bx + bw * 0.12, 202, C.teal, 3, 9);
    ctx.fillStyle = C.teal; ctx.textAlign = 'left'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif";
    ctx.fillText('W有用 = ηQ₁ = ' + (eta * 100).toFixed(1) + '% Q₁', bx + 12, 240);
    // 废气
    arrow(ctx, bx + bw * 0.7, 202, bx + bw * 0.88, 202, C.ink2, 3, 9);
    ctx.fillStyle = C.ink2; ctx.fillText('Q₂ 排向低温热源 T₂ = ' + T2 + ' K', bx + bw * 0.55, 240);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('η = W / Q₁ = (Q₁ − Q₂)/Q₁ ≤ 1 − T₂/T₁（卡诺定理）', bx, 280);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('T₂ 越低、T₁ 越高，理论效率越高，但永远小于 100%（T₂ 不可能为 0 K）。', 28, H - 16);
    $('fb').textContent = '高温热源 800 K、低温热源 ' + T2 + ' K 时，理论最大效率 η = 1 − T₂/T₁ = ' + (eta * 100).toFixed(1) + '%；实际热机还有摩擦与散热损失，效率更低。';
  } else {
    setStat('a', '热力学第二定律', C.blue);
    setStat('b', '热量不能自发地从低温物体传到高温物体', C.ink2);
    setStat('c', '第二类永动机不可能制成', C.amber);
    setStat('d', '一切自发过程都有方向性', C.ink2);
    // 两个热源
    const bx = 80, by = 70, bw = W - 160;
    ctx.fillStyle = C.red; rr(ctx, bx, by, bw * 0.36, 44, 8); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('高温物体 T₁', bx + bw * 0.18, by + 22);
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2; rr(ctx, bx + bw * 0.64, by, bw * 0.36, 44, 8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = C.blueD; ctx.fillText('低温物体 T₂', bx + bw * 0.82, by + 22);
    arrow(ctx, bx + bw * 0.38, by + 22, bx + bw * 0.62, by + 22, C.teal, 3, 9);
    ctx.fillStyle = C.teal; ctx.textAlign = 'center'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif";
    ctx.fillText('自发：热量从高温 → 低温（可以）', bx + bw / 2, by + 68);
    // 反向打叉
    arrow(ctx, bx + bw * 0.62, by + 110, bx + bw * 0.38, by + 110, C.ink3, 3, 9);
    ctx.strokeStyle = C.red; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(bx + bw / 2 - 12, by + 98); ctx.lineTo(bx + bw / 2 + 12, by + 122); ctx.moveTo(bx + bw / 2 + 12, by + 98); ctx.lineTo(bx + bw / 2 - 12, by + 122); ctx.stroke();
    ctx.fillStyle = C.red; ctx.fillText('自发反向：不能（需外界做功，如冰箱、空调）', bx + bw / 2, by + 152);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('两种表述等价：① 热量不能自发地从低温物体传到高温物体；', bx, 256);
    ctx.fillText('② 不可能从单一热源吸热全部用来对外做功而不引起其他变化（第二类永动机不可能）。', bx, 280);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('第一定律说明能量守恒（能不能）；第二定律说明宏观过程的方向性（可不可以自发）。', 28, H - 16);
    $('fb').textContent = '热力学第二定律：热量不能自发地从低温物体传到高温物体；一切宏观自发过程都有方向性，第二类永动机不可能制成。';
  }
}
''',
    explain=dict(
        principle='热力学第一定律 ΔU = Q + W：吸热 Q > 0、放热 Q < 0；外界对气体做功 W > 0、气体对外做功 W < 0；理想气体内能只由温度决定。热力学第二定律指出宏观自发过程具有方向性：热量不能自发地从低温物体传到高温物体，第二类永动机不可能制成。热机效率 η = W/Q₁ ≤ 1 − T₂/T₁（卡诺定理）。',
        howto='在「热力学第一定律」模式拖动 Q、W 滑杆，看 ΔU = Q + W 的实时计算与气缸上热、功箭头方向；切到「热机效率」拖动低温热源温度 T₂ 看最大效率；「第二定律」看热量传递的方向性。',
        conclusion='ΔU = Q + W 是能量守恒的体现，吸热不一定升温（可能同时对外做功）；效率永远小于 100%；第二定律揭示了自发过程的方向性，但并不违背能量守恒。',
        pitfall='吸热内能不一定增加（Q > 0 但 W < 0 且 |W| > Q 时 ΔU < 0）；“做功”与“热传递”都能改变内能，二者等效但本质不同；热机效率小于 100% 不是因为能量“消失了”，而是总有部分能量以低温废热形式排出；第二定律不是“热量不能从低温传到高温”，而是“不能自发地”传递（冰箱靠外界做功可以）。',
    ),
))

# ───────────────────────── 5. 原子核实验室（选必三 第五章 原子核）─────────────────────────
TOOLS.append(mini.tool(
    path='物理/高中/原子核实验室.html',
    title='原子核实验室', subject='物理', grade='高中', topic='原子核',
    difficulty='中', priority='A', cognitive='分解',
    desc='选择放射性同位素，拖动时间看半衰期衰变曲线与剩余原子核比例，并认识 α、β、γ 射线',
    sub='碳-14 测年为什么只能测几万年？半衰期会不会因为温度升高而变短？',
    stats=[('a', '剩余比例 N/N₀', '—'), ('b', '已衰变比例', '—'), ('c', '经历半衰期数', '—'), ('d', '射线 / 衰变方程', '—')],
    controls=[('buttons', 'iso', '放射性同位素', [('u238', '铀-238（α）'), ('c14', '碳-14（β）'), ('co60', '钴-60（β、γ）'), ('rn222', '氡-222（α）')], 'u238', 'grid-column:1/-1'),
              ('range', 't', '经过的时间（以半衰期 T 为单位）', 0, 5, 0.1, 1.5, ' T')],
    script=r'''
const ISO = {
  u238:{n:'铀-238', T:'4.5×10⁹ 年', decay:'α 衰变', ray:'放出 α 粒子（⁴₂He，电离能力强、穿透能力弱）',
        eq:'²³⁸₉₂U → ²³⁴₉₀Th + ⁴₂He', use:'地质年代测定（铀-铅法）'},
  c14:{n:'碳-14', T:'5730 年', decay:'β 衰变', ray:'放出 β 粒子（电子，穿透能力较强）',
       eq:'¹⁴₆C → ¹⁴₇N + ⁰₋₁e', use:'考古测年（生物体死亡后碳-14 不再补充）'},
  co60:{n:'钴-60', T:'5.27 年', decay:'β 衰变伴随 γ 辐射', ray:'β 粒子 + γ 光子（γ 穿透能力极强）',
        eq:'⁶⁰₂₇Co → ⁶⁰₂₈Ni + ⁰₋₁e + γ', use:'放疗、工业探伤、食品辐照'},
  rn222:{n:'氡-222', T:'3.82 天', decay:'α 衰变', ray:'放出 α 粒子（⁴₂He）',
         eq:'²²²₈₆Rn → ²¹⁸₈₄Po + ⁴₂He', use:'室内放射性污染监测（氡气吸入风险）'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const iso = ISO[S.iso], t = S.t, frac = Math.pow(0.5, t);
  setStat('a', (frac * 100).toFixed(2) + '%', C.blue);
  setStat('b', ((1 - frac) * 100).toFixed(2) + '%', C.amber);
  setStat('c', t.toFixed(1) + ' 个半衰期（半衰期 ' + iso.T + '）');
  setStat('d', iso.decay + '：' + iso.eq, C.teal);
  // 衰变曲线
  const gx = 62, gy = 54, gw = Math.min(W * 0.52, 420), gh = 200;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('放射性衰变曲线：N = N₀ (1/2)^(t/T)', gx, 28);
  ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.ink3;
  for(let k = 0; k <= 4; k++){
    const yy = gy + gh * k / 4;
    ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(gx, yy); ctx.lineTo(gx + gw, yy); ctx.stroke();
    ctx.textAlign = 'right'; ctx.fillText(((1 - k / 4) * 100) + '%', gx - 6, yy);
  }
  for(let k = 0; k <= 5; k++){
    const xx = gx + gw * k / 5;
    ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(xx, gy); ctx.lineTo(xx, gy + gh); ctx.stroke();
    ctx.textAlign = 'center'; ctx.fillText(k + 'T', xx, gy + gh + 14);
  }
  const px = gx + gw * t / 5, py = gy + gh * (1 - frac);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.6; ctx.beginPath();
  for(let k = 0; k <= 200; k++){
    const tt = 5 * k / 200, f = Math.pow(0.5, tt);
    const xx = gx + gw * tt / 5, yy = gy + gh * (1 - f);
    k === 0 ? ctx.moveTo(xx, yy) : ctx.lineTo(xx, yy);
  }
  ctx.stroke();
  ctx.setLineDash([4, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, gy + gh); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(gx, py); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = C.teal; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
  // 右侧：100 个原子核方格
  const rx = gx + gw + 34, cols = 10, cell = 12, gap = 2;
  if(W - rx > cols * (cell + gap) + 10){
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText(iso.n + ' 原子核（100 个）', rx, 30);
    for(let k = 0; k < 100; k++){
      const cx2 = rx + (k % cols) * (cell + gap), cy2 = 48 + Math.floor(k / cols) * (cell + gap);
      ctx.fillStyle = k < Math.round(frac * 100) ? C.blue : '#e6e4dd';
      ctx.fillRect(cx2, cy2, cell, cell);
    }
    ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('蓝 = 未衰变，灰 = 已衰变', rx, 190);
  }
  // 下方信息
  const ty = 286;
  ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(iso.n + '：半衰期 T = ' + iso.T + '，' + iso.decay + '；' + iso.ray, 28, ty);
  ctx.fillText('衰变方程：' + iso.eq + '　用途：' + iso.use, 28, ty + 22);
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
  ctx.fillText('半衰期由原子核本身决定，与温度、压强、化学状态无关；是大量原子核的统计规律。', 28, H - 14);
  $('fb').textContent = '经过 ' + t.toFixed(1) + ' 个半衰期后，' + iso.n + ' 剩余 ' + (frac * 100).toFixed(2) + '%，已衰变 ' + ((1 - frac) * 100).toFixed(2) + '%；半衰期 ' + iso.T + '，' + iso.decay + '。';
}
''',
    explain=dict(
        principle='原子核由质子和中子组成，重核和某些轻核会自发衰变：α 衰变放出 ⁴₂He（质量数减 4、电荷数减 2），β 衰变放出电子（质量数不变、电荷数加 1），常伴随 γ 辐射。半衰期 T 是放射性元素原子核有半数发生衰变所需的时间，衰变规律 N = N₀(1/2)^(t/T)，由核本身决定，与外界条件无关。',
        howto='选择铀-238、碳-14、钴-60 或氡-222，拖动时间滑杆（以半衰期为单位），看衰变曲线上动点、100 个原子核方格的颜色变化与剩余比例读数。',
        conclusion='每经过一个半衰期，剩余原子核变为原来的一半；α 衰变质量数减 4、β 衰变电荷数加 1；半衰期是大量原子核衰变的统计规律，不能预测单个原子核何时衰变。',
        pitfall='半衰期与温度、压强、化学状态无关，不能通过加热“加速衰变”；“经过 2 个半衰期剩余 25%”不是“衰变了 25%”；α 射线电离能力强但穿透能力弱（一张纸就能挡住），γ 射线穿透能力最强；β 衰变放出的电子来自原子核内中子转变为质子，不是核外电子。',
    ),
))
