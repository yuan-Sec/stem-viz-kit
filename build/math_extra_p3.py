# -*- coding: utf-8 -*-
"""数学 · 补齐（五）：小学五年级 12 个缺单元（人教版）。"""
from math_primary_lib import ptool

TOOLS = []

# ───────── 五上 第一单元 小数乘法 ─────────
TOOLS.append(ptool(
    path='数学/小学/小数乘法实验室.html', title='小数乘法实验室', topic='小数乘法', difficulty='中', priority='A', cognitive='分解',
    desc='拖动两个一位小数，看竖式怎样先按整数相乘、再数小数点位数点小数点',
    sub='3.6 × 2.4 的积为什么是两位小数？',
    stats=[('a', '算式', '—'), ('b', '整数乘法', '—'), ('c', '小数点位数', '—'), ('d', '估算', '—')],
    controls=[('range', 'a', '因数 a', 0.1, 9.9, 0.1, 3.6), ('range', 'b', '因数 b', 0.1, 9.9, 0.1, 2.4)],
    script=r'''
function fmtNum(x, maxd){
  let s = x.toFixed(maxd === undefined ? 4 : maxd);
  if(s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
  return s;
}
function decPos(str, rightX, size){
  if(str.indexOf('.') < 0) return null;
  ctx.font = "bold " + size + "px 'Noto Sans SC',sans-serif";
  const i = str.indexOf('.');
  const wFull = ctx.measureText(str).width;
  const wBefore = ctx.measureText(str.slice(0, i + 1)).width;
  return rightX - wFull + wBefore - ctx.measureText('.').width / 2;
}
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b;
  const a10 = Math.round(a * 10), b10 = Math.round(b * 10);
  const da = a10 % 10 ? 1 : 0, db = b10 % 10 ? 1 : 0;
  const prod = a10 * b10, dec = da + db;
  const res = prod / Math.pow(10, dec);
  const sa = fmtNum(a, 1), sb = fmtNum(b, 1), sr = fmtNum(res, dec);
  const ea = Math.round(a), eb = Math.round(b);
  setStat('a', sa + ' × ' + sb + ' = ' + sr, C.blue);
  setStat('b', a10 + ' × ' + b10 + ' = ' + prod, C.teal);
  setStat('c', dec === 0 ? '0 位（积是整数）' : dec + ' 位小数', C.amber);
  setStat('d', '估算：' + ea + ' × ' + eb + ' ≈ ' + ea * eb, C.ink2);
  // 竖式
  const xr = 210;
  T('竖式', 40, 26, 13, C.blueD, 'left', true);
  T(sa, xr, 68, 28, C.blueD, 'right', true);
  T('× ' + sb, xr, 112, 28, C.blueD, 'right', true);
  seg(xr - 140, 132, xr + 8, 132, C.ink, 2);
  T(prod + '', xr, 166, 28, C.teal, 'right', true);
  dot(xr - 6, 186, 3.5, C.red);
  arrow(ctx, xr - 6, 190, xr - 16, 204, C.red, 1.5, 6);
  T('从右边数出 ' + dec + ' 位点上小数点', xr - 22, 216, 11.5, C.red, 'right');
  T(sr, xr, 250, 30, C.amber, 'right', true);
  const p1 = decPos(sa, xr, 28), p2 = decPos(sb, xr, 28);
  if(p1 !== null) dot(p1, 79, 3.5, C.red);
  if(p2 !== null) dot(p2, 123, 3.5, C.red);
  // 右侧说明
  const rx = 330;
  if(W - rx > 160){
    T('怎么算', rx, 40, 14, C.blueD, 'left', true);
    T('① 先把两个因数都看成整数：', rx, 78, 12.5, C.ink2);
    T('   ' + a10 + ' × ' + b10 + ' = ' + prod, rx + 12, 102, 14, C.blue, 'left', true);
    T('② 两个因数一共有 ' + da + ' + ' + db + ' = ' + dec + ' 位小数', rx, 140, 12.5, C.ink2);
    T('③ 从积的右边起数出 ' + dec + ' 位，点上小数点', rx, 168, 12.5, C.ink2);
    T('   得 ' + sr, rx + 12, 194, 15, C.amber, 'left', true);
    T('为什么：因数的小数点每向右移 1 位，', rx, 236, 11.5, C.ink3);
    T('积就扩大 10 倍，所以要点回去。', rx, 256, 11.5, C.ink3);
    T('估算检验：' + ea + ' × ' + eb + ' = ' + ea * eb + ' 左右', rx, 288, 11.5, C.teal);
  }
  $('fb').textContent = sa + ' × ' + sb + '：先算 ' + a10 + ' × ' + b10 + ' = ' + prod + '，再从右边数出 ' + dec + ' 位点上小数点，得 ' + sr + '。';
}
''',
    explain=dict(
        principle='小数乘法的计算方法是：先按照整数乘法算出积，再看两个因数中一共有几位小数，就从积的右边起数出几位，点上小数点。因为因数的小数点向右移动几位，积就扩大相应的倍数，所以要把它点回去。',
        howto='拖动 a、b 两个滑杆，观察竖式中两个因数的小数点（红点）和积的小数点位置，以及右侧“怎么算”的三步说明。',
        conclusion='积的小数位数等于两个因数的小数位数之和；先按整数算，再点小数点；积的末尾有 0 时，先点小数点再化简。',
        pitfall='积的小数位数不够时，要在前面用 0 补足（如 0.2×0.3=0.06）；不要先把末尾的 0 划掉再数位数；估算可以帮我们检查小数点有没有点错。',
    ),
))

# ───────── 五上 第三单元 小数除法 ─────────
TOOLS.append(ptool(
    path='数学/小学/小数除法实验室.html', title='小数除法实验室', topic='小数除法', difficulty='中', priority='A', cognitive='分解',
    desc='拖动被除数和除数，看除数是小数时怎样把除数和被除数同时扩大，转化成整数除法',
    sub='7.2 ÷ 0.8 怎样转化？商为什么不变？',
    stats=[('a', '原式', '—'), ('b', '转化后', '—'), ('c', '验算', '—'), ('d', '依据', '商不变的性质')],
    controls=[('range', 'a', '被除数', 0.1, 9.9, 0.1, 7.2), ('range', 'b', '除数', 0.1, 3.9, 0.1, 0.8)],
    script=r'''
function fmtNum(x, maxd){
  let s = x.toFixed(maxd === undefined ? 4 : maxd);
  if(s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
  return s;
}
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b;
  const ai = Math.round(a * 10), bi = Math.round(b * 10);
  const q = ai / bi;
  const qs = fmtNum(q, 3);
  setStat('a', fmtNum(a, 1) + ' ÷ ' + fmtNum(b, 1), C.blue);
  setStat('b', ai + ' ÷ ' + bi + ' = ' + qs, C.teal);
  setStat('c', fmtNum(q * b, 2) + '（商 × 除数）', C.amber);
  setStat('d', '商不变的性质', C.ink2);
  const x = 40;
  box(x, 44, 210, 50, C.blueL, C.blue, 8);
  T('原式', x + 10, 58, 11, C.blue, 'left');
  T(fmtNum(a, 1) + ' ÷ ' + fmtNum(b, 1), x + 105, 78, 20, C.blueD, 'center', true);
  arrow(ctx, x + 105, 98, x + 105, 130, C.amber, 2, 8);
  T('除数和被除数的小数点都向右移 1 位', x + 118, 116, 11, C.amber);
  box(x, 134, 210, 50, C.tealL, C.teal, 8);
  T('转化', x + 10, 148, 11, C.teal, 'left');
  T(ai + ' ÷ ' + bi, x + 105, 168, 20, C.teal, 'center', true);
  arrow(ctx, x + 105, 188, x + 105, 220, C.amber, 2, 8);
  box(x, 224, 210, 54, C.amberL, C.amber, 8);
  T('商', x + 10, 238, 11, C.amber, 'left');
  T(qs, x + 105, 260, 22, C.amber, 'center', true);
  const rx = 300;
  if(W - rx > 150){
    T('商不变的性质', rx, 48, 14, C.blueD, 'left', true);
    T('被除数和除数同时乘（或除以）', rx, 84, 12.5, C.ink2);
    T('相同的数（0 除外），商不变。', rx, 106, 12.5, C.ink2);
    T('这里：' + fmtNum(a, 1) + ' → ' + ai + '，' + fmtNum(b, 1) + ' → ' + bi, rx, 142, 12.5, C.blue);
    T('都扩大了 10 倍，所以商不变。', rx, 164, 12.5, C.blue);
    T('验算：' + qs + ' × ' + fmtNum(b, 1) + ' = ' + fmtNum(q * b, 2), rx, 202, 12.5, C.teal);
    T('注意：商的小数点要和被除数', rx, 244, 11.5, C.ink3);
    T('移动后的小数点对齐。', rx, 264, 11.5, C.ink3);
    T('除不尽时，可以按要求取近似数。', rx, 296, 11.5, C.ink3);
  }
  $('fb').textContent = fmtNum(a, 1) + ' ÷ ' + fmtNum(b, 1) + '：把除数和被除数同时扩大 10 倍，变成 ' + ai + ' ÷ ' + bi + ' = ' + qs + '。';
}
''',
    explain=dict(
        principle='除数是小数的除法，先看除数有几位小数，就把被除数和除数的小数点同时向右移动相同的位数，把除数变成整数，再按整数除法计算。依据是商不变的性质：被除数和除数同时乘或除以相同的数（0 除外），商不变。',
        howto='拖动被除数和除数滑杆，观察左侧“原式 → 转化 → 商”的三级变化和右侧的依据说明；可用“商 × 除数 = 被除数”验算。',
        conclusion='除数是小数 → 先把除数变整数（被除数同时移动相同位数）→ 按整数除法算 → 商的小数点与被除数移动后的小数点对齐。',
        pitfall='被除数的小数点要和除数移动相同的位数，不能只移动一个；被除数位数不够时要在末尾补 0；商的小数点要和被除数移动后的小数点对齐，不要点错位置。',
    ),
))

