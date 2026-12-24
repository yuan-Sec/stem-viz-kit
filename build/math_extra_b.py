# -*- coding: utf-8 -*-
"""数学 · 补齐（二）：高中数学人教 A 版 2019 两个缺章（选必一第一章、选必三第七章）。"""
import mini

TOOLS = []

# ───────────────────────── 1. 空间向量与立体几何实验室（选必一 第一章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/高中/空间向量与立体几何实验室.html',
    title='空间向量与立体几何实验室', subject='数学', grade='高中', topic='空间向量与立体几何',
    difficulty='中', priority='A', cognitive='表征',
    desc='拖动空间向量 v = (a, b, c)，看坐标分解、数量积与夹角，以及用平面法向量求线面角的过程',
    sub='空间向量怎么用坐标表示？如何用法向量求直线与平面所成的角？',
    stats=[('a', '向量 v', '(1, 1, 2)'), ('b', '模 |v|', '√6'), ('c', '数量积 / 夹角', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'mode', '内容', [('coord', '坐标表示'), ('dot', '数量积与夹角'), ('normal', '法向量与线面角')], 'coord', 'grid-column:1/-1'),
              ('range', 'a', '分量 a（x）', -3, 3, 1, 1),
              ('range', 'b', '分量 b（y）', -3, 3, 1, 1),
              ('range', 'c', '分量 c（z）', -3, 3, 1, 2)],
    script=r'''
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const a = S.a, b = S.b, c = S.c, mod = Math.sqrt(a * a + b * b + c * c);
  const ox = W * 0.32, oy = 220, u = 34;
  const P = (x, y, z) => [ox + y * u - x * 0.62 * u, oy - z * u + x * 0.36 * u];
  ctx.textBaseline = 'middle';
  // 坐标轴
  const axes = [[[4, 0, 0], 'x'], [[0, 4, 0], 'y'], [[0, 0, 4], 'z']];
  axes.forEach(ax => {
    const p1 = P(ax[0][0], ax[0][1], ax[0][2]);
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
    arrow(ctx, p1[0] - (p1[0] - ox) * 0.08, p1[1] - (p1[1] - oy) * 0.08, p1[0], p1[1], C.ink3, 1.4, 6);
    ctx.fillStyle = C.ink2; ctx.font = "italic bold 12px serif"; ctx.textAlign = 'center';
    ctx.fillText(ax[1], p1[0] + (p1[0] > ox ? 10 : -10), p1[1] + (ax[1] === 'z' ? -10 : 12));
  });
  ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
  ctx.fillText('O', ox - 8, oy + 12);
  const pv = P(a, b, c);
  // 虚线：到坐标平面/坐标轴的投影
  const px = P(a, 0, 0), py = P(0, b, 0), pz = P(0, 0, c), pxy = P(a, b, 0);
  ctx.strokeStyle = 'rgba(107,104,96,.5)'; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(pv[0], pv[1]); ctx.lineTo(pxy[0], pxy[1]); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(px[0], px[1]); ctx.lineTo(pxy[0], pxy[1]); ctx.lineTo(py[0], py[1]); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(pxy[0], pxy[1]); ctx.lineTo(pz[0], pz[1]); ctx.lineTo(pv[0], pv[1]); ctx.stroke();
  ctx.setLineDash([]);
  // 平面（法向量模式）
  if(S.mode === 'normal'){
    const e1 = [1, -1, 0], e2 = [1, 1, -2];
    ctx.fillStyle = 'rgba(15,110,86,.10)'; ctx.strokeStyle = 'rgba(15,110,86,.5)'; ctx.lineWidth = 1.2;
    ctx.beginPath();
    [[-1.6, -1], [1.6, -1], [1.6, 1], [-1.6, 1]].forEach((q, i) => {
      const pt = P(e1[0] * q[0] + e2[0] * q[1], e1[1] * q[0] + e2[1] * q[1], e1[2] * q[0] + e2[2] * q[1]);
      i ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1]);
    });
    ctx.closePath(); ctx.fill(); ctx.stroke();
    // 法向量 n = (1,1,1)
    const pn = P(2.2, 2.2, 2.2);
    arrow(ctx, ox, oy, pn[0], pn[1], C.teal, 2.6, 9);
    ctx.fillStyle = C.teal; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('n = (1, 1, 1)', pn[0] + 8, pn[1] - 8);
    ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif";
    ctx.fillText('平面 π：x + y + z = 0', P(1.6, -2, 0.8)[0], P(1.6, -2, 0.8)[1]);
  }
  // 向量 v
  arrow(ctx, ox, oy, pv[0], pv[1], C.blue, 3, 10);
  ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(pv[0], pv[1], 5, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = C.blueD; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('v = (' + a + ', ' + b + ', ' + c + ')', pv[0] + 10, pv[1] - 12);
  // 右侧信息
  const rx = W * 0.58, rw = W - rx - 20;
  if(S.mode === 'coord'){
    setStat('a', '(' + a + ', ' + b + ', ' + c + ')', C.blue);
    setStat('b', (Math.abs(mod - Math.round(mod)) < 1e-9 ? mod.toFixed(0) : mod.toFixed(2)) + ' = √' + (a * a + b * b + c * c));
    setStat('c', 'v = ' + a + 'i + ' + b + 'j + ' + c + 'k');
    setStat('d', '空间向量基本定理：任一向量可沿 i、j、k 三个方向分解');
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('坐标表示', rx, 60);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ['v = (x, y, z) = x i + y j + z k', '|v| = √(x² + y² + z²)', '= √(' + (a * a) + ' + ' + (b * b) + ' + ' + (c * c) + ') = ' + mod.toFixed(2), '', '投影：在 x 轴上的分向量', '为 (' + a + ', 0, 0)'].forEach((s, i) => ctx.fillText(s, rx, 88 + i * 22));
    $('fb').textContent = 'v = (' + a + ', ' + b + ', ' + c + ')，|v| = √(' + (a * a + b * b + c * c) + ') ≈ ' + mod.toFixed(2) + '。';
  } else if(S.mode === 'dot'){
    const uu = [1, 2, 2], um = 3, dot = a * 1 + b * 2 + c * 2, cos = dot / (um * mod || 1);
    const pu = P(1, 2, 2);
    arrow(ctx, ox, oy, pu[0], pu[1], C.amber, 2.4, 8);
    ctx.fillStyle = C.amber; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('u = (1, 2, 2)', pu[0] + 8, pu[1] - 8);
    setStat('a', '(' + a + ', ' + b + ', ' + c + ')', C.blue);
    setStat('b', mod.toFixed(2));
    setStat('c', 'u·v = ' + dot + '，cos θ = ' + cos.toFixed(3) + (Math.abs(dot) < 1e-9 ? '（垂直）' : ''));
    setStat('d', Math.abs(dot) < 1e-9 ? 'u·v = 0 ⇔ u ⊥ v' : 'cos θ = u·v / (|u||v|)，θ ≈ ' + (Math.acos(Math.max(-1, Math.min(1, cos))) * 180 / Math.PI).toFixed(1) + '°');
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('数量积与夹角', rx, 60);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ['u = (1, 2, 2)，|u| = 3', 'v = (' + a + ', ' + b + ', ' + c + ')，|v| ≈ ' + mod.toFixed(2), 'u·v = 1×' + a + ' + 2×' + b + ' + 2×' + c + ' = ' + dot, 'cos θ = ' + dot + ' / (' + (3 * mod).toFixed(2) + ') ≈ ' + cos.toFixed(3), 'θ ≈ ' + (Math.acos(Math.max(-1, Math.min(1, cos))) * 180 / Math.PI).toFixed(1) + '°'].forEach((s, i) => ctx.fillText(s, rx, 88 + i * 22));
    $('fb').textContent = 'u·v = ' + dot + '，|u| = 3，|v| ≈ ' + mod.toFixed(2) + '，cos⟨u, v⟩ ≈ ' + cos.toFixed(3) + '。';
  } else {
    const dot = a + b + c, nm = Math.sqrt(3), cos = dot / (nm * mod || 1), sin = Math.sqrt(Math.max(0, 1 - cos * cos));
    setStat('a', '(' + a + ', ' + b + ', ' + c + ')', C.blue);
    setStat('b', mod.toFixed(2));
    setStat('c', 'cos⟨n, v⟩ = ' + cos.toFixed(3) + '，线面角 sin α = ' + Math.abs(sin).toFixed(3));
    setStat('d', '线面角 α ≈ ' + (Math.asin(Math.min(1, Math.abs(sin))) * 180 / Math.PI).toFixed(1) + '°（sin α = |cos⟨n, v⟩|）');
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('法向量与线面角', rx, 60);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ['平面 π：x + y + z = 0', '法向量 n = (1, 1, 1)，|n| = √3', 'v = (' + a + ', ' + b + ', ' + c + ')，|v| ≈ ' + mod.toFixed(2), 'n·v = ' + dot, 'cos⟨n, v⟩ = ' + cos.toFixed(3), '线面角 α：sin α = |cos⟨n, v⟩|', '≈ ' + Math.abs(sin).toFixed(3) + '，α ≈ ' + (Math.asin(Math.min(1, Math.abs(sin))) * 180 / Math.PI).toFixed(1) + '°'].forEach((s, i) => ctx.fillText(s, rx, 88 + i * 22));
    $('fb').textContent = '平面法向量 n = (1,1,1)，v = (' + a + ',' + b + ',' + c + ')：sin α = |n·v|/(|n||v|) = ' + Math.abs(cos).toFixed(3) + '，线面角约 ' + (Math.asin(Math.min(1, Math.abs(sin))) * 180 / Math.PI).toFixed(1) + '°。';
  }
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText('用空间向量解决立体几何问题：建系 → 写坐标 → 求向量/法向量 → 用数量积算夹角与距离。', 24, H - 16);
}
''',
    explain=dict(
        principle='空间直角坐标系中，向量 v = (x, y, z) = x i + y j + z k，模 |v| = √(x² + y² + z²)。数量积 u·v = x₁x₂ + y₁y₂ + z₁z₂，cos⟨u, v⟩ = u·v/(|u||v|)；u·v = 0 ⇔ u ⊥ v。用向量法求线面角：设平面法向量 n、直线方向向量 v，则 sin α = |cos⟨n, v⟩| = |n·v|/(|n||v|)。',
        howto='拖动 a、b、c 滑杆改变向量 v，在三维坐标系中看 v 的箭头与它在坐标平面上的投影；切换「数量积与夹角」和「法向量与线面角」查看公式代入与结果。',
        conclusion='空间向量把立体几何的平行、垂直、夹角、距离问题转化为坐标运算：垂直 ⇔ 数量积为 0；线面角的正弦等于方向向量与法向量夹角余弦的绝对值；二面角用两个法向量的夹角（注意锐钝）。',
        pitfall='线面角 α 与方向向量和法向量的夹角 θ 互余，sin α = |cos θ|，不要写成 cos α = |cos θ|；法向量不唯一，可以取任意非零倍数；|v| = √(x²+y²+z²) 不是 x+y+z；两向量夹角范围是 [0, π]，线面角范围是 [0, π/2]。',
    ),
))