# ───────── 五上 第四单元 可能性 ─────────
TOOLS.append(ptool(
    path='数学/小学/可能性实验室.html', title='可能性实验室', topic='可能性', difficulty='低', priority='B', cognitive='模拟',
    desc='切换袋子里红球和蓝球的数量，看摸到哪种球的可能性大，认识“一定”“可能”“不可能”',
    sub='袋子里有 5 个红球、1 个蓝球，摸出红球的可能性是多少？',
    stats=[('a', '袋中球', '—'), ('b', '摸到红球', '—'), ('c', '摸 100 次大约', '—'), ('d', '摸到蓝球', '—')],
    controls=[('buttons', 'bag', '袋中球', [('a', '5红1蓝'), ('b', '3红3蓝'), ('c', '1红5蓝'), ('d', '6红'), ('e', '6蓝')], 'a', 'grid-column:1/-1'),
              ('range', 'n', '摸球次数', 20, 200, 20, 100)],
    script=r'''
const BAGS = {a: [5, 1], b: [3, 3], c: [1, 5], d: [6, 0], e: [0, 6]};
function draw(){
  const W = clearBg();
  const bag = BAGS[S.bag] || BAGS.a;
  const r = bag[0], bl = bag[1], tot = r + bl, n = S.n;
  const p = r / tot;
  const expR = Math.round(n * p), expB = n - expR;
  let poss, poss2;
  if(r === tot){ poss = '一定'; poss2 = '不可能'; }
  else if(r === 0){ poss = '不可能'; poss2 = '一定'; }
  else { poss = '可能（' + r + '/' + tot + '）'; poss2 = '可能（' + bl + '/' + tot + '）'; }
  setStat('a', '红 ' + r + ' 个，蓝 ' + bl + ' 个', C.blue);
  setStat('b', poss, C.teal);
  setStat('c', '红约 ' + expR + ' 次，蓝约 ' + expB + ' 次', C.amber);
  setStat('d', poss2, C.ink2);
  // 袋子
  const bx = 60, by = 70, bw = 190, bh = 200;
  box(bx, by, bw, bh, '#f6f4ef', C.ink2, 14);
  seg(bx + 20, by, bx + bw - 20, by, C.ink2, 3);
  let idx = 0;
  for(let i = 0; i < tot; i++){
    const cx = bx + 28 + (idx % 6) * 27, cy = by + 36 + Math.floor(idx / 6) * 32;
    dot(cx, cy, 10, i < r ? C.red : C.blue);
    idx++;
  }
  T('袋子里共 ' + tot + ' 个球', bx + bw / 2, by + bh + 22, 12, C.ink2, 'center');
  // 右侧
  const rx = 310;
  if(W - rx > 180){
    T('摸 ' + n + ' 次，大约会怎样？', rx, 44, 14, C.blueD, 'left', true);
    const bw2 = Math.min(W - rx - 40, 300);
    box(rx, 76, bw2, 34, '#f0eee8', null, 6);
    if(expR > 0) box(rx, 76, bw2 * p, 34, C.red, null, 6);
    if(expB > 0) box(rx + bw2 * p, 76, bw2 * (1 - p), 34, C.blue, null, 6);
    T('红 ' + expR + ' 次', rx + 8, 130, 12.5, C.red, 'left', true);
    T('蓝 ' + expB + ' 次', rx + bw2, 130, 12.5, C.blue, 'right', true);
    T('摸到红球的可能性：' + r + '/' + tot, rx, 172, 13, C.ink, 'left', true);
    T('摸到蓝球的可能性：' + bl + '/' + tot, rx, 198, 13, C.ink, 'left', true);
    T(r === tot ? '袋子里全是红球，摸出红球是一定的。' : (r === 0 ? '袋子里没有红球，摸出红球是不可能的。' : '红球越多，摸到红球的可能性越大。'), rx, 240, 12, C.ink2);
    T('可能性的大小可以用分数表示。', rx, 264, 12, C.ink3);
  }
  $('fb').textContent = '袋中有红球 ' + r + ' 个、蓝球 ' + bl + ' 个：摸到红球' + poss + '；摸 ' + n + ' 次，红球大约 ' + expR + ' 次。';
}
''',
    explain=dict(
        principle='事件发生的可能性有大有小：一定发生、可能发生、不可能发生。袋中红球和蓝球的个数决定了摸到它们可能性的大小，红球越多，摸到红球的可能性越大；可能性的大小可以用分数（红球个数 ÷ 总球数）表示。',
        howto='切换袋中球的数量（5红1蓝、3红3蓝、1红5蓝、6红、6蓝），再拖动摸球次数，看右侧红蓝两色的估计次数和可能性分数。',
        conclusion='全部是红球 → 摸出红球是一定的；没有红球 → 不可能；两种都有 → 可能，数量越多可能性越大。',
        pitfall='“可能”不等于“一定”，摸的次数多并不保证每种都摸到；可能性大小看球的数量占总数几分之几，不能只看红球个数的多少而忽略总数；每次摸球后要放回，否则总数会变。',
    ),
))

# ───────── 五上 第五单元 简易方程 ─────────
TOOLS.append(ptool(
    path='数学/小学/简易方程实验室.html', title='简易方程实验室', topic='简易方程', difficulty='中', priority='A', cognitive='分解',
    desc='用天平平衡演示等式的性质，拖动未知数 x 和已知数，看怎样一步步解方程',
    sub='天平两边同时减去同一个数，天平还平衡吗？',
    stats=[('a', '方程', '—'), ('b', '第 1 步', '—'), ('c', '第 2 步', '—'), ('d', '方程的解', '—')],
    controls=[('buttons', 'kind', '方程类型', [('add', 'x + a = b'), ('mul', 'ax = b'), ('mix', 'ax + b = c')], 'add', 'grid-column:1/-1'),
              ('range', 'x', '未知数 x', 1, 12, 1, 4), ('range', 'a', '数 a', 1, 9, 1, 3), ('range', 'b', '数 b', 1, 20, 1, 5)],
    script=r'''
function draw(){
  const W = clearBg();
  const x = S.x, a = S.a, b = S.b;
  let eq, steps, lval, rval, ltxt;
  if(S.kind === 'add'){
    ltxt = 'x + ' + a; rval = x + a; eq = 'x + ' + a + ' = ' + rval;
    lval = x + a;
    steps = ['两边同时减 ' + a + '：x = ' + rval + ' − ' + a, 'x = ' + x];
  } else if(S.kind === 'mul'){
    ltxt = a + 'x'; rval = a * x; eq = a + 'x = ' + rval;
    lval = a * x;
    steps = ['两边同时除以 ' + a + '：x = ' + rval + ' ÷ ' + a, 'x = ' + x];
  } else {
    ltxt = a + 'x + ' + b; rval = a * x + b; eq = a + 'x + ' + b + ' = ' + rval;
    lval = a * x + b;
    steps = ['两边同时减 ' + b + '：' + a + 'x = ' + a * x, '两边同时除以 ' + a + '：x = ' + a * x + ' ÷ ' + a, 'x = ' + x];
  }
  setStat('a', eq, C.blue);
  setStat('b', steps[0], C.teal);
  setStat('c', steps.length > 2 ? steps[1] : steps[steps.length - 1], C.amber);
  setStat('d', 'x = ' + x, C.blueD);
  // 天平
  const cx = 170, beamY = 104;
  T('天平平衡 = 等式成立', cx, 26, 13, C.blueD, 'center', true);
  seg(cx, beamY, cx, 240, C.ink2, 4);
  seg(cx - 50, 242, cx + 50, 242, C.ink2, 4);
  seg(cx - 110, beamY, cx + 110, beamY, C.ink2, 5);
  dot(cx, beamY, 5, C.ink);
  const lx = cx - 78, rx2 = cx + 78;
  seg(lx, beamY, lx, beamY + 34, C.ink3, 1.5); seg(rx2, beamY, rx2, beamY + 34, C.ink3, 1.5);
  box(lx - 62, beamY + 34, 124, 48, C.blueL, C.blue, 8);
  T(ltxt, lx, beamY + 58, 18, C.blueD, 'center', true);
  box(rx2 - 62, beamY + 34, 124, 48, C.tealL, C.teal, 8);
  T(rval + '', rx2, beamY + 58, 18, C.teal, 'center', true);
  T('=', cx, beamY + 58, 22, C.amber, 'center', true);
  // 右侧步骤
  const sx = 320;
  if(W - sx > 170){
    T('解方程', sx, 40, 14, C.blueD, 'left', true);
    T('方程：' + eq, sx, 80, 14, C.blue, 'left', true);
    steps.forEach((s, i) => {
      T('(' + (i + 1) + ') ' + s, sx, 122 + i * 34, 12.5, C.ink2);
    });
    T('解：x = ' + x, sx, 232, 18, C.amber, 'left', true);
    T('检验：把 x = ' + x + ' 代入原方程，', sx, 266, 11.5, C.ink3);
    T('左边 = ' + lval + ' = 右边 ✓', sx, 286, 11.5, C.teal);
  }
  $('fb').textContent = '方程 ' + eq + '：' + steps.join('，') + '，所以 x = ' + x + '。';
}
''',
    explain=dict(
        principle='等式像一架平衡的天平：等式两边同时加上或减去同一个数，同时乘或除以同一个不为 0 的数，等式仍然成立。利用等式的性质，可以一步步把方程变成“x = 几”的形式，这就是解方程。',
        howto='切换方程类型（x + a = b、ax = b、ax + b = c），拖动 x、a、b，看天平两边的式子和数值，以及右侧的解题步骤和检验。',
        conclusion='解方程就是利用等式的性质，把未知数 x 单独留在一边；求出解后要把 x 代回原方程检验，左右两边相等才是正确的解。',
        pitfall='等式两边必须同时进行相同的运算，不能只变一边；两边除以的数不能是 0；ax + b = c 要先减 b 再除以 a，顺序不能颠倒；写解时先写“解：”。',
    ),
))