# ───────────────────────── 2. 随机变量及其分布实验室（选必三 第七章）─────────────────────────
TOOLS.append(mini.tool(
    path='数学/高中/随机变量及其分布实验室.html',
    title='随机变量及其分布实验室', subject='数学', grade='高中', topic='随机变量及其分布',
    difficulty='中', priority='A', cognitive='分析',
    desc='切换二项分布、超几何分布与正态分布，调节参数看分布列、期望方差与概率的变化',
    sub='n 次独立重复试验中成功 k 次的概率怎么算？二项分布的期望为什么是 np？',
    stats=[('a', '分布', '二项分布 B(n, p)'), ('b', '期望 E(X)', '—'), ('c', '方差 D(X)', '—'), ('d', '选中概率 / 区间概率', '—')],
    controls=[('buttons', 'dist', '分布类型', [('bin', '二项分布 B(n, p)'), ('hyper', '超几何分布'), ('norm', '正态分布 N(0, σ²)')], 'bin', 'grid-column:1/-1'),
              ('range', 'n', '试验次数 n（超几何：抽取个数）', 1, 20, 1, 8),
              ('range', 'p', '成功概率 p（超几何：次品率）', 0.05, 0.95, 0.05, 0.5),
              ('range', 'k', '取值 k（正态：x₀ = k/10）', 0, 20, 1, 4),
              ('range', 'sig', '正态分布 σ', 0.5, 3, 0.1, 1)],
    canvas_h=360,
    script=r'''
function comb(n, k){ if(k < 0 || k > n) return 0; k = Math.min(k, n - k); let r = 1; for(let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const n = S.n, p = S.p, k = Math.min(S.k, 20), sig = S.sig;
  ctx.textBaseline = 'middle';
  const gx = 60, gy = 50, gw = Math.min(W * 0.62, 480), gh = 210;
  if(S.dist === 'bin' || S.dist === 'hyper'){
    let probs = [], E, D, label, kk;
    if(S.dist === 'bin'){
      label = '二项分布 B(' + n + ', ' + p.toFixed(2) + ')'; kk = Math.min(k, n);
      for(let i = 0; i <= n; i++) probs.push(comb(n, i) * Math.pow(p, i) * Math.pow(1 - p, n - i));
      E = n * p; D = n * p * (1 - p);
    } else {
      const N = 20, M = Math.max(1, Math.min(19, Math.round(p * 20))), draws = Math.min(n, 20);
      label = '超几何分布 N = 20，M = ' + M + '，n = ' + draws; kk = Math.min(k, draws);
      for(let i = 0; i <= draws; i++) probs.push(comb(M, i) * comb(N - M, draws - i) / comb(N, draws));
      E = draws * M / N; D = draws * (M / N) * (1 - M / N) * (N - draws) / (N - 1);
    }
    const maxP = Math.max(...probs, 0.01);
    const bw = gw / probs.length;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh); ctx.stroke();
    probs.forEach((pr, i) => {
      const h = gh * pr / maxP, x = gx + i * bw;
      ctx.fillStyle = i === kk ? C.teal : C.blue; ctx.globalAlpha = i === kk ? 1 : 0.72;
      rr(ctx, x + bw * 0.18, gy + gh - h, bw * 0.64, h, 3); ctx.fill(); ctx.globalAlpha = 1;
      if(probs.length <= 12 || i % 2 === 0){
        ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
        ctx.fillText(i, x + bw / 2, gy + gh + 14);
      }
    });
    ctx.fillStyle = C.ink2; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('取值 k', gx + gw / 2, gy + gh + 32);
    const pk = probs[kk] || 0;
    setStat('a', label, C.blue); setStat('b', E.toFixed(2), C.blue); setStat('c', D.toFixed(2), C.amber);
    setStat('d', 'P(X = ' + kk + ') ≈ ' + pk.toFixed(4), C.teal);
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('概率分布列（柱高 = P(X = k)）', gx, 28);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText(S.dist === 'bin' ? 'P(X = k) = C(n, k) pᵏ (1−p)ⁿ⁻ᵏ，E(X) = np，D(X) = np(1−p)' : 'P(X = k) = C(M,k)C(N−M,n−k) / C(N,n)，E(X) = nM/N', gx, 318);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText(S.dist === 'bin' ? '二项分布：n 次独立重复试验中事件发生的次数，每次试验成功概率为 p。' : '超几何分布：从 N 件（含 M 件次品）中不放回抽取 n 件，抽到的次品数。', gx, H - 16);
    $('fb').textContent = label + '：E(X) = ' + E.toFixed(2) + '，D(X) = ' + D.toFixed(2) + '，P(X = ' + kk + ') ≈ ' + pk.toFixed(4) + '。';
  } else {
    const x0 = k / 10;
    const pdf = x => Math.exp(-x * x / (2 * sig * sig)) / (sig * Math.sqrt(2 * Math.PI));
    const peak = pdf(0);
    // 坐标
    const cx = gx + gw / 2, yb = gy + gh, sx = gw / 8;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh); ctx.stroke();
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(gx, yb); ctx.lineTo(gx + gw, yb); ctx.stroke();
    const X = x => cx + x * sx, Y = y => yb - y / peak * (gh - 24);
    // 阴影区间 [-x0, x0]
    let area = 0, steps = 400;
    ctx.fillStyle = 'rgba(15,110,86,.18)'; ctx.beginPath(); ctx.moveTo(X(-x0), yb);
    for(let i = 0; i <= steps; i++){
      const x = -x0 + 2 * x0 * i / steps;
      ctx.lineTo(X(x), Y(pdf(x)));
      if(i > 0 && i < steps) area += pdf(x) * (2 * x0 / steps);
    }
    area += (pdf(-x0) + pdf(x0)) / 2 * (2 * x0 / steps);
    ctx.lineTo(X(x0), yb); ctx.closePath(); ctx.fill();
    // 曲线
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4; ctx.beginPath();
    for(let i = 0; i <= 240; i++){
      const x = -4 + 8 * i / 240;
      i === 0 ? ctx.moveTo(X(x), Y(pdf(x))) : ctx.lineTo(X(x), Y(pdf(x)));
    }
    ctx.stroke();
    // x 轴刻度
    ctx.fillStyle = C.ink3; ctx.font = "10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    [-4, -3, -2, -1, 0, 1, 2, 3, 4].forEach(v => ctx.fillText(v + 'σ', X(v * sig), yb + 14));
    ctx.strokeStyle = C.teal; ctx.lineWidth = 1.4; ctx.setLineDash([4, 4]);
    ctx.beginPath(); ctx.moveTo(X(-x0 * sig), yb); ctx.lineTo(X(-x0 * sig), Y(pdf(-x0 * sig))); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(X(x0 * sig), yb); ctx.lineTo(X(x0 * sig), Y(pdf(x0 * sig))); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('正态分布密度曲线 N(0, σ²)，σ = ' + sig.toFixed(1), gx, 28);
    setStat('a', '正态分布 N(0, ' + sig.toFixed(1) + '²)', C.blue); setStat('b', '0', C.blue); setStat('c', sig.toFixed(1) + '² = ' + (sig * sig).toFixed(2), C.amber);
    setStat('d', 'P(|X| ≤ ' + (x0 * sig).toFixed(2) + ') ≈ ' + area.toFixed(4), C.teal);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('P(μ − σ ≤ X ≤ μ + σ) ≈ 0.6827，P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0.9545，P(μ − 3σ ≤ X ≤ μ + 3σ) ≈ 0.9973', gx, 322);
    ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('正态曲线关于 x = μ 对称，σ 越大曲线越“矮胖”（越分散）；曲线与 x 轴围成的面积为 1。', gx, H - 16);
    $('fb').textContent = 'N(0, ' + sig.toFixed(1) + '²) 中 P(|X| ≤ ' + (x0 * sig).toFixed(2) + ') ≈ ' + area.toFixed(4) + '；阴影面积即概率（总面积 = 1）。';
  }
}
''',
    explain=dict(
        principle='二项分布 B(n, p)：n 次独立重复试验中成功次数 X 的分布列 P(X = k) = C(n, k)p^k(1−p)^(n−k)，E(X) = np，D(X) = np(1−p)。超几何分布：从含 M 件次品的 N 件产品中不放回抽取 n 件，次品数 X 的分布列 P(X = k) = C(M,k)C(N−M,n−k)/C(N,n)，E(X) = nM/N。正态分布 N(μ, σ²)：密度曲线关于 x = μ 对称，面积表示概率，P(μ−σ ≤ X ≤ μ+σ) ≈ 0.6827，P(μ−2σ ≤ X ≤ μ+2σ) ≈ 0.9545，P(μ−3σ ≤ X ≤ μ+3σ) ≈ 0.9973。',
        howto='切换二项分布、超几何分布、正态分布：前两者拖动 n、p 看分布列柱状图与 E(X)、D(X)，拖动 k 看选中的 P(X = k)；正态分布拖动 σ 与 k 看曲线胖瘦和阴影区间概率。',
        conclusion='二项分布期望 np、方差 np(1−p)；超几何分布是不放回抽取，当 N 很大时近似二项分布；正态分布由 μ 和 σ 唯一确定，3σ 原则用于估计概率。',
        pitfall='二项分布要求每次试验独立且成功概率相同，不放回抽取不是二项分布而是超几何分布；E(X) = np 只对二项分布成立；正态分布中 σ 是标准差而不是方差（方差是 σ²）；P(X = k) 在连续型正态分布中为 0，只能求区间概率。',
    ),
))