# ───────── 五上 第七单元 数学广角——植树问题 ─────────
TOOLS.append(ptool(
    path='数学/小学/植树问题实验室.html', title='植树问题实验室', topic='数学广角——植树问题', difficulty='中', priority='B', cognitive='比较',
    desc='切换两端都栽、只栽一端、两端都不栽和围成一圈，拖动间隔数与间距，看棵数和间隔数的关系',
    sub='一条路每隔 5 米栽一棵树，8 个间隔能栽几棵？',
    stats=[('a', '间隔数', '—'), ('b', '棵数', '—'), ('c', '全长', '—'), ('d', '关系式', '—')],
    controls=[('buttons', 'type', '栽法', [('both', '两端都栽'), ('one', '只栽一端'), ('none', '两端不栽'), ('ring', '围成一圈')], 'both', 'grid-column:1/-1'),
              ('range', 'n', '间隔数', 2, 16, 1, 8), ('range', 'd', '间距', 2, 10, 1, 5)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, d = S.d;
  let trees, formula;
  if(S.type === 'both'){ trees = n + 1; formula = '棵数 = 间隔数 + 1'; }
  else if(S.type === 'one'){ trees = n; formula = '棵数 = 间隔数'; }
  else if(S.type === 'none'){ trees = n - 1; formula = '棵数 = 间隔数 − 1'; }
  else { trees = n; formula = '封闭图形：棵数 = 间隔数'; }
  setStat('a', n + ' 个间隔', C.blue);
  setStat('b', trees + ' 棵', C.teal);
  setStat('c', n * d + ' 米', C.amber);
  setStat('d', formula, C.ink2);
  const total = n * d;
  if(S.type === 'ring'){
    const cx = Math.min(W / 2, 320), cy = 178, r = 105;
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    for(let i = 0; i < n; i++){
      const a = i * 2 * Math.PI / n - Math.PI / 2;
      const px = cx + Math.cos(a) * r, py = cy + Math.sin(a) * r;
      seg(px, py, px, py + 6, '#8a6b3a', 3);
      dot(px, py - 4, 7, C.teal);
    }
    dot(cx, cy, 4, C.amber);
    T('圆形花坛：' + n + ' 个间隔，' + trees + ' 棵树', cx, cy - 14, 12, C.ink2, 'center');
    T('每段 ' + d + ' 米，周长 ' + total + ' 米', cx, cy + 16, 12, C.ink2, 'center');
  } else {
    const x0 = 50, x1 = Math.min(W - 50, 660);
    const span = x1 - x0, step = span / n, y = 180;
    seg(x0, y, x1, y, C.ink2, 4);
    for(let i = 0; i <= n; i++){
      const px = x0 + i * step;
      const planted = S.type === 'both' || (S.type === 'one' && i < n) || (S.type === 'none' && i > 0 && i < n);
      if(planted){
        seg(px, y, px, y - 10, '#8a6b3a', 4);
        dot(px, y - 22, 10, C.teal);
      }
      if(i < n) T(d + '米', px + step / 2, y + 44, 10.5, C.ink3, 'center');
    }
    T('全长 ' + total + ' 米 = ' + n + ' 个间隔 × ' + d + ' 米', x0, 80, 14, C.blueD, 'left', true);
    T(formula + ' → ' + trees + ' 棵', x0, 110, 14, C.teal, 'left', true);
  }
  $('fb').textContent = formula + '：' + n + ' 个间隔共栽 ' + trees + ' 棵，全长 ' + total + ' 米。';
}
''',
    explain=dict(
        principle='在一条线段上植树：两端都栽，棵数比间隔数多 1；只栽一端，棵数等于间隔数；两端都不栽，棵数比间隔数少 1。在封闭图形（如圆形花坛）上植树，棵数等于间隔数。全长 = 间隔数 × 间距。',
        howto='切换四种栽法，拖动间隔数和间距，数一数线上或圆上的树，观察棵数与间隔数的变化。',
        conclusion='先求间隔数（全长 ÷ 间距），再根据栽法判断棵数：两端都栽 +1，只栽一端不变，两端不栽 −1，封闭图形不变。',
        pitfall='不要死记“加 1”，要先判断是不是两端都栽；求全长时用间隔数乘间距，不是棵数乘间距；在圆形、正方形等封闭图形上植树，棵数 = 间隔数。',
    ),
))

# ───────── 五下 第一单元 观察物体（三） ─────────
TOOLS.append(ptool(
    path='数学/小学/观察物体三实验室.html', title='观察物体三实验室', topic='观察物体（三）', difficulty='中', priority='B', cognitive='投影',
    desc='切换小正方体搭成的立体图形，观察从正面、左面、上面看到的形状',
    sub='同一个立体图形，从不同方向看到的图形一样吗？',
    stats=[('a', '小正方体', '—'), ('b', '正面', '—'), ('c', '左面', '—'), ('d', '上面', '—')],
    controls=[('buttons', 'shape', '立体图形', [('stairs', '阶梯'), ('L', 'L 形'), ('cross', '十字塔'), ('corner', '拐角')], 'stairs', 'grid-column:1/-1'),
              ('buttons', 'view', '突出显示', [('front', '从正面看'), ('left', '从左面看'), ('top', '从上面看')], 'front', 'grid-column:1/-1')],
    script=r'''
const SHAPES = {
  stairs: [[0,0,0],[1,1,0],[2,2,2]],
  L: [[0,0,0],[0,0,0],[3,1,1]],
  cross: [[0,1,0],[1,2,1],[0,1,0]],
  corner: [[2,0,0],[1,0,0],[1,1,1]]
};
function draw(){
  const W = clearBg();
  const Hm = SHAPES[S.shape] || SHAPES.stairs;
  const cs = 32, dx = 15, dy = 12;
  const ox = 108, oy = 298;
  let cnt = 0;
  for(let i = 0; i < 3; i++) for(let j = 0; j < 3; j++) cnt += Hm[i][j];
  const front = [0,0,0], left = [0,0,0], top = [[0,0,0],[0,0,0],[0,0,0]];
  for(let j = 0; j < 3; j++){ let m = 0; for(let i = 0; i < 3; i++) m = Math.max(m, Hm[i][j]); front[j] = m; }
  for(let i = 0; i < 3; i++){ let m = 0; for(let j = 0; j < 3; j++) m = Math.max(m, Hm[i][j]); left[i] = m; }
  let topCnt = 0;
  for(let i = 0; i < 3; i++) for(let j = 0; j < 3; j++){ top[i][j] = Hm[i][j] > 0 ? 1 : 0; topCnt += top[i][j]; }
  const leftCols = [left[2], left[1], left[0]];
  setStat('a', cnt + ' 个小正方体', C.blue);
  setStat('b', front.join('、') + ' 列', C.teal);
  setStat('c', leftCols.join('、') + ' 列', C.amber);
  setStat('d', '共 ' + topCnt + ' 格', C.ink2);
  // 立体图
  T('立体图形（斜着看）', 34, 26, 13, C.blueD, 'left', true);
  for(let i = 0; i < 3; i++){
    for(let j = 0; j < 3; j++){
      const h = Hm[i][j];
      for(let k = 0; k < h; k++){
        const X = ox + j * cs + i * dx;
        const Y = oy - k * cs - i * dy;
        ctx.strokeStyle = C.blueD; ctx.lineWidth = 1.2;
        ctx.fillStyle = '#eef4fa';
        ctx.beginPath();
        ctx.moveTo(X, Y); ctx.lineTo(X + cs, Y); ctx.lineTo(X + cs + dx, Y - dy); ctx.lineTo(X + dx, Y - dy); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#c9d9ea';
        ctx.beginPath();
        ctx.moveTo(X + cs, Y); ctx.lineTo(X + cs + dx, Y - dy); ctx.lineTo(X + cs + dx, Y - dy + cs); ctx.lineTo(X + cs, Y + cs); ctx.closePath(); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#dbe7f3';
        ctx.beginPath(); ctx.rect(X, Y, cs, cs); ctx.fill(); ctx.stroke();
      }
    }
  }
  // 三视图面板
  const px0 = 326, gap = 96, cell = 20, gy = 86;
  const panels = [['front', '从正面看', front], ['left', '从左面看', leftCols], ['top', '从上面看', top]];
  panels.forEach((p, pi) => {
    const px = px0 + pi * gap;
    const active = S.view === p[0];
    T(p[1], px + cell * 1.5, 56, 11.5, active ? C.amber : C.ink2, 'center', active);
    box(px - 4, gy - 4, cell * 3 + 8, cell * 3 + 8, active ? C.amberL : '#faf9f5', active ? C.amber : C.border, 6);
    if(p[0] === 'top'){
      for(let i = 0; i < 3; i++) for(let j = 0; j < 3; j++){
        if(p[2][i][j]) box(px + j * cell, gy + i * cell, cell, cell, C.blue, C.blueD, 2);
        else box(px + j * cell, gy + i * cell, cell, cell, null, C.border, 2);
      }
    } else {
      for(let j = 0; j < 3; j++){
        for(let k = 0; k < 3; k++){
          const on = k < p[2][j];
          const yy = gy + (2 - k) * cell;
          if(on) box(px + j * cell, yy, cell, cell, C.blue, C.blueD, 2);
          else box(px + j * cell, yy, cell, cell, null, C.border, 2);
        }
      }
    }
  });
  T('从正面看：每列高度取这一列的最大值。', 330, 210, 11.5, C.ink3);
  T('从左面看：每行高度取这一行的最大值。', 330, 232, 11.5, C.ink3);
  T('从上面看：看每个位置有没有小正方体。', 330, 254, 11.5, C.ink3);
  if(S.view === 'front') T('正面：从左到右 ' + front.join('、'), 330, 292, 13, C.blue, 'left', true);
  else if(S.view === 'left') T('左面：从左到右 ' + leftCols.join('、'), 330, 292, 13, C.teal, 'left', true);
  else T('上面：有 ' + topCnt + ' 个位置有小正方体', 330, 292, 13, C.amber, 'left', true);
  $('fb').textContent = '这个立体图形由 ' + cnt + ' 个小正方体搭成；正面看有 ' + front.filter(v => v > 0).length + ' 列，上面看有 ' + topCnt + ' 格。';
}
''',
    explain=dict(
        principle='从不同的方向观察同一个立体图形，看到的平面图形可能不同。从正面看，每一列的高度等于这一列小正方体的最大高度；从左面看，每一行的高度等于这一行的最大高度；从上面看，只能看到每个位置有没有小正方体。',
        howto='切换“阶梯、L 形、十字塔、拐角”四个立体图形，再点“从正面看 / 从左面看 / 从上面看”，观察右侧三幅视图里被高亮的那一幅。',
        conclusion='同一个立体图形，从正面、左面、上面看到的形状通常不同；根据三视图也能还原出立体图形。',
        pitfall='看视图时要注意方向：从左边看时，左视图的左右对应物体的前后；被遮挡的小正方体也要算进总数；不能只数看得见的那一面。',
    ),
))

# ───────── 五下 第二单元 因数与倍数 ─────────
TOOLS.append(ptool(
    path='数学/小学/因数与倍数实验室.html', title='因数与倍数实验室', topic='因数与倍数', difficulty='中', priority='A', cognitive='比较',
    desc='选一个数，一对一对地找它的因数，或在 1~60 的方格中圈出它的倍数，认识质数与合数',
    sub='12 的因数有哪些？它有几个因数？是质数还是合数？',
    stats=[('a', '因数 / 倍数', '—'), ('b', '列举', '—'), ('c', '个数', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'mode', '看什么', [('factor', '找因数'), ('multiple', '找倍数')], 'factor', 'grid-column:1/-1'),
              ('range', 'n', '数 n', 2, 60, 1, 12)],
    script=r'''
function isPrime(n){
  if(n < 2) return false;
  for(let i = 2; i * i <= n; i++) if(n % i === 0) return false;
  return true;
}
function draw(){
  const W = clearBg();
  const n = S.n;
  let mult = [];
  if(S.mode === 'factor'){
    const fac = [];
    for(let i = 1; i <= n; i++) if(n % i === 0) fac.push(i);
    const pairs = [];
    for(let i = 1; i * i <= n; i++) if(n % i === 0) pairs.push(i + ' × ' + (n / i) + ' = ' + n);
    const kind = n === 1 ? '1 既不是质数也不是合数' : (isPrime(n) ? '质数（只有 1 和它本身）' : '合数（还有别的因数）');
    setStat('a', n + ' 的因数', C.blue);
    setStat('b', fac.join('、'), C.teal);
    setStat('c', '共 ' + fac.length + ' 个', C.amber);
    setStat('d', kind, C.ink2);
    T('用乘法一对一对地找 ' + n + ' 的因数', 34, 28, 13, C.blueD, 'left', true);
    pairs.forEach((p, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const px = 40 + col * 190, py = 56 + row * 44;
      box(px, py, 172, 34, i === 0 ? C.blueL : '#f6f4ef', C.blue, 6);
      T(p, px + 86, py + 17, 13, C.blueD, 'center', true);
    });
    const rx = 430;
    if(W - rx > 130){
      T('小提示', rx, 40, 13, C.blueD, 'left', true);
      T('一对一对找，不重不漏。', rx, 74, 12, C.ink2);
      T(n + ' = 1 × ' + n, rx, 106, 12, C.blue);
      T('质数只有 2 个因数，', rx, 142, 12, C.ink2);
      T('合数至少有 3 个因数。', rx, 162, 12, C.ink2);
      T('1 既不是质数也不是合数。', rx, 198, 12, C.amber);
    }
  } else {
    for(let k = 1; k <= 60; k++) if(k % n === 0) mult.push(k);
    setStat('a', n + ' 的倍数（60 以内）', C.blue);
    setStat('b', mult.slice(0, 5).join('、') + ' …', C.teal);
    setStat('c', '共 ' + mult.length + ' 个', C.amber);
    setStat('d', '一个数的倍数有无限多个', C.ink2);
    T('1 ~ 60 中 ' + n + ' 的倍数', 34, 28, 13, C.blueD, 'left', true);
    const x0 = 40, y0 = 54, cell = 32;
    for(let k = 1; k <= 60; k++){
      const idx = k - 1, col = idx % 10, row = Math.floor(idx / 10);
      const px = x0 + col * cell, py = y0 + row * cell;
      const on = k % n === 0;
      box(px, py, cell - 4, cell - 4, on ? C.blue : '#faf9f5', on ? C.blueD : C.border, 5);
      T(k + '', px + (cell - 4) / 2, py + (cell - 4) / 2, 11, on ? '#fff' : C.ink2, 'center', on);
    }
    const rx = 400;
    if(W - rx > 150){
      T('找倍数', rx, 40, 13, C.blueD, 'left', true);
      T('用这个数分别乘 1、2、3……', rx, 74, 12, C.ink2);
      T(n + ' × 1 = ' + n, rx, 106, 12.5, C.blue);
      T(n + ' × 2 = ' + n * 2, rx, 130, 12.5, C.blue);
      T(n + ' × 3 = ' + n * 3, rx, 154, 12.5, C.blue);
      T('……', rx, 178, 12.5, C.blue);
      if(n === 2) T('2 的倍数个位是 0、2、4、6、8。', rx, 218, 11.5, C.amber);
      else if(n === 5) T('5 的倍数个位是 0 或 5。', rx, 218, 11.5, C.amber);
      else if(n === 3) T('3 的倍数：各位数字之和是 3 的倍数。', rx, 218, 11.5, C.amber);
      else T('最小的倍数是它本身。', rx, 218, 11.5, C.amber);
    }
  }
  if(S.mode === 'factor'){
    $('fb').textContent = n + ' 的因数有 ' + (function(){ const f = []; for(let i = 1; i <= n; i++) if(n % i === 0) f.push(i); return f.join('、'); })() + '；' + (n === 1 ? '1 既不是质数也不是合数。' : (isPrime(n) ? n + ' 是质数。' : n + ' 是合数。'));
  } else {
    $('fb').textContent = n + ' 的倍数有无限多个，60 以内有 ' + mult.length + ' 个：' + mult.slice(0, 5).join('、') + '……';
  }
}
''',
    explain=dict(
        principle='在整数除法中，如果商是整数而没有余数，我们就说被除数是除数的倍数，除数是被除数的因数。一个数的因数是有限的，最小是 1，最大是它本身；一个数的倍数是无限的，最小是它本身。只有 1 和它本身两个因数的数叫质数，除了 1 和它本身还有别的因数的数叫合数，1 既不是质数也不是合数。',
        howto='切换“找因数 / 找倍数”，拖动数 n：找因数时看乘法算式一对一对地列出因数；找倍数时看 1~60 方格中被圈出的数。',
        conclusion='找因数：一对一对地找；找倍数：用 n 分别乘 1、2、3……；因数个数只有 2 个的是质数，3 个及以上的是合数。',
        pitfall='1 既不是质数也不是合数；2 是最小的质数，也是唯一的偶质数；找因数时不要漏掉 1 和它本身；一个数的倍数和因数不要混淆。',
    ),
))

# ───────── 五下 第三单元 长方体和正方体 ─────────
TOOLS.append(ptool(
    path='数学/小学/长方体和正方体实验室.html', title='长方体和正方体实验室', topic='长方体和正方体', difficulty='中', priority='A', cognitive='分解',
    desc='拖动长、宽、高，看长方体的立体图，实时计算表面积、体积和棱长和',
    sub='长 4、宽 3、高 2 的长方体，表面积和体积各是多少？',
    stats=[('a', '长宽高', '—'), ('b', '表面积', '—'), ('c', '体积', '—'), ('d', '棱长和', '—')],
    controls=[('buttons', 'mode', '突出公式', [('area', '表面积'), ('vol', '体积'), ('edge', '棱长和')], 'area', 'grid-column:1/-1'),
              ('range', 'a', '长', 1, 10, 1, 4), ('range', 'b', '宽', 1, 10, 1, 3), ('range', 'c', '高', 1, 10, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = S.c;
  const mx = Math.max(a, b, c);
  const sc = Math.min(16, 140 / mx);
  const w = a * sc, h = c * sc;
  const dep = b * sc * 0.5;
  const dx = Math.round(dep * 0.8), dy = Math.round(dep * 0.6);
  const x0 = 60, y0 = 90;
  const S1 = 2 * (a * b + b * c + a * c), V = a * b * c, E = 4 * (a + b + c);
  setStat('a', '长 ' + a + '，宽 ' + b + '，高 ' + c + (a === b && b === c ? '（正方体）' : ''), C.blue);
  setStat('b', '表面积 = ' + S1 + ' 平方单位', C.teal);
  setStat('c', '体积 = ' + V + ' 立方单位', C.amber);
  setStat('d', '棱长和 = ' + E + ' 单位', C.ink2);
  // 后面（虚线）
  ctx.setLineDash([4, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.4;
  ctx.strokeRect(x0 + dx, y0 - dy, w, h);
  ctx.setLineDash([]);
  // 前面
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blueD; ctx.lineWidth = 1.6;
  ctx.fillRect(x0, y0, w, h); ctx.strokeRect(x0, y0, w, h);
  // 上面
  ctx.fillStyle = C.tealL; ctx.strokeStyle = C.teal;
  ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + dx, y0 - dy); ctx.lineTo(x0 + w + dx, y0 - dy); ctx.lineTo(x0 + w, y0); ctx.closePath(); ctx.fill(); ctx.stroke();
  // 右面
  ctx.fillStyle = C.amberL; ctx.strokeStyle = C.amber;
  ctx.beginPath(); ctx.moveTo(x0 + w, y0); ctx.lineTo(x0 + w + dx, y0 - dy); ctx.lineTo(x0 + w + dx, y0 + h - dy); ctx.lineTo(x0 + w, y0 + h); ctx.closePath(); ctx.fill(); ctx.stroke();
  // 棱
  seg(x0, y0 + h, x0 + dx, y0 + h - dy, C.blueD, 1.6);
  seg(x0 + w, y0 + h, x0 + w + dx, y0 + h - dy, C.blueD, 1.6);
  seg(x0 + dx, y0 + h - dy, x0 + w + dx, y0 + h - dy, C.blueD, 1.6);
  // 标注
  T('长 ' + a, x0 + w * 0.3, y0 + h + 18, 12, C.blue, 'center', true);
  T('高 ' + c, x0 - 8, y0 + h / 2, 12, C.amber, 'right', true);
  T('宽 ' + b, x0 + w + dx * 0.5 + 8, y0 + h - dy * 0.5 + 6, 12, C.teal, 'left', true);
  // 右侧公式
  const rx = 310;
  if(W - rx > 150){
    const rows = [
      ['表面积', 'S = 2(ab + bc + ac)', '= 2×(' + a + '×' + b + ' + ' + b + '×' + c + ' + ' + a + '×' + c + ')', '= ' + S1 + ' 平方单位', 'area'],
      ['体积', 'V = abh', '= ' + a + '×' + b + '×' + c, '= ' + V + ' 立方单位', 'vol'],
      ['棱长和', 'L = 4(a + b + h)', '= 4×(' + a + ' + ' + b + ' + ' + c + ')', '= ' + E + ' 单位', 'edge']
    ];
    rows.forEach((r, i) => {
      const y = 66 + i * 82, on = S.mode === r[4];
      box(rx, y - 22, Math.min(W - rx - 20, 360), 74, on ? C.amberL : '#faf9f5', on ? C.amber : C.border, 8);
      T(r[0] + '　' + r[1], rx + 12, y - 6, 12.5, on ? C.amber : C.blueD, 'left', true);
      T(r[2] + '　' + r[3], rx + 12, y + 20, 12.5, C.ink2);
    });
    T('体积 = 底面积 × 高 = ' + (a * b) + ' × ' + c + ' = ' + V, rx, 310, 11.5, C.ink3);
  }
  $('fb').textContent = '长 ' + a + '、宽 ' + b + '、高 ' + c + ' 的长方体：表面积 ' + S1 + '，体积 ' + V + '，棱长和 ' + E + '。';
}
''',
    explain=dict(
        principle='长方体有 6 个面、12 条棱、8 个顶点。相对的面完全相同，相对的棱长度相等。表面积 = 2×(长×宽 + 宽×高 + 长×高)；体积 = 长×宽×高 = 底面积×高；棱长和 = 4×(长 + 宽 + 高)。正方体是长、宽、高都相等的长方体。',
        howto='切换要突出的公式（表面积 / 体积 / 棱长和），拖动长、宽、高，观察立体图形和右侧三个公式的数值变化。',
        conclusion='表面积是 6 个面的面积总和；体积是所占空间的大小；棱长和是 12 条棱的长度总和。',
        pitfall='表面积不要漏乘 2；体积单位是立方单位，面积单位是平方单位，不要混淆；计算表面积时要看清题目是否要求去掉某些面（如无盖盒子）。',
    ),
))

# ───────── 五下 第五单元 图形的运动（三） ─────────
TOOLS.append(ptool(
    path='数学/小学/图形的运动三实验室.html', title='图形的运动三实验室', topic='图形的运动（三）', difficulty='中', priority='B', cognitive='投影',
    desc='选择一个图形，绕点 O 顺时针或逆时针旋转，看旋转前后对应点的位置变化',
    sub='图形绕点 O 顺时针旋转 90°，形状和大小会变吗？',
    stats=[('a', '旋转中心', '—'), ('b', '方向与角度', '—'), ('c', '对应点', '—'), ('d', '特点', '—')],
    controls=[('buttons', 'shape', '图形', [('flag', '小旗'), ('L', 'L 形'), ('tri', '三角形')], 'flag', 'grid-column:1/-1'),
              ('buttons', 'dir', '方向', [('cw', '顺时针'), ('ccw', '逆时针')], 'cw', 'grid-column:1/-1'),
              ('range', 'ang', '旋转角度', 0, 360, 15, 90)],
    script=r'''
const SHAPES = {
  flag: {pts: [[0,0],[3,0],[3,1],[1,1],[1,3],[0,3]], c: [1.5,1.5]},
  L: {pts: [[0,0],[4,0],[4,1],[1,1],[1,4],[0,4]], c: [2,2]},
  tri: {pts: [[0,0],[4,0],[0,3]], c: [1.5,1]}
};
function draw(){
  const W = clearBg();
  const sh = SHAPES[S.shape] || SHAPES.flag;
  const ang = S.ang, th = (S.dir === 'cw' ? 1 : -1) * ang * Math.PI / 180;
  const cell = 24, ox = 190, oy = 180;
  const G = (x, y) => [ox + x * cell, oy - y * cell];
  const rot = (p) => {
    const dx = p[0] - sh.c[0], dy = p[1] - sh.c[1];
    return [sh.c[0] + dx * Math.cos(th) + dy * Math.sin(th), sh.c[1] - dx * Math.sin(th) + dy * Math.cos(th)];
  };
  const rp = sh.pts.map(rot);
  const p1 = sh.pts[1], r1 = rp[1];
  const f1 = v => Math.round(v * 10) / 10;
  setStat('a', '绕点 O (' + sh.c[0] + ', ' + sh.c[1] + ')', C.blue);
  setStat('b', (S.dir === 'cw' ? '顺时针' : '逆时针') + ' ' + ang + '°', C.teal);
  setStat('c', '(' + p1[0] + ', ' + p1[1] + ') → (' + f1(r1[0]) + ', ' + f1(r1[1]) + ')', C.amber);
  setStat('d', '形状、大小不变，位置和方向变了', C.ink2);
  for(let i = -5; i <= 5; i++){
    seg(ox + i * cell, oy - 5 * cell, ox + i * cell, oy + 5 * cell, i === 0 ? C.ink2 : '#e9e7e0', i === 0 ? 1.5 : 1);
    seg(ox - 5 * cell, oy + i * cell, ox + 5 * cell, oy + i * cell, i === 0 ? C.ink2 : '#e9e7e0', i === 0 ? 1.5 : 1);
  }
  function poly(pts, fill, stroke){
    ctx.beginPath();
    pts.forEach((p, i) => { const q = G(p[0], p[1]); if(i === 0) ctx.moveTo(q[0], q[1]); else ctx.lineTo(q[0], q[1]); });
    ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = stroke; ctx.lineWidth = 2; ctx.stroke();
  }
  poly(sh.pts, C.blueL, C.blue);
  poly(rp, C.tealL, C.teal);
  const c0 = G(sh.c[0], sh.c[1]);
  const a0 = G(p1[0], p1[1]), a1 = G(r1[0], r1[1]);
  seg(c0[0], c0[1], a0[0], a0[1], C.blue, 1.2);
  seg(c0[0], c0[1], a1[0], a1[1], C.teal, 1.2);
  dot(c0[0], c0[1], 4.5, C.amber);
  dot(a0[0], a0[1], 3.5, C.blue); dot(a1[0], a1[1], 3.5, C.teal);
  T('O', c0[0] + 8, c0[1] - 10, 12, C.amber, 'left', true);
  T('A', a0[0] + 6, a0[1] - 8, 11, C.blue, 'left', true);
  T('A′', a1[0] + 6, a1[1] - 8, 11, C.teal, 'left', true);
  if(ang > 0){
    const sA = Math.atan2(a0[1] - c0[1], a0[0] - c0[0]);
    const sB = Math.atan2(a1[1] - c0[1], a1[0] - c0[0]);
    ctx.beginPath(); ctx.arc(c0[0], c0[1], 36, sA, sB, S.dir !== 'cw');
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.stroke();
    T(ang + '°', c0[0] + 42, c0[1] - 22, 12, C.amber, 'left', true);
  }
  T('蓝色：旋转前　青绿：旋转后', 34, 26, 12, C.ink2, 'left');
  T('点 A 绕点 O 旋转到 A′', 34, 48, 12, C.ink3, 'left');
  const rx = 380;
  if(W - rx > 150){
    T('旋转三要素', rx, 40, 13, C.blueD, 'left', true);
    T('① 旋转中心：点 O (' + sh.c[0] + ', ' + sh.c[1] + ')', rx, 80, 12.5, C.ink2);
    T('② 旋转方向：' + (S.dir === 'cw' ? '顺时针' : '逆时针'), rx, 108, 12.5, C.ink2);
    T('③ 旋转角度：' + ang + '°', rx, 136, 12.5, C.ink2);
    T('对应点到旋转中心的距离相等，', rx, 180, 12, C.ink3);
    T('每组对应点与旋转中心连线的', rx, 202, 12, C.ink3);
    T('夹角都等于旋转角。', rx, 224, 12, C.ink3);
  }
  $('fb').textContent = '把图形绕点 O ' + (S.dir === 'cw' ? '顺时针' : '逆时针') + '旋转 ' + ang + '°，点 (' + p1[0] + ', ' + p1[1] + ') 转到 (' + f1(r1[0]) + ', ' + f1(r1[1]) + ')。';
}
''',
    explain=dict(
        principle='旋转有三要素：旋转中心、旋转方向（顺时针或逆时针）、旋转角度。图形旋转后，形状和大小不变，只是位置和方向变了；对应点到旋转中心的距离相等，每组对应点与旋转中心连线的夹角都等于旋转角。',
        howto='选择图形和方向，拖动“旋转角度”滑杆，看原图形（蓝色）和旋转后图形（青绿色）的位置关系，以及点 A 旋转到 A′ 的坐标变化。',
        conclusion='旋转不改变图形的形状和大小；旋转中心固定不动，其他每个点都绕旋转中心转过相同的角度。',
        pitfall='旋转方向要看清是顺时针还是逆时针；角度是绕旋转中心转过的角度，不是图形某个角；旋转后的对应点要用“绕中心转相同角度、距离不变”来找。',
    ),
))

# ───────── 五下 第六单元 分数的加法和减法 ─────────
TOOLS.append(ptool(
    path='数学/小学/分数加减法实验室.html', title='分数加减法实验室', topic='分数的加法和减法', difficulty='中', priority='A', cognitive='分解',
    desc='拖动两个分数，看异分母分数怎样通分、相加或相减，再把结果约成最简分数',
    sub='3/4 + 1/6 为什么要先通分？',
    stats=[('a', '算式', '—'), ('b', '通分', '—'), ('c', '相加 / 相减', '—'), ('d', '最简结果', '—')],
    controls=[('buttons', 'op', '运算', [('add', '加法'), ('sub', '减法')], 'add', 'grid-column:1/-1'),
              ('range', 'n1', '分子 1', 1, 11, 1, 3), ('range', 'd1', '分母 1', 2, 12, 1, 4),
              ('range', 'n2', '分子 2', 1, 11, 1, 1), ('range', 'd2', '分母 2', 2, 12, 1, 6)],
    script=r'''
function gcd(a, b){ a = Math.abs(a); b = Math.abs(b); while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function lcm(a, b){ return a * b / gcd(a, b); }
function draw(){
  const W = clearBg();
  let f1 = [Math.min(Math.max(S.n1, 1), S.d1 - 1), S.d1];
  let f2 = [Math.min(Math.max(S.n2, 1), S.d2 - 1), S.d2];
  if(S.op === 'sub' && f1[0] / f1[1] < f2[0] / f2[1]){ const t = f1; f1 = f2; f2 = t; }
  const l = lcm(f1[1], f2[1]);
  const a1 = f1[0] * (l / f1[1]), a2 = f2[0] * (l / f2[1]);
  const num = S.op === 'add' ? a1 + a2 : a1 - a2;
  const g = gcd(num, l);
  const rn = num / g, rd = l / g;
  const fr = x => x[0] + '/' + x[1];
  const sign = S.op === 'add' ? ' + ' : ' − ';
  setStat('a', fr(f1) + sign + fr(f2), C.blue);
  setStat('b', '通分：' + a1 + '/' + l + sign + a2 + '/' + l, C.teal);
  setStat('c', '= ' + num + '/' + l, C.amber);
  setStat('d', '= ' + rn + '/' + rd + (rd === 1 ? ' = ' + rn : ''), C.blueD);
  const bx = 40, bw = Math.min(W - 100, 430), bh = 30;
  const ys = [64, 112, 172];
  T('画图理解', bx, 36, 13, C.blueD, 'left', true);
  function bar(y, frac, col, lbl){
    box(bx, y, bw, bh, '#f6f4ef', C.border, 6);
    box(bx, y, bw * Math.min(frac, 1), bh, col, null, 6);
    T(lbl, bx + bw + 10, y + bh / 2, 13, C.ink, 'left', true);
  }
  bar(ys[0], f1[0] / f1[1], C.blue, fr(f1));
  bar(ys[1], f2[0] / f2[1], C.teal, fr(f2));
  const res = rn / rd;
  bar(ys[2], Math.min(res, 1), C.amber, fr([rn, rd]));
  if(res > 1) box(bx, ys[2] + bh + 4, bw * Math.min(res - 1, 1), bh, C.amber, null, 6);
  if(l <= 24){
    const cw = bw / l;
    for(let i = 1; i < l; i++) seg(bx + i * cw, ys[2], bx + i * cw, ys[2] + bh, '#fff', 1);
  }
  T('通分：' + fr(f1) + ' = ' + a1 + '/' + l + '，' + fr(f2) + ' = ' + a2 + '/' + l, bx, 266, 12.5, C.ink2);
  T('计算：' + a1 + '/' + l + sign + a2 + '/' + l + ' = ' + num + '/' + l + '，分子分母同时除以 ' + g + ' 得 ' + fr([rn, rd]), bx, 290, 12.5, C.ink2);
  $('fb').textContent = fr(f1) + sign + fr(f2) + ' = ' + a1 + '/' + l + sign + a2 + '/' + l + ' = ' + num + '/' + l + ' = ' + fr([rn, rd]) + '。';
}
''',
    explain=dict(
        principle='同分母分数相加减，分母不变，只把分子相加减；异分母分数相加减，因为分数单位不同不能直接相加减，要先通分（化成同分母分数），再按同分母分数加减法计算，最后能约分的要约成最简分数。',
        howto='切换加法、减法，拖动两个分数的分子和分母，看左侧三条分数条（蓝、青绿、琥珀）的长度变化和下面的通分、约分过程。',
        conclusion='异分母分数加减法：先通分 → 分子相加减 → 结果能约分就约分；计算结果要化成最简分数，是假分数时可以化成带分数或整数。',
        pitfall='分母不同时不能直接把分子分母分别相加（如 1/2 + 1/3 ≠ 2/5）；通分要用分母的最小公倍数作公分母；结果一定要约分；减法中被减数比减数小时要交换顺序。',
    ),
))

# ───────── 五下 第七单元 折线统计图 ─────────
TOOLS.append(ptool(
    path='数学/小学/折线统计图实验室.html', title='折线统计图实验室', topic='折线统计图', difficulty='中', priority='B', cognitive='投影',
    desc='拖动月份个数和波动大小，看单式和复式折线统计图，读一读最高、最低和变化趋势',
    sub='折线统计图和条形统计图有什么不同？',
    stats=[('a', '首尾变化', '—'), ('b', '最高 / 最低', '—'), ('c', '平均数', '—'), ('d', '变化趋势', '—')],
    controls=[('buttons', 'mode', '类型', [('single', '单式'), ('double', '复式（甲乙）')], 'single', 'grid-column:1/-1'),
              ('range', 'n', '月份个数', 4, 10, 1, 6), ('range', 'amp', '波动大小', 1, 5, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, amp = S.amp, dbl = S.mode === 'double';
  const A = [], B = [];
  for(let i = 0; i < n; i++){
    let va = 42 + i * 2 + Math.round(amp * Math.sin(i * 1.3));
    let vb = 30 + i * 3 + Math.round(amp * Math.cos(i * 0.9));
    A.push(Math.max(8, Math.min(96, va))); B.push(Math.max(8, Math.min(96, vb)));
  }
  const mx = Math.max.apply(null, A), mn = Math.min.apply(null, A);
  const avg = A.reduce((s, v) => s + v, 0) / n;
  const avgB = B.reduce((s, v) => s + v, 0) / n;
  setStat('a', '第1月 ' + A[0] + ' → 第' + n + '月 ' + A[n - 1], C.blue);
  setStat('b', '最高 ' + mx + '，最低 ' + mn, C.teal);
  setStat('c', '甲平均 ' + avg.toFixed(1) + (dbl ? '，乙 ' + avgB.toFixed(1) : ''), C.amber);
  setStat('d', A[n - 1] >= A[0] ? '总体呈上升趋势' : '总体呈下降趋势', C.ink2);
  const x0 = 60, x1 = W - 40, y0 = 62, y1 = 282;
  seg(x0, y0, x0, y1, C.ink2, 1.6); seg(x0, y1, x1, y1, C.ink2, 1.6);
  for(let v = 0; v <= 100; v += 20){
    const y = y1 - v / 100 * (y1 - y0);
    seg(x0, y, x1, y, '#eceae3', 1);
    T(v + '', x0 - 8, y, 10, C.ink3, 'right');
  }
  T('单位：件', x0 - 8, y0 - 18, 10.5, C.ink3, 'right');
  const stepX = (x1 - x0) / (n - 1);
  for(let i = 0; i < n; i++){
    const x = x0 + i * stepX;
    seg(x, y1, x, y1 + 4, C.ink3, 1);
    T((i + 1) + '月', x, y1 + 16, 10.5, C.ink2, 'center');
  }
  function line(arr, col, dy){
    ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.beginPath();
    arr.forEach((v, i) => { const x = x0 + i * stepX, y = y1 - v / 100 * (y1 - y0); if(i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y); });
    ctx.stroke();
    arr.forEach((v, i) => {
      const x = x0 + i * stepX, y = y1 - v / 100 * (y1 - y0);
      dot(x, y, 3.6, col);
      T(v + '', x, y - 12 + (dy || 0), 10, col, 'center', true);
    });
  }
  line(A, C.blue, 0);
  if(dbl) line(B, C.teal, 16);
  if(dbl){
    box(x1 - 120, y0 - 32, 12, 8, C.blue, null, 2); T('甲', x1 - 104, y0 - 28, 11, C.ink2);
    box(x1 - 74, y0 - 32, 12, 8, C.teal, null, 2); T('乙', x1 - 58, y0 - 28, 11, C.ink2);
  }
  T('折线统计图：既能看出数量的多少，又能看出增减变化。', x0, 316, 11.5, C.ink3);
  $('fb').textContent = '折线统计图' + (dbl ? '（复式）' : '') + '：第1月 ' + A[0] + '，第' + n + '月 ' + A[n - 1] + '，最高 ' + mx + '，最低 ' + mn + '，平均 ' + avg.toFixed(1) + '。';
}
''',
    explain=dict(
        principle='折线统计图用点表示数量的多少，用线段把点连起来表示数量的增减变化。它既能看出数量的多少，又能清楚地看出数量的增减变化趋势。复式折线统计图可以同时表示两组数据，方便比较。',
        howto='切换单式 / 复式，拖动月份个数和波动大小，读一读折线图上的最高点、最低点、起点终点和平均数的变化。',
        conclusion='折线统计图最大的特点是能反映变化趋势：线向上表示增加，线向下表示减少，线越陡变化越大。',
        pitfall='读图时先看清横轴和纵轴各表示什么；画折线统计图时，点要用尺子连线，并在点旁标出数据；复式折线图要看清图例，区分哪条线是哪组数据。',
    ),
))

# ───────── 五下 第八单元 数学广角——找次品 ─────────
TOOLS.append(ptool(
    path='数学/小学/找次品实验室.html', title='找次品实验室', topic='数学广角——找次品', difficulty='高', priority='B', cognitive='分解',
    desc='改变零件个数，看用天平找 1 个轻一些的次品，最少称几次，每次怎样分成 3 份',
    sub='9 个零件中有 1 个次品（轻一些），至少称几次能保证找出来？',
    stats=[('a', '零件数', '—'), ('b', '最少称量次数', '—'), ('c', '第 1 次分组', '—'), ('d', '方法', '—')],
    controls=[('range', 'n', '零件个数', 3, 27, 1, 9)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n;
  const times = Math.ceil(Math.log(n) / Math.log(3));
  let cur = n;
  const levels = [];
  let first = '';
  while(cur > 1){
    const a = Math.ceil(cur / 3);
    const b = Math.ceil((cur - a) / 2);
    const c = cur - a - b;
    const g = [a, b, c];
    levels.push({cur: cur, g: g});
    if(levels.length === 1) first = g.join('、');
    cur = a;
  }
  setStat('a', n + ' 个（1 个轻一些）', C.blue);
  setStat('b', '至少 ' + times + ' 次', C.teal);
  setStat('c', first, C.amber);
  setStat('d', '每次尽量平均分成 3 份', C.ink2);
  const cx = Math.min(W * 0.42, 300);
  levels.forEach((lv, li) => {
    const y = 50 + li * 78;
    T('第 ' + (li + 1) + ' 次：' + lv.cur + ' 个 → ' + lv.g.join(' + ') + ' = ' + lv.cur, 34, y, 12.5, li === 0 ? C.blueD : C.ink2, 'left', li === 0);
    const bx = cx - 100;
    lv.g.forEach((gv, gi) => {
      const x = bx + gi * 100;
      const worst = gi === 0;
      box(x, y + 16, 82, 38, worst ? C.amberL : '#f6f4ef', worst ? C.amber : C.border, 8);
      T(gv + ' 个', x + 41, y + 35, 14, worst ? C.amber : C.ink2, 'center', worst);
      if(gi === 0) T('最坏情况', x + 41, y + 66, 10, C.amber, 'center');
      else if(gi === 1) T('或较轻', x + 41, y + 66, 10, C.ink3, 'center');
      else T('平衡时在这份', x + 41, y + 66, 10, C.ink3, 'center');
    });
  });
  const ry = Math.min(50 + levels.length * 78 + 6, 320);
  T('结论：把待测零件平均分成 3 份，称 1 次就能确定次品在哪一份。', 34, ry, 12, C.teal);
  $('fb').textContent = n + ' 个零件中找 1 个次品（轻一些），至少称 ' + times + ' 次；第 1 次分成 ' + first + '。';
}
''',
    explain=dict(
        principle='找次品时，把待测物品尽量平均分成 3 份，用天平称其中两份：如果平衡，次品在第三份；如果不平衡，次品在较轻（或较重）的那一份。这样每称一次就能把范围缩小到原来的三分之一，所以称量次数最少。',
        howto='拖动零件个数（3~27），看左侧每一层的分组（每行 3 个框，琥珀色是最坏情况要进入的下一层），以及“最少称量次数”。',
        conclusion='保证找出次品的最少次数，是使 3 的若干次方 ≥ 零件个数的最小次数；每次把物品尽量平均分成 3 份。',
        pitfall='要“保证”找出，必须考虑最坏情况；分成 3 份要尽量平均，不能分得相差太大；天平两边放的个数要相同；不知次品轻重时第一次分组要更谨慎。',
    ),
))
