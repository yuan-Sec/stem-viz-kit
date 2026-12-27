# -*- coding: utf-8 -*-
"""数学 · 补齐（六）：小学六年级 13 个缺单元（人教版）。"""
from math_primary_lib import ptool

TOOLS = []

# ───────── 六上 第一单元 分数乘法 ─────────
TOOLS.append(ptool(
    path='数学/小学/分数乘法实验室.html', title='分数乘法实验室', topic='分数乘法', difficulty='中', priority='A', cognitive='投影',
    desc='拖动两个分数，用面积模型（正方形分格涂色）看分数乘分数的意义和计算',
    sub='3/4 × 2/3 为什么等于 1/2？画图看一看。',
    stats=[('a', '算式', '—'), ('b', '意义', '—'), ('c', '积（未约分）', '—'), ('d', '最简结果', '—')],
    controls=[('range', 'n1', '分子 1', 1, 9, 1, 3), ('range', 'd1', '分母 1', 2, 10, 1, 4),
              ('range', 'n2', '分子 2', 1, 9, 1, 2), ('range', 'd2', '分母 2', 2, 10, 1, 3)],
    script=r'''
function gcd(a, b){ a = Math.abs(a); b = Math.abs(b); while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function draw(){
  const W = clearBg();
  const d1 = S.d1, d2 = S.d2;
  const n1 = Math.min(Math.max(S.n1, 1), d1 - 1), n2 = Math.min(Math.max(S.n2, 1), d2 - 1);
  const num = n1 * n2, den = d1 * d2, g = gcd(num, den), rn = num / g, rd = den / g;
  setStat('a', n1 + '/' + d1 + ' × ' + n2 + '/' + d2, C.blue);
  setStat('b', '求 ' + n1 + '/' + d1 + ' 的 ' + n2 + '/' + d2 + ' 是多少', C.ink2);
  setStat('c', '= ' + num + '/' + den, C.amber);
  setStat('d', '= ' + rn + '/' + rd, C.blueD);
  const side = Math.min(210, W * 0.42);
  const x0 = 50, y0 = 72;
  const cw = side / d1, ch = side / d2;
  for(let i = 0; i < d2; i++){
    for(let j = 0; j < d1; j++){
      const colOn = j < n1, rowOn = i < n2;
      let fill = '#fff';
      if(colOn && rowOn) fill = C.amberL;
      else if(colOn) fill = C.blueL;
      else if(rowOn) fill = C.tealL;
      box(x0 + j * cw, y0 + i * ch, cw, ch, fill, C.border, 0);
    }
  }
  ctx.strokeStyle = C.blueD; ctx.lineWidth = 2; ctx.strokeRect(x0, y0, side, side);
  // 涂色部分边框
  if(n1 > 0 && n2 > 0){
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2;
    ctx.strokeRect(x0, y0, n1 * cw, n2 * ch);
  }
  T('整个正方形表示“1”', x0, y0 - 20, 12, C.ink2, 'left');
  T('蓝色：' + n1 + '/' + d1 + '　青绿：' + n2 + '/' + d2 + '　琥珀：重叠部分', x0, y0 + side + 22, 12, C.ink2, 'left');
  T('重叠 ' + n1 + ' × ' + n2 + ' = ' + num + ' 小格，共 ' + d1 + ' × ' + d2 + ' = ' + den + ' 小格', x0, y0 + side + 46, 12, C.ink2, 'left');
  const rx = x0 + side + 34;
  if(W - rx > 150){
    T('怎么算', rx, 46, 14, C.blueD, 'left', true);
    T('① 分数乘分数，用分子相乘的积作分子，', rx, 84, 12.5, C.ink2);
    T('   分母相乘的积作分母：', rx, 104, 12.5, C.ink2);
    T('   ' + n1 + '×' + n2 + ' / ' + d1 + '×' + d2 + ' = ' + num + '/' + den, rx + 12, 130, 14, C.blue, 'left', true);
    T('② 能约分的要约分：分子分母同时除以 ' + g, rx, 170, 12.5, C.ink2);
    T('   ' + num + '/' + den + ' = ' + rn + '/' + rd, rx + 12, 196, 15, C.amber, 'left', true);
    T('意义：求一个数的几分之几是多少，', rx, 236, 12, C.ink3);
    T('用乘法计算。', rx, 256, 12, C.ink3);
    T('可以先约分再乘，算得更简便。', rx, 286, 12, C.teal);
  }
  $('fb').textContent = n1 + '/' + d1 + ' × ' + n2 + '/' + d2 + ' = ' + num + '/' + den + ' = ' + rn + '/' + rd + '。';
}
''',
    explain=dict(
        principle='分数乘分数，表示求一个分数的几分之几是多少。用面积模型看：把单位“1”平均分成 d1 列，取 n1 列；再平均分成 d2 行，取 n2 行；两次取的重叠部分是 n1×n2 个小格，而总共有 d1×d2 个小格，所以积是 (n1×n2)/(d1×d2)。计算法则：分子乘分子作分子，分母乘分母作分母，能约分的要先约分。',
        howto='拖动两个分数的分子和分母，看左侧正方形中蓝色（第一个分数）、青绿色（第二个分数）和琥珀色（重叠部分）的变化，以及右侧的计算步骤。',
        conclusion='分数乘分数 = 分子相乘 ÷ 分母相乘；先约分再乘更简便；结果要化成最简分数。',
        pitfall='约分时是分子和分母约，不是分子和分子约；带分数要先化成假分数再乘；不能把分子乘分子后分母不变；0 乘任何数都得 0。',
    ),
))

# ───────── 六上 第二单元 位置与方向（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/位置与方向二实验室.html', title='位置与方向二实验室', topic='位置与方向（二）', difficulty='中', priority='B', cognitive='投影',
    desc='拖动角度和距离，看目标在观测点的什么方向、多远，学会用“方向 + 距离”确定位置',
    sub='怎样描述一个物体相对于观测点的位置？',
    stats=[('a', '方向', '—'), ('b', '距离', '—'), ('c', '位置描述', '—'), ('d', '坐标（单位）', '—')],
    controls=[('range', 'ang', '方向角（从正北顺时针）', 0, 360, 15, 60), ('range', 'dist', '距离', 1, 8, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = ((S.ang % 360) + 360) % 360, dist = S.dist;
  let dirTxt;
  if(a === 0) dirTxt = '正北';
  else if(a === 90) dirTxt = '正东';
  else if(a === 180) dirTxt = '正南';
  else if(a === 270) dirTxt = '正西';
  else if(a < 90) dirTxt = '北偏东 ' + a + '°';
  else if(a < 180) dirTxt = '南偏东 ' + (180 - a) + '°';
  else if(a < 270) dirTxt = '南偏西 ' + (a - 180) + '°';
  else dirTxt = '北偏西 ' + (360 - a) + '°';
  const dx = Math.sin(a * Math.PI / 180) * dist, dy = Math.cos(a * Math.PI / 180) * dist;
  setStat('a', dirTxt, C.blue);
  setStat('b', dist + ' 个单位', C.teal);
  setStat('c', '在观测点 ' + dirTxt + ' 方向 ' + dist + ' 个单位处', C.amber);
  setStat('d', '(' + (Math.round(dx * 10) / 10) + ', ' + (Math.round(dy * 10) / 10) + ')', C.ink2);
  const cx = 210, cy = 180, R = 128, sc = 14;
  ctx.fillStyle = '#faf9f5'; ctx.strokeStyle = C.border; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  seg(cx - R - 14, cy, cx + R + 14, cy, '#d8d5cc', 1);
  seg(cx, cy - R - 14, cx, cy + R + 14, '#d8d5cc', 1);
  T('北', cx, cy - R - 26, 13, C.blueD, 'center', true);
  T('南', cx, cy + R + 28, 13, C.blueD, 'center', true);
  T('东', cx + R + 28, cy, 13, C.blueD, 'center', true);
  T('西', cx - R - 28, cy, 13, C.blueD, 'center', true);
  // 角度弧：从正北顺时针到目标方向
  const sr = dist * sc;
  const tx = cx + Math.sin(a * Math.PI / 180) * sr, ty = cy - Math.cos(a * Math.PI / 180) * sr;
  if(a !== 0 && a !== 360){
    const endA = -Math.PI / 2 + a * Math.PI / 180;
    ctx.beginPath(); ctx.arc(cx, cy, 52, -Math.PI / 2, endA, false);
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.stroke();
  }
  seg(cx, cy, tx, ty, C.teal, 2.2);
  dot(cx, cy, 5, C.ink);
  dot(tx, ty, 7, C.red);
  T('观测点', cx - 8, cy + 16, 11, C.ink2, 'right');
  T('目标', tx + 10, ty - 10, 11, C.red, 'left', true);
  const rx = 380;
  if(W - rx > 140){
    T('描述位置', rx, 44, 14, C.blueD, 'left', true);
    T('① 方向：' + dirTxt, rx, 86, 13, C.blue, 'left', true);
    T('② 距离：' + dist + ' 个单位', rx, 116, 13, C.teal, 'left', true);
    T('方向 + 距离，就能确定一个', rx, 162, 12, C.ink2);
    T('物体相对于观测点的位置。', rx, 182, 12, C.ink2);
    T('角度从正北方向开始，', rx, 222, 11.5, C.ink3);
    T('顺时针旋转到目标方向。', rx, 242, 11.5, C.ink3);
    T('东偏北 30° 与北偏东 60°', rx, 282, 11.5, C.amber);
    T('表示的是同一个方向。', rx, 302, 11.5, C.amber);
  }
  $('fb').textContent = '目标在观测点的 ' + dirTxt + ' 方向，距离 ' + dist + ' 个单位。';
}
''',
    explain=dict(
        principle='要确定一个物体相对于观测点的位置，需要知道两个条件：方向（可以用“北偏东 30°”这样的方式描述）和距离。方向角通常从正北或正南方向开始，偏向东或西，取小于 90° 的角。',
        howto='拖动“方向角”和“距离”滑杆，看红色目标点绕观测点转动、远近变化，同时观察上方的方向描述和坐标。',
        conclusion='位置 = 方向 + 距离；描述方向先说“北/南偏东/西几度”；两个条件缺一不可。',
        pitfall='角度要从正北或正南开始量，不能从正东开始；东偏北 30° 和北偏东 60° 是同一个方向，但习惯上用小于 45° 或题目要求的说法；距离要带上单位；没有观测点就无法说方向。',
    ),
))

# ───────── 六上 第三单元 分数除法 ─────────
TOOLS.append(ptool(
    path='数学/小学/分数除法实验室.html', title='分数除法实验室', topic='分数除法', difficulty='中', priority='A', cognitive='分解',
    desc='看分数除以分数怎样转化成乘倒数，以及整数除以几分之一可以怎样画图数出来',
    sub='2/3 ÷ 4/5 为什么要变成 2/3 × 5/4？',
    stats=[('a', '算式', '—'), ('b', '转化', '—'), ('c', '计算', '—'), ('d', '结果', '—')],
    controls=[('buttons', 'mode', '类型', [('frac', '分数 ÷ 分数'), ('int', '整数 ÷ 几分之一')], 'frac', 'grid-column:1/-1'),
              ('range', 'n1', '分子 1 / 整数', 1, 9, 1, 2), ('range', 'd1', '分母 1', 2, 10, 1, 3),
              ('range', 'n2', '分子 2', 1, 9, 1, 4), ('range', 'd2', '分母 2', 2, 10, 1, 5)],
    script=r'''
function gcd(a, b){ a = Math.abs(a); b = Math.abs(b); while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function draw(){
  const W = clearBg();
  let fbText = '';
  if(S.mode === 'int'){
    const n = Math.min(Math.max(S.n1, 1), 6), dd = S.d2;
    const res = n * dd;
    setStat('a', n + ' ÷ 1/' + dd, C.blue);
    setStat('b', '= ' + n + ' × ' + dd, C.teal);
    setStat('c', '= ' + res, C.amber);
    setStat('d', n + ' 里面有 ' + res + ' 个 1/' + dd, C.ink2);
    const x0 = 44, bw = Math.min(W - 110, 560), bh = 26;
    for(let r = 0; r < n; r++){
      const y = 60 + r * 36;
      box(x0, y, bw, bh, '#f6f4ef', C.border, 6);
      const cw = bw / dd;
      for(let k = 0; k < dd; k++){
        box(x0 + k * cw + 1, y + 1, cw - 2, bh - 2, r % 2 ? C.tealL : C.blueL, r % 2 ? C.teal : C.blue, 4);
        if(cw >= 26) T('1/' + dd, x0 + k * cw + cw / 2, y + bh / 2, 10.5, r % 2 ? C.teal : C.blue, 'center');
      }
      T('第 ' + (r + 1) + ' 个单位', x0 + bw + 8, y + bh / 2, 11, C.ink3, 'left');
    }
    const yy = 60 + n * 36 + 12;
    T('每个单位平均分成 ' + dd + ' 份，每份是 1/' + dd + '；' + n + ' 个单位一共 ' + res + ' 份。', x0, yy, 12.5, C.ink2);
    T('所以 ' + n + ' ÷ 1/' + dd + ' = ' + n + ' × ' + dd + ' = ' + res + '。', x0, yy + 26, 13.5, C.blueD, 'left', true);
    fbText = n + ' ÷ 1/' + dd + ' = ' + n + ' × ' + dd + ' = ' + res + '：' + n + ' 里面有 ' + res + ' 个 1/' + dd + '。';
  } else {
    const d1 = S.d1, d2 = S.d2;
    const n1 = Math.min(Math.max(S.n1, 1), d1 - 1), n2 = Math.min(Math.max(S.n2, 1), d2 - 1);
    const num = n1 * d2, den = d1 * n2, g = gcd(num, den), rn = num / g, rd = den / g;
    setStat('a', n1 + '/' + d1 + ' ÷ ' + n2 + '/' + d2, C.blue);
    setStat('b', n1 + '/' + d1 + ' × ' + d2 + '/' + n2, C.teal);
    setStat('c', '= ' + num + '/' + den, C.amber);
    setStat('d', '= ' + rn + '/' + rd, C.blueD);
    const x = 44;
    box(x, 46, 240, 48, C.blueL, C.blue, 8);
    T('分数除以分数', x + 10, 58, 11, C.blue, 'left');
    T(n1 + '/' + d1 + ' ÷ ' + n2 + '/' + d2, x + 120, 78, 19, C.blueD, 'center', true);
    arrow(ctx, x + 120, 96, x + 120, 128, C.amber, 2, 8);
    T('除以一个数 = 乘这个数的倒数', x + 132, 114, 11.5, C.amber);
    box(x, 132, 240, 48, C.tealL, C.teal, 8);
    T('转化', x + 10, 144, 11, C.teal, 'left');
    T(n1 + '/' + d1 + ' × ' + d2 + '/' + n2, x + 120, 164, 19, C.teal, 'center', true);
    box(x, 198, 240, 46, C.amberL, C.amber, 8);
    T('分子乘分子，分母乘分母', x + 120, 212, 11, C.amber, 'center');
    T('= ' + num + '/' + den + ' = ' + rn + '/' + rd, x + 120, 231, 16, C.amber, 'center', true);
    const rx = 330;
    if(W - rx > 150){
      T('怎么想', rx, 46, 14, C.blueD, 'left', true);
      T('÷ ' + n2 + '/' + d2 + ' 就是 × ' + d2 + '/' + n2, rx, 84, 12.5, C.ink2);
      T('① 被除数不变：' + n1 + '/' + d1, rx, 120, 12.5, C.ink2);
      T('② 除数变成它的倒数：' + n2 + '/' + d2 + ' → ' + d2 + '/' + n2, rx, 146, 12.5, C.ink2);
      T('③ 分子相乘、分母相乘：', rx, 172, 12.5, C.ink2);
      T('   ' + n1 + '×' + d2 + ' = ' + num + '，' + d1 + '×' + n2 + ' = ' + den, rx + 12, 196, 12.5, C.blue);
      T('④ 约分：分子分母同时除以 ' + g + '，得 ' + rn + '/' + rd, rx, 222, 12.5, C.teal);
      T('验算：' + rn + '/' + rd + ' × ' + n2 + '/' + d2 + ' = ' + n1 + '/' + d1 + ' ✓', rx, 260, 11.5, C.ink3);
      T('倒数：乘积是 1 的两个数互为倒数。', rx, 292, 11.5, C.ink3);
    }
    fbText = n1 + '/' + d1 + ' ÷ ' + n2 + '/' + d2 + ' = ' + n1 + '/' + d1 + ' × ' + d2 + '/' + n2 + ' = ' + num + '/' + den + ' = ' + rn + '/' + rd + '。';
  }
  $('fb').textContent = fbText;
}
''',
    explain=dict(
        principle='分数除以分数，等于被除数乘除数的倒数。因为除以一个数就是求“1 里面有几个这个数”或“一个数里面有几个这个数”，把除数变成倒数后，除法就转化成了乘法。整数除以几分之一，就是求这个整数里面有几个几分之一，所以用整数乘分母。',
        howto='切换“分数 ÷ 分数”和“整数 ÷ 几分之一”，拖动滑杆：前者看三步转化的算式卡片，后者看几条被平均分的纸条数一数一共有多少份。',
        conclusion='除以一个不为 0 的数，等于乘这个数的倒数；倒数就是把分子、分母交换位置。',
        pitfall='0 没有倒数；倒数是相互的（3/4 的倒数是 4/3，不能说 3/4 是倒数）；被除数不能变成倒数，只有除数变；带分数要先化成假分数再求倒数；除以小数或整数时也要先化成分数或直接乘倒数。',
    ),
))

# ───────── 六上 第四单元 比 ─────────
TOOLS.append(ptool(
    path='数学/小学/比的认识实验室.html', title='比的认识实验室', topic='比', difficulty='中', priority='A', cognitive='分解',
    desc='拖动两个数，看比的意义、怎样化简比、求比值，以及按比分配',
    sub='6 : 4 的比值是多少？化简后的比是什么？',
    stats=[('a', '比', '—'), ('b', '最简整数比', '—'), ('c', '比值', '—'), ('d', '按比分配（总数 60）', '—')],
    controls=[('buttons', 'mode', '看什么', [('ratio', '化简比'), ('value', '求比值'), ('share', '按比分配')], 'ratio', 'grid-column:1/-1'),
              ('range', 'a', '前项 a', 1, 20, 1, 6), ('range', 'b', '后项 b', 1, 20, 1, 4)],
    script=r'''
function gcd(a, b){ while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function fnum(x){ let s = x.toFixed(2); s = s.replace(/0+$/, '').replace(/\.$/, ''); return s; }
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, g = gcd(a, b);
  const sa = a / g, sb = b / g, val = a / b;
  const total = 60;
  const pa = total * a / (a + b), pb = total * b / (a + b);
  setStat('a', a + ' : ' + b, C.blue);
  setStat('b', sa + ' : ' + sb, C.teal);
  setStat('c', '比值 = ' + a + ' ÷ ' + b + ' = ' + fnum(val), C.amber);
  setStat('d', '甲 ' + fnum(pa) + '，乙 ' + fnum(pb), C.blueD);
  // 条形
  const x0 = 44, bw = Math.min(W - 100, 560), bh = 46, y = 100;
  const parts = a + b;
  const w1 = bw * a / parts;
  box(x0, y, w1, bh, C.blue, null, 6);
  box(x0 + w1, y, bw - w1, bh, C.teal, null, 6);
  if(parts <= 12){
    const pw = bw / parts;
    for(let i = 1; i < parts; i++) seg(x0 + i * pw, y, x0 + i * pw, y + bh, '#fff', 1.2);
  }
  T(a + ' 份', x0 + w1 / 2, y + bh / 2, 14, '#fff', 'center', true);
  T(b + ' 份', x0 + w1 + (bw - w1) / 2, y + bh / 2, 14, '#fff', 'center', true);
  T('前项 a = ' + a, x0, y - 22, 12, C.blue, 'left', true);
  T('后项 b = ' + b, x0 + bw, y - 22, 12, C.teal, 'right', true);
  T('一共有 ' + parts + ' 份，每份是 ' + fnum(1 / parts) + '（把总量平均分成 ' + parts + ' 份）', x0, y + bh + 26, 12, C.ink2);
  // 右侧主结果
  const rx = 44, ry = 236;
  if(S.mode === 'ratio'){
    T('化简比：' + a + ' : ' + b + ' = (' + a + '÷' + g + ') : (' + b + '÷' + g + ') = ' + sa + ' : ' + sb, rx, ry, 14, C.blueD, 'left', true);
    T('比的前项和后项同时乘或除以相同的数（0 除外），比值不变。', rx, ry + 26, 12, C.ink3);
  } else if(S.mode === 'value'){
    T('求比值：' + a + ' : ' + b + ' = ' + a + ' ÷ ' + b + ' = ' + fnum(val), rx, ry, 14, C.amber, 'left', true);
    T('比值是一个数，可以是整数、分数或小数；比表示两个数的关系。', rx, ry + 26, 12, C.ink3);
  } else {
    T('按比分配：把 60 按 ' + a + ' : ' + b + ' 分给甲、乙', rx, ry, 14, C.blueD, 'left', true);
    T('总份数 ' + parts + ' 份，甲：60 × ' + a + '/' + parts + ' = ' + fnum(pa) + '；乙：60 × ' + b + '/' + parts + ' = ' + fnum(pb), rx, ry + 26, 12, C.ink3);
  }
  $('fb').textContent = a + ' : ' + b + ' 化简后是 ' + sa + ' : ' + sb + '，比值是 ' + fnum(val) + '；把 60 按这个比分配，甲得 ' + fnum(pa) + '，乙得 ' + fnum(pb) + '。';
}
''',
    explain=dict(
        principle='两个数相除又叫做两个数的比。比号前面的数叫前项，后面的数叫后项，比的前项除以后项所得的商叫比值。比的基本性质：比的前项和后项同时乘或除以相同的数（0 除外），比值不变。用这个性质可以把比化成最简整数比。',
        howto='切换“化简比 / 求比值 / 按比分配”，拖动前项和后项，看条形被分成几份，以及化简结果、比值和按比分配的结果。',
        conclusion='化简比的结果仍是“比”（a : b）；求比值的结果是一个数；按比分配先把总份数求出来，再求每份或各部分。',
        pitfall='比的后项不能是 0；化简比的结果必须是整数比且前项、后项互质；比值可以是分数、小数或整数，不要带比号；按比分配时不要忘记先算总份数。',
    ),
))

# ───────── 六上 第五单元 圆 ─────────
TOOLS.append(ptool(
    path='数学/小学/圆的周长与面积实验室.html', title='圆的周长与面积实验室', topic='圆', difficulty='中', priority='A', cognitive='投影',
    desc='拖动半径，看圆的周长和面积怎样随半径变化，并用 16 等分拼图理解面积公式',
    sub='半径 4 的圆，周长和面积各是多少？',
    stats=[('a', '半径 / 直径', '—'), ('b', '周长 C = 2πr', '—'), ('c', '面积 S = πr²', '—'), ('d', '公式', '—')],
    controls=[('buttons', 'mode', '看什么', [('circ', '周长'), ('area', '面积')], 'circ', 'grid-column:1/-1'),
              ('range', 'r', '半径 r', 1, 10, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const r = S.r, PI = 3.14;
  const C0 = 2 * PI * r, S0 = PI * r * r;
  setStat('a', 'r = ' + r + '，d = ' + (2 * r), C.blue);
  setStat('b', 'C = 2 × 3.14 × ' + r + ' = ' + C0.toFixed(2), C.teal);
  setStat('c', 'S = 3.14 × ' + r + ' × ' + r + ' = ' + S0.toFixed(2), C.amber);
  setStat('d', S.mode === 'circ' ? 'C = 2πr = πd' : 'S = πr²', C.ink2);
  const cx = 190, cy = 178, R = 13 * r;
  if(S.mode === 'area'){
    for(let i = 0; i < 16; i++){
      const a0 = i * Math.PI / 8, a1 = a0 + Math.PI / 8;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R, a0, a1); ctx.closePath();
      ctx.fillStyle = i % 2 ? C.tealL : C.blueL; ctx.fill();
      ctx.strokeStyle = i % 2 ? C.teal : C.blue; ctx.lineWidth = 1; ctx.stroke();
    }
    ctx.strokeStyle = C.blueD; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    T('把圆平均分成 16 份，拼起来近似长方形：长 πr，宽 r', cx, 330, 11.5, C.ink2, 'center');
  } else {
    ctx.fillStyle = C.blueL; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = C.amber; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    T('周长就是围成圆一周的曲线的长度', cx, 330, 11.5, C.ink2, 'center');
  }
  // 半径
  seg(cx, cy, cx + R, cy, C.blue, 1.6);
  dot(cx, cy, 4, C.ink);
  T('r = ' + r, cx + R / 2, cy - 12, 12, C.blue, 'center', true);
  // 直径虚线
  ctx.setLineDash([4, 4]); seg(cx - R, cy, cx + R, cy, C.ink3, 1); ctx.setLineDash([]);
  // 右侧
  const rx = 350;
  if(W - rx > 130){
    T(S.mode === 'circ' ? '圆的周长' : '圆的面积', rx, 44, 14, C.blueD, 'left', true);
    if(S.mode === 'circ'){
      T('C = πd = 2πr', rx, 86, 14, C.teal, 'left', true);
      T('C = 2 × 3.14 × ' + r + ' = ' + C0.toFixed(2), rx, 114, 12.5, C.ink2);
      T('直径 d = 2r = ' + (2 * r), rx, 148, 12, C.ink2);
      T('圆周率 π ≈ 3.14，是周长与', rx, 190, 11.5, C.ink3);
      T('直径的比值。', rx, 210, 11.5, C.ink3);
      T('半圆周长 = πr + 2r', rx, 250, 12, C.amber);
    } else {
      T('S = πr²', rx, 86, 14, C.amber, 'left', true);
      T('S = 3.14 × ' + r + ' × ' + r + ' = ' + S0.toFixed(2), rx, 114, 12.5, C.ink2);
      T('拼成的近似长方形：', rx, 154, 12, C.ink2);
      T('长 = 圆周长的一半 = πr = ' + (PI * r).toFixed(2), rx, 178, 12, C.teal);
      T('宽 = 半径 r = ' + r, rx, 202, 12, C.teal);
      T('面积 = πr × r = πr²', rx, 234, 12.5, C.blueD, 'left', true);
      T('圆环面积 = π(R² − r²)', rx, 272, 11.5, C.ink3);
    }
  }
  $('fb').textContent = '半径 ' + r + ' 的圆：周长 ' + C0.toFixed(2) + '，面积 ' + S0.toFixed(2) + '。';
}
''',
    explain=dict(
        principle='圆中心到圆上任意一点的距离叫半径 r，通过圆心并且两端都在圆上的线段叫直径 d = 2r。圆的周长总是直径的 π 倍，C = πd = 2πr；把圆平均分成若干偶数份，可以拼成一个近似的长方形，长是圆周长的一半（πr），宽是半径 r，所以 S = πr × r = πr²。',
        howto='切换“周长 / 面积”，拖动半径滑杆：周长模式看圆周被高亮，面积模式看 16 等分的扇形，右侧实时给出公式与数值。',
        conclusion='同圆或等圆中 d = 2r；C = 2πr，S = πr²；半径扩大到原来的 n 倍，周长扩大到 n 倍，面积扩大到 n² 倍。',
        pitfall='π 取 3.14 是近似值，结果一般保留两位小数；周长单位是长度单位，面积单位是平方单位；已知直径求周长和面积时，要先用 d÷2 求出半径；不要混淆 2πr 和 πr²。',
    ),
))

# ───────── 六上 第六单元 百分数（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/百分数实验室.html', title='百分数实验室', topic='百分数（一）', difficulty='低', priority='A', cognitive='投影',
    desc='拖动涂色格数，在 10×10 方格中看百分数的意义，以及百分数与小数、分数的互化',
    sub='37% 表示什么？它和 0.37、37/100 有什么关系？',
    stats=[('a', '百分数', '—'), ('b', '读作', '—'), ('c', '小数', '—'), ('d', '分数', '—')],
    controls=[('range', 'n', '涂色格数', 1, 100, 1, 37)],
    script=r'''
function gcd(a, b){ while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function cn(n){
  const d = ['零','一','二','三','四','五','六','七','八','九'];
  if(n === 100) return '一百';
  if(n < 10) return d[n];
  if(n === 10) return '十';
  if(n < 20) return '十' + d[n - 10];
  const t = Math.floor(n / 10), o = n % 10;
  return d[t] + '十' + (o ? d[o] : '');
}
function draw(){
  const W = clearBg();
  const n = S.n, g = gcd(n, 100);
  const dec = (n / 100).toFixed(2).replace(/0+$/, '').replace(/\.$/, '');
  setStat('a', n + '%', C.blue);
  setStat('b', '百分之' + cn(n), C.teal);
  setStat('c', dec, C.amber);
  setStat('d', n + '/100' + (g > 1 ? ' = ' + (n / g) + '/' + (100 / g) : ''), C.blueD);
  const x0 = 50, y0 = 70, cell = 24;
  for(let k = 0; k < 100; k++){
    const col = k % 10, row = Math.floor(k / 10);
    const on = k < n;
    box(x0 + col * cell, y0 + row * cell, cell - 2, cell - 2, on ? C.blue : '#faf9f5', on ? C.blueD : C.border, 3);
  }
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; ctx.strokeRect(x0, y0, cell * 10 - 2, cell * 10 - 2);
  T('把正方形平均分成 100 份，涂色 ' + n + ' 份', x0, y0 - 22, 12.5, C.ink2, 'left');
  T('涂色部分占 ' + n + '/100，也就是 ' + n + '%', x0, y0 + cell * 10 + 18, 12.5, C.blue, 'left', true);
  const rx = 330;
  if(W - rx > 150){
    T('百分数的意义', rx, 44, 14, C.blueD, 'left', true);
    T('表示一个数是另一个数的百分之几，', rx, 82, 12.5, C.ink2);
    T('也叫百分率或百分比。', rx, 102, 12.5, C.ink2);
    T('百分数只表示两个数的倍比关系，', rx, 140, 12, C.ink3);
    T('后面不能带单位。', rx, 160, 12, C.ink3);
    T('互化：', rx, 200, 13, C.blueD, 'left', true);
    T(n + '% = ' + n + '/100 = ' + dec, rx, 232, 12.5, C.ink2);
    T('小数 → 百分数：小数点右移两位，添 %', rx, 264, 11.5, C.amber);
    T('百分数 → 小数：去掉 %，小数点左移两位', rx, 288, 11.5, C.amber);
  }
  $('fb').textContent = '涂色 ' + n + ' 格，占 ' + n + '/100，写作 ' + n + '%，读作百分之' + cn(n) + '，等于 ' + dec + '。';
}
''',
    explain=dict(
        principle='表示一个数是另一个数的百分之几的数叫百分数，也叫百分率或百分比。百分数通常不写成分数形式，而在原来的分子后面加上百分号“%”。把 100 个小方格看作单位“1”，涂色 n 格就是 n/100，也就是 n%。',
        howto='拖动“涂色格数”滑杆，看左侧方格中涂色部分的多少，以及上方百分数、读法、小数、分数四种表示。',
        conclusion='百分数只表示倍比关系，不带单位；n% = n/100 = 小数；小数化百分数小数点右移两位添 %，百分数化小数去掉 % 后小数点左移两位。',
        pitfall='百分数不能带单位（如不能说“37% 千克”）；百分数化分数要先写成分母是 100 的分数再约分；比 100% 大的百分数也是存在的（如 120%）；读百分数时先读“百分之”再读数字。',
    ),
))

# ───────── 六上 第七单元 扇形统计图 ─────────
TOOLS.append(ptool(
    path='数学/小学/扇形统计图实验室.html', title='扇形统计图实验室', topic='扇形统计图', difficulty='中', priority='B', cognitive='投影',
    desc='切换三组数据，看扇形统计图怎样用整个圆表示总数、用扇形表示各部分占的百分比',
    sub='扇形统计图中各部分百分比之和是多少？圆心角怎样算？',
    stats=[('a', '项目数', '—'), ('b', '最大占比', '—'), ('c', '对应圆心角', '—'), ('d', '特点', '—')],
    controls=[('buttons', 'data', '数据', [('hobby', '最喜欢的运动'), ('meal', '午餐营养'), ('day', '一天的时间')], 'hobby', 'grid-column:1/-1')],
    script=r'''
const DATA = {
  hobby: {title: '六（1）班同学最喜欢的运动', items: [['乒乓球', 35, C.blue], ['足球', 25, C.teal], ['篮球', 20, C.amber], ['其他', 20, C.ink3]]},
  meal: {title: '一顿午餐的营养搭配', items: [['谷类', 40, C.blue], ['蔬菜', 30, C.teal], ['肉蛋', 20, C.amber], ['其他', 10, C.ink3]]},
  day: {title: '一天 24 小时的时间安排', items: [['睡眠', 40, C.blue], ['学习', 30, C.teal], ['活动', 20, C.amber], ['其他', 10, C.ink3]]}
};
function draw(){
  const W = clearBg();
  const d = DATA[S.data] || DATA.hobby;
  let mx = d.items[0];
  d.items.forEach(it => { if(it[1] > mx[1]) mx = it; });
  setStat('a', d.items.length + ' 项', C.blue);
  setStat('b', mx[0] + ' ' + mx[1] + '%', C.teal);
  setStat('c', mx[1] + '% × 360° = ' + (mx[1] * 3.6) + '°', C.amber);
  setStat('d', '能看出各部分与总数的关系', C.ink2);
  const cx = 190, cy = 182, R = 118;
  let a0 = -Math.PI / 2;
  d.items.forEach(it => {
    const sweep = it[1] / 100 * Math.PI * 2;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R, a0, a0 + sweep); ctx.closePath();
    ctx.fillStyle = it[2]; ctx.fill();
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke();
    const mid = a0 + sweep / 2;
    T(it[1] + '%', cx + Math.cos(mid) * R * 0.62, cy + Math.sin(mid) * R * 0.62, 13, '#fff', 'center', true);
    a0 += sweep;
  });
  T(d.title, cx, 34, 13.5, C.blueD, 'center', true);
  const rx = 344;
  if(W - rx > 150){
    T('各部分占的百分比', rx, 60, 12.5, C.blueD, 'left', true);
    d.items.forEach((it, i) => {
      const y = 100 + i * 40;
      box(rx, y - 9, 16, 16, it[2], null, 3);
      T(it[0] + '　' + it[1] + '%', rx + 24, y, 12.5, C.ink, 'left', true);
      T('圆心角 ' + (it[1] * 3.6) + '°', rx + 24, y + 18, 10.5, C.ink3);
    });
    T('整个圆表示总数（100%），', rx, 286, 11.5, C.ink2);
    T('各扇形百分比之和 = 100%。', rx, 306, 11.5, C.ink2);
  }
  $('fb').textContent = d.title + '：' + d.items.map(it => it[0] + ' ' + it[1] + '%').join('，') + '，合计 100%。';
}
''',
    explain=dict(
        principle='扇形统计图用一个圆表示总数（100%），用圆内各个扇形的大小表示各部分数量占总数的百分比。各扇形百分比之和是 100%，每个扇形的圆心角等于 360° 乘这个百分比。',
        howto='切换三组数据（最喜欢的运动、午餐营养、一天的时间），看左侧扇形的大小和右侧各部分百分比、圆心角，注意百分比之和总是 100%。',
        conclusion='扇形统计图的特点是能清楚地看出各部分与总数之间的关系；条形统计图能看出数量的多少，折线统计图能看出增减变化。',
        pitfall='扇形统计图只能看出百分比，不能直接看出具体数量；各百分比之和必须是 100%；圆心角 = 百分比 × 360°，不要算错；扇形大的部分数量不一定最多，要看清总数是否相同。',
    ),
))

# ───────── 六上 第八单元 数学广角——数与形 ─────────
TOOLS.append(ptool(
    path='数学/小学/数与形实验室.html', title='数与形实验室', topic='数学广角——数与形', difficulty='中', priority='B', cognitive='比较',
    desc='用正方形和三角形点阵，看“连续奇数之和”和“三角形数”的图形规律',
    sub='1 + 3 + 5 + 7 + 9 = ？为什么等于 5 的平方？',
    stats=[('a', '算式', '—'), ('b', '层数 / 行数', '—'), ('c', '结果', '—'), ('d', '规律', '—')],
    controls=[('buttons', 'mode', '看什么', [('odd', '连续奇数之和'), ('tri', '三角形数')], 'odd', 'grid-column:1/-1'),
              ('range', 'n', 'n', 1, 8, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n;
  if(S.mode === 'odd'){
    const res = n * n;
    setStat('a', '1 + 3 + 5 + … + ' + (2 * n - 1), C.blue);
    setStat('b', n + ' 层', C.teal);
    setStat('c', res + ' = ' + n + '²', C.amber);
    setStat('d', '从 1 开始连续奇数的和 = 项数的平方', C.ink2);
    const cell = Math.min(36, 260 / n);
    const x0 = 70, y0 = 80;
    for(let i = 0; i < n; i++){
      for(let j = 0; j < n; j++){
        const layer = Math.max(i, j);
        const fills = [C.blueL, C.tealL, C.amberL, '#f0eee8'];
        const strokes = [C.blue, C.teal, C.amber, C.ink3];
        box(x0 + j * cell, y0 + i * cell, cell - 1, cell - 1, fills[layer % 4], strokes[layer % 4], 3);
      }
    }
    T('n = ' + n + ' 的正方形，共 ' + n + ' × ' + n + ' = ' + res + ' 个小格', x0, y0 - 26, 12.5, C.ink2, 'left');
    T('从左上角起，每加一层（L 形）就多 ' + '2、3、4…' + ' 个奇数个小格', x0, y0 + n * cell + 22, 12, C.ink2, 'left');
    const rx = Math.max(x0 + n * cell + 40, 330);
    if(W - rx > 140){
      T('数形结合', rx, 56, 13.5, C.blueD, 'left', true);
      T('第 1 层：1 个', rx, 96, 12, C.ink2);
      T('第 2 层：3 个', rx, 120, 12, C.ink2);
      T('第 3 层：5 个', rx, 144, 12, C.ink2);
      T('……', rx, 168, 12, C.ink2);
      T('第 ' + n + ' 层：' + (2 * n - 1) + ' 个', rx, 192, 12, C.ink2);
      T('1 + 3 + 5 + … + ' + (2 * n - 1), rx, 236, 13, C.blue, 'left', true);
      T('= ' + n + ' × ' + n + ' = ' + res, rx, 264, 15, C.amber, 'left', true);
    }
  } else {
    const res = n * (n + 1) / 2;
    setStat('a', '1 + 2 + 3 + … + ' + n, C.blue);
    setStat('b', n + ' 行', C.teal);
    setStat('c', res, C.amber);
    setStat('d', '三角形数 = n × (n + 1) ÷ 2', C.ink2);
    const cell = Math.min(34, 250 / n);
    const cx = 190, y0 = 70;
    for(let r = 0; r < n; r++){
      const y = y0 + r * cell;
      const xStart = cx - (r + 1) * cell / 2;
      for(let k = 0; k <= r; k++){
        box(xStart + k * cell, y, cell - 1, cell - 1, r % 2 ? C.tealL : C.blueL, r % 2 ? C.teal : C.blue, 3);
      }
    }
    T('第 1 行 1 个，第 2 行 2 个，……，第 ' + n + ' 行 ' + n + ' 个', cx, y0 + n * cell + 24, 12.5, C.ink2, 'center');
    T('1 + 2 + … + ' + n + ' = ' + n + ' × (' + n + ' + 1) ÷ 2 = ' + res, cx, y0 + n * cell + 50, 13, C.blueD, 'center', true);
    const rx = 350;
    if(W - rx > 130){
      T('三角形数', rx, 56, 13.5, C.blueD, 'left', true);
      T('1 = 1', rx, 96, 12, C.ink2);
      T('1 + 2 = 3', rx, 122, 12, C.ink2);
      T('1 + 2 + 3 = 6', rx, 148, 12, C.ink2);
      T('1 + 2 + 3 + 4 = 10', rx, 174, 12, C.ink2);
      T('……', rx, 200, 12, C.ink2);
      T('首尾配对：1 + ' + n + '，2 + ' + (n - 1) + ' …', rx, 240, 11.5, C.ink3);
      T('共 ' + n + ' 个数，和 = n(n + 1) ÷ 2', rx, 262, 12, C.amber);
    }
  }
  $('fb').textContent = S.mode === 'odd' ? '1 + 3 + 5 + … + ' + (2 * n - 1) + ' = ' + n + '² = ' + (n * n) + '。' : '1 + 2 + 3 + … + ' + n + ' = ' + n + ' × ' + (n + 1) + ' ÷ 2 = ' + (n * (n + 1) / 2) + '。';
}
''',
    explain=dict(
        principle='数与形是相互联系的：把数用图形表示出来，规律就一目了然。从 1 开始连续 n 个奇数相加，可以在 n×n 的正方形中一层一层地摆出来，每层正好是 1、3、5、……、2n−1 个小格，所以和等于 n²。三角形数 1+2+…+n 可以摆成三角形点阵，用首尾配对得到 n(n+1)÷2。',
        howto='切换“连续奇数之和 / 三角形数”，拖动 n，看方格按层（L 形）或三角形点阵的排列，右侧列出每一层的个数。',
        conclusion='数形结合可以把复杂的计算变成看图形；1+3+5+…+(2n−1)=n²；1+2+…+n=n(n+1)÷2。',
        pitfall='奇数和的项数是 n 时，最后一个奇数是 2n−1，不要写成 n；正方形是 n×n，不是 n×(n−1)；三角形数除以 2 不能忘；找规律后最好再验证下一个数。',
    ),
))

# ───────── 六下 第一单元 负数 ─────────
TOOLS.append(ptool(
    path='数学/小学/负数实验室.html', title='负数实验室', topic='负数', difficulty='低', priority='A', cognitive='投影',
    desc='在温度计和数轴上看正数、负数和 0 的位置，理解负数的意义',
    sub='零下 5℃ 记作什么？0 是正数还是负数？',
    stats=[('a', '温度 / 数', '—'), ('b', '读作', '—'), ('c', '与 0 比较', '—'), ('d', '意义', '—')],
    controls=[('buttons', 'mode', '表示方式', [('temp', '温度计'), ('numline', '数轴')], 'temp', 'grid-column:1/-1'),
              ('range', 'v', '数值', -20, 40, 1, -5)],
    script=r'''
function draw(){
  const W = clearBg();
  const v = S.v;
  const vv = Math.max(-10, Math.min(10, v));
  if(S.mode === 'temp'){
    const read = v > 0 ? '零上 ' + v + ' 摄氏度（+' + v + '℃）' : (v < 0 ? '零下 ' + (-v) + ' 摄氏度（' + v + '℃）' : '0 摄氏度');
    setStat('a', v + '℃', C.blue);
    setStat('b', read, C.teal);
    setStat('c', v > 0 ? v + ' > 0，是正数' : (v < 0 ? v + ' < 0，是负数' : '0 既不是正数也不是负数'), C.amber);
    setStat('d', '以 0℃ 为界：零上为正，零下为负', C.ink2);
    const cx = 190, top = 62, bot = 282;
    const Y = t => bot - (t + 20) / 60 * (bot - top);
    box(cx - 11, top, 22, bot - top, '#fff', C.ink2, 11);
    const col = v >= 0 ? C.red : C.blue;
    const y0 = Y(0), yv = Y(v);
    const yTop = Math.min(y0, yv), hgt = Math.abs(yv - y0);
    if(hgt > 0.5) box(cx - 6, yTop, 12, hgt, col, null, 6);
    dot(cx, bot + 16, 22, col);
    for(let t = -20; t <= 40; t += 10){
      const y = Y(t);
      seg(cx + 11, y, cx + 20, y, C.ink2, 1.2);
      T((t > 0 ? '+' : '') + t, cx + 26, y, 11, t === 0 ? C.ink : C.ink2, 'left', t === 0);
    }
    seg(cx - 16, y0, cx + 20, y0, C.ink3, 1);
    T('0℃', cx - 24, y0, 11.5, C.ink, 'right', true);
    T(v + '℃', cx - 32, 298, 15, col, 'right', true);
    const rx = 320;
    if(W - rx > 150){
      T('正数和负数', rx, 48, 14, C.blueD, 'left', true);
      T('以 0 为分界：', rx, 86, 12.5, C.ink2);
      T('比 0 大的数叫正数，如 +3、+8（+ 可省略）；', rx, 112, 12, C.red);
      T('比 0 小的数叫负数，如 −3、−8。', rx, 136, 12, C.blue);
      T('0 既不是正数，也不是负数。', rx, 170, 12.5, C.amber, 'left', true);
      T('在温度计上：0℃ 以上是零上温度，', rx, 212, 12, C.ink3);
      T('0℃ 以下是零下温度；', rx, 234, 12, C.ink3);
      T('零下 5℃ 记作 −5℃，读作负五摄氏度。', rx, 256, 12, C.ink3);
    }
  } else {
    setStat('a', vv, C.blue);
    setStat('b', vv > 0 ? '正数' : (vv < 0 ? '负数' : '0'), C.teal);
    setStat('c', vv > 0 ? vv + ' 在 0 的右边' : (vv < 0 ? vv + ' 在 0 的左边' : '就在 0 的位置'), C.amber);
    setStat('d', '0 是正数和负数的分界点', C.ink2);
    const x0 = 50, x1 = Math.min(W - 50, 660), y = 185;
    const X = t => x0 + (t + 10) / 20 * (x1 - x0);
    arrow(ctx, x0, y, x1, y, C.ink2, 2, 8);
    for(let t = -10; t <= 10; t++){
      const x = X(t);
      seg(x, y - 6, x, y + 6, t === 0 ? C.ink : C.ink3, t === 0 ? 2.5 : 1.2);
      if(t % 2 === 0) T((t > 0 ? '+' : '') + t, x, y + 24, 11, t === 0 ? C.ink : C.ink2, 'center', t === 0);
    }
    const px = X(vv);
    const col = vv >= 0 ? C.red : C.blue;
    seg(px, y, px, y - 22, col, 2);
    dot(px, y, 7, col);
    T((vv > 0 ? '+' : '') + vv, px, y - 36, 14, col, 'center', true);
    T('负数（0 的左边）', x0 + 40, y - 72, 12, C.blue, 'left');
    T('正数（0 的右边）', x1 - 40, y - 72, 12, C.red, 'right');
    T('在数轴上，从左到右的数越来越大；负数 < 0 < 正数。', x0, y + 74, 12.5, C.ink2, 'left');
    T('−5 在 0 的左边，表示比 0 小 5。', x0, y + 100, 12.5, C.ink3, 'left');
  }
  $('fb').textContent = S.mode === 'temp' ? (v < 0 ? '零下 ' + (-v) + '℃ 记作 ' + v + '℃，读作负' + (-v) + '摄氏度。' : (v > 0 ? '零上 ' + v + '℃ 记作 +' + v + '℃，是正数。' : '0℃ 既不是正数也不是负数。')) : '在数轴上，' + vv + ' 在 0 的' + (vv < 0 ? '左边，是负数。' : (vv > 0 ? '右边，是正数。' : '位置，0 既不是正数也不是负数。'));
}
''',
    explain=dict(
        principle='为了表示相反意义的量，如零上温度与零下温度、收入与支出，我们引入了负数。以 0 为分界，比 0 大的数是正数（如 +3、+8），比 0 小的数是负数（如 −3、−8）。0 既不是正数也不是负数。在数轴上，0 左边的数是负数，右边的数是正数，从左到右越来越大。',
        howto='切换“温度计 / 数轴”，拖动数值滑杆：温度计上看液柱在 0℃ 上方还是下方；数轴上看点在 0 的左边还是右边。',
        conclusion='正数 > 0 > 负数；负号“−”表示相反意义；数轴上 0 是正负数的分界点。',
        pitfall='0 既不是正数也不是负数，不要把它算进正数或负数；负数比较大小：在数轴上越靠左越小，−5 < −2；写负数时负号不能省略，正数的正号可以省略。',
    ),
))

# ───────── 六下 第三单元 圆柱与圆锥 ─────────
TOOLS.append(ptool(
    path='数学/小学/圆柱与圆锥实验室.html', title='圆柱与圆锥实验室', topic='圆柱与圆锥', difficulty='中', priority='A', cognitive='分解',
    desc='拖动底面半径和高，看圆柱的表面积、体积和圆锥的体积，以及等底等高时圆锥与圆柱的关系',
    sub='等底等高的圆柱和圆锥，体积有什么关系？',
    stats=[('a', '半径 / 高', '—'), ('b', '底面积 / 侧面积', '—'), ('c', '表面积 / 体积', '—'), ('d', '体积 / 关系', '—')],
    controls=[('buttons', 'mode', '立体图形', [('cyl', '圆柱'), ('cone', '圆锥')], 'cyl', 'grid-column:1/-1'),
              ('range', 'r', '底面半径 r', 1, 6, 1, 3), ('range', 'h', '高 h', 1, 10, 1, 5)],
    script=r'''
function draw(){
  const W = clearBg();
  const r = S.r, h = S.h, PI = 3.14;
  const base = PI * r * r, side = 2 * PI * r * h, area = 2 * base + side, volC = base * h, volK = volC / 3;
  const isCyl = S.mode === 'cyl';
  setStat('a', 'r = ' + r + '，h = ' + h, C.blue);
  if(isCyl){
    setStat('b', '底面积 ' + base.toFixed(2) + '，侧面积 ' + side.toFixed(2), C.teal);
    setStat('c', '表面积 ' + area.toFixed(2), C.amber);
    setStat('d', '体积 ' + volC.toFixed(2), C.blueD);
  } else {
    setStat('b', '底面积 ' + base.toFixed(2), C.teal);
    setStat('c', '体积 ' + volK.toFixed(2), C.amber);
    setStat('d', '等底等高：V锥 = 1/3 V柱 = ' + volK.toFixed(2), C.blueD);
  }
  const sc = Math.min(15, 170 / h, 78 / r);
  const rx0 = r * sc, ry0 = Math.max(8, rx0 * 0.3);
  const cx = 190, yBot = 290, yTop = yBot - h * sc;
  // 等底等高圆柱虚线（圆锥模式）
  if(!isCyl){
    ctx.setLineDash([4, 4]); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.4;
    ctx.strokeRect(cx - rx0, yTop, rx0 * 2, yBot - yTop);
    ctx.beginPath(); ctx.ellipse(cx, yTop, rx0, ry0, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(cx, yBot, rx0, ry0, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
  }
  if(isCyl){
    // 下底
    ctx.beginPath(); ctx.ellipse(cx, yBot, rx0, ry0, 0, 0, Math.PI * 2);
    ctx.fillStyle = '#c9d9ea'; ctx.fill(); ctx.strokeStyle = C.blueD; ctx.lineWidth = 1.6; ctx.stroke();
    // 侧面
    ctx.beginPath(); ctx.moveTo(cx - rx0, yTop); ctx.lineTo(cx - rx0, yBot);
    ctx.ellipse(cx, yBot, rx0, ry0, 0, Math.PI, 0, true);
    ctx.lineTo(cx + rx0, yTop); ctx.closePath();
    ctx.fillStyle = C.blueL; ctx.fill();
    seg(cx - rx0, yTop, cx - rx0, yBot, C.blueD, 1.6);
    seg(cx + rx0, yTop, cx + rx0, yBot, C.blueD, 1.6);
    // 上底
    ctx.beginPath(); ctx.ellipse(cx, yTop, rx0, ry0, 0, 0, Math.PI * 2);
    ctx.fillStyle = '#eef4fa'; ctx.fill(); ctx.strokeStyle = C.blueD; ctx.stroke();
  } else {
    // 圆锥底面（后半虚）
    ctx.beginPath(); ctx.ellipse(cx, yBot, rx0, ry0, 0, 0, Math.PI * 2);
    ctx.fillStyle = C.amberL; ctx.fill();
    ctx.strokeStyle = C.amber; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cx - rx0, yBot); ctx.lineTo(cx, yTop); ctx.lineTo(cx + rx0, yBot);
    ctx.closePath(); ctx.fillStyle = '#faeeda'; ctx.fill();
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(cx, yBot, rx0, ry0, 0, 0, Math.PI, false);
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.stroke();
  }
  // 半径标注
  seg(cx, yBot, cx + rx0, yBot, C.blue, 1.4);
  T('r = ' + r, cx + rx0 / 2, yBot - 10, 11.5, C.blue, 'center', true);
  // 高标注
  const hx = cx + rx0 + 24;
  seg(hx, yTop, hx, yBot, C.teal, 1.6);
  seg(hx - 5, yTop, hx + 5, yTop, C.teal, 1.6);
  seg(hx - 5, yBot, hx + 5, yBot, C.teal, 1.6);
  T('h = ' + h, hx + 8, (yTop + yBot) / 2, 11.5, C.teal, 'left', true);
  // 右侧公式
  const rx = 330;
  if(W - rx > 140){
    T(isCyl ? '圆柱' : '圆锥', rx, 46, 14, C.blueD, 'left', true);
    if(isCyl){
      T('底面积 S底 = πr² = ' + base.toFixed(2), rx, 84, 12.5, C.ink2);
      T('侧面积 S侧 = 2πrh = ' + side.toFixed(2), rx, 112, 12.5, C.ink2);
      T('表面积 S表 = 2πr² + 2πrh', rx, 140, 12.5, C.blue, 'left', true);
      T('        = ' + area.toFixed(2), rx + 16, 164, 12.5, C.blue);
      T('体积 V = πr²h = ' + volC.toFixed(2), rx, 202, 12.5, C.amber, 'left', true);
      T('把圆柱侧面展开是一个长方形：', rx, 244, 11.5, C.ink3);
      T('长 = 底面周长 2πr，宽 = 高 h。', rx, 264, 11.5, C.ink3);
    } else {
      T('底面积 S底 = πr² = ' + base.toFixed(2), rx, 84, 12.5, C.ink2);
      T('体积 V = 1/3 πr²h', rx, 120, 12.5, C.amber, 'left', true);
      T('      = ' + volK.toFixed(2), rx + 16, 144, 12.5, C.amber);
      T('等底等高的圆柱体积：' + volC.toFixed(2), rx, 182, 12.5, C.teal);
      T('圆锥体积正好是它的 1/3。', rx, 206, 12.5, C.teal);
      T('实验：用等底等高的圆锥装满水，', rx, 246, 11.5, C.ink3);
      T('倒进圆柱，正好倒 3 次装满。', rx, 266, 11.5, C.ink3);
    }
  }
  $('fb').textContent = isCyl ? '圆柱 r = ' + r + '、h = ' + h + '：表面积 ' + area.toFixed(2) + '，体积 ' + volC.toFixed(2) + '。' : '圆锥 r = ' + r + '、h = ' + h + '：体积 ' + volK.toFixed(2) + '，是等底等高圆柱体积 ' + volC.toFixed(2) + ' 的 1/3。';
}
''',
    explain=dict(
        principle='圆柱有两个底面（完全相同的圆）和一个曲面侧面。把侧面展开得到一个长方形，长等于底面周长 2πr，宽等于高 h，所以侧面积 = 2πrh，表面积 = 2πr² + 2πrh，体积 = 底面积 × 高 = πr²h。圆锥的体积等于和它等底等高的圆柱体积的三分之一，即 V = 1/3 πr²h。',
        howto='切换圆柱 / 圆锥，拖动底面半径和高：圆柱模式看侧面展开与表面积、体积；圆锥模式看虚线圆柱与实线圆锥的对比，以及 1/3 的关系。',
        conclusion='圆柱：S侧 = 2πrh，S表 = 2πr² + 2πrh，V = πr²h；圆锥：V = 1/3 πr²h；等底等高时 V锥 = 1/3 V柱。',
        pitfall='求圆柱表面积时不要漏掉两个底面（无盖水桶只算一个底面）；圆锥体积不要忘记乘 1/3；只有等底等高时才有 1/3 的关系；单位要统一。',
    ),
))

# ───────── 六下 第四单元 比例 ─────────
TOOLS.append(ptool(
    path='数学/小学/比例实验室.html', title='比例实验室', topic='比例', difficulty='中', priority='A', cognitive='分解',
    desc='解比例、看正比例和反比例图像，理解比例的基本性质与两种量的关系',
    sub='3 : 4 = 6 : x，x 是多少？正比例和反比例的图像有什么不同？',
    stats=[('a', '关系 / 比例式', '—'), ('b', '依据', '—'), ('c', '求解 / 图像', '—'), ('d', '特点 / 验算', '—')],
    controls=[('buttons', 'mode', '看什么', [('solve', '解比例'), ('direct', '正比例'), ('inverse', '反比例')], 'solve', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 1, 12, 1, 3), ('range', 'b', '数 b', 1, 12, 1, 4), ('range', 'c', '数 c', 1, 12, 1, 6)],
    script=r'''
function fnum(x){ let s = x.toFixed(2); s = s.replace(/0+$/, '').replace(/\.$/, ''); return s; }
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = S.c;
  let fbText = '';
  if(S.mode === 'solve'){
    const x = b * c / a;
    setStat('a', a + ' : ' + b + ' = ' + c + ' : x', C.blue);
    setStat('b', '内项积 = 外项积：' + b + ' × ' + c + ' = ' + a + ' × x', C.teal);
    setStat('c', 'x = ' + b + '×' + c + ' ÷ ' + a + ' = ' + fnum(x), C.amber);
    setStat('d', '验算：' + a + '÷' + b + ' = ' + fnum(a / b) + '，' + c + '÷' + fnum(x) + ' = ' + fnum(c / x), C.ink2);
    const y = 80, h = 48;
    const xs = [44, 130, 172, 216, 292, 334, 392];
    const vals = [a, ':', b, '=', c, ':', 'x'];
    for(let i = 0; i < vals.length; i++){
      const v = vals[i];
      if(v === ':' || v === '='){
        T(v, xs[i] + 8, y + h / 2, 24, C.ink, 'center', true);
      } else {
        const isX = v === 'x';
        box(xs[i], y, 56, h, isX ? C.amberL : C.blueL, isX ? C.amber : C.blue, 8);
        T(isX ? fnum(x) : v + '', xs[i] + 28, y + h / 2, 20, isX ? C.amber : C.blueD, 'center', true);
        T(isX ? 'x' : (i < 3 ? '外项' : '内项'), xs[i] + 28, y - 14, 10.5, isX ? C.amber : C.ink3, 'center');
      }
    }
    T('比例的基本性质：在比例里，两个外项的积等于两个内项的积。', 44, 176, 12.5, C.ink2);
    T('外项：' + a + ' 和 x　内项：' + b + ' 和 ' + c, 44, 206, 12.5, C.blue);
    T(b + ' × ' + c + ' = ' + (b * c) + '，所以 ' + a + ' × x = ' + (b * c), 44, 236, 12.5, C.teal);
    T('x = ' + (b * c) + ' ÷ ' + a + ' = ' + fnum(x), 44, 268, 15, C.amber, 'left', true);
    T('解比例的依据就是比例的基本性质。', 44, 306, 11.5, C.ink3);
    fbText = '解比例 ' + a + ' : ' + b + ' = ' + c + ' : x：' + b + ' × ' + c + ' = ' + a + ' × x，x = ' + fnum(x) + '。';
  } else {
    const isDir = S.mode === 'direct';
    const k = isDir ? a / b : a * b;
    const x0 = 54, x1 = Math.min(W - 210, 470), y0 = 66, y1 = 288, vmax = 12;
    const X = x => x0 + x / vmax * (x1 - x0);
    const Y = y => y1 - y / vmax * (y1 - y0);
    seg(x0, y0, x0, y1, C.ink2, 1.6); seg(x0, y1, x1, y1, C.ink2, 1.6);
    for(let v = 0; v <= vmax; v += 2){
      seg(X(v), y0, X(v), y1, '#eceae3', 1);
      seg(x0, Y(v), x1, Y(v), '#eceae3', 1);
      T(v + '', X(v), y1 + 16, 10, C.ink3, 'center');
      T(v + '', x0 - 8, Y(v), 10, C.ink3, 'right');
    }
    T('x', x1 + 8, y1, 12, C.ink2);
    T('y', x0, y0 - 14, 12, C.ink2);
    if(isDir){
      const xd = Math.min(vmax, vmax / k);
      seg(X(0), Y(0), X(xd), Y(k * xd), C.blue, 2.4);
      const xp = Math.min(c, xd), yp = k * xp;
      dot(X(xp), Y(yp), 5, C.amber);
      T('(' + fnum(xp) + ', ' + fnum(yp) + ')', X(xp) + 8, Y(yp) - 12, 11, C.amber, 'left', true);
      setStat('a', 'y / x = k（一定）', C.blue);
      setStat('b', 'k = ' + a + ' ÷ ' + b + ' = ' + fnum(k), C.teal);
      setStat('c', 'x = ' + c + ' 时，y = ' + fnum(k * c), C.amber);
      setStat('d', '图像是一条过原点的直线', C.ink2);
      T('正比例：两种量相除的商一定', x0, 36, 13, C.blueD, 'left', true);
      T('图像是一条经过原点的直线，', x1 + 24, 96, 12, C.ink2);
      T('x 越大，y 越大。', x1 + 24, 118, 12, C.ink2);
      T('关系式：y ÷ x = k（一定）', x1 + 24, 156, 12, C.blue);
      T('例：速度一定，路程和时间', x1 + 24, 196, 11.5, C.ink3);
      T('成正比例。', x1 + 24, 216, 11.5, C.ink3);
      fbText = '正比例 y ÷ x = ' + fnum(k) + '（一定），图像是过原点的直线；x = ' + c + ' 时 y = ' + fnum(k * c) + '。';
    } else {
      const xs = Math.max(0.4, k / vmax);
      ctx.strokeStyle = C.teal; ctx.lineWidth = 2.4; ctx.beginPath();
      let first = true;
      for(let i = 0; i <= 100; i++){
        const xv = xs + (vmax - xs) * i / 100;
        const yv = k / xv;
        if(yv > vmax + 0.2) continue;
        if(first){ ctx.moveTo(X(xv), Y(Math.min(yv, vmax))); first = false; }
        else ctx.lineTo(X(xv), Y(Math.min(yv, vmax)));
      }
      ctx.stroke();
      const xp = Math.max(xs, Math.min(vmax, c)), yp = k / xp;
      dot(X(xp), Y(yp), 5, C.amber);
      T('(' + fnum(xp) + ', ' + fnum(yp) + ')', X(xp) + 8, Y(yp) - 12, 11, C.amber, 'left', true);
      setStat('a', 'x × y = k（一定）', C.blue);
      setStat('b', 'k = ' + a + ' × ' + b + ' = ' + fnum(k), C.teal);
      setStat('c', 'x = ' + c + ' 时，y = ' + fnum(k / c), C.amber);
      setStat('d', '图像是双曲线的一支', C.ink2);
      T('反比例：两种量相乘的积一定', x0, 36, 13, C.blueD, 'left', true);
      T('图像是一条曲线（双曲线的一支），', x1 + 24, 96, 12, C.ink2);
      T('x 越大，y 越小。', x1 + 24, 118, 12, C.ink2);
      T('关系式：x × y = k（一定）', x1 + 24, 156, 12, C.teal);
      T('例：路程一定，速度和时间', x1 + 24, 196, 11.5, C.ink3);
      T('成反比例。', x1 + 24, 216, 11.5, C.ink3);
      fbText = '反比例 x × y = ' + fnum(k) + '（一定），图像是双曲线的一支；x = ' + c + ' 时 y = ' + fnum(k / c) + '。';
    }
  }
  $('fb').textContent = fbText;
}
''',
    explain=dict(
        principle='表示两个比相等的式子叫比例。比例的基本性质：在比例里，两个外项的积等于两个内项的积，这是解比例的依据。两种相关联的量，如果比值一定，就成正比例，关系式 y/x = k，图像是一条过原点的直线；如果乘积一定，就成反比例，关系式 xy = k，图像是双曲线的一支。',
        howto='切换“解比例 / 正比例 / 反比例”：解比例看四个数框和基本性质；正、反比例看坐标系中的图像和目标点，拖动 a、b、c 改变比值或乘积。',
        conclusion='解比例：外项积 = 内项积 → 求出未知项；正比例商一定（同增同减），反比例积一定（一增一减）。',
        pitfall='判断正反比例时先看两种量是相除还是相乘；解比例时不要把内项外项的位置弄反；正比例图像一定过原点；反比例图像不与坐标轴相交。',
    ),
))

# ───────── 六下 第五单元 数学广角——鸽巢问题 ─────────
TOOLS.append(ptool(
    path='数学/小学/鸽巢问题实验室.html', title='鸽巢问题实验室', topic='数学广角——鸽巢问题', difficulty='中', priority='B', cognitive='分解',
    desc='拖动鸽子数和鸽巢数，看鸽子平均放进鸽巢后，为什么总有一个鸽巢至少放进几只',
    sub='把 5 只鸽子放进 4 个鸽巢，总有一个鸽巢至少放进几只？',
    stats=[('a', '鸽子数', '—'), ('b', '鸽巢数', '—'), ('c', '总有一个巢至少', '—'), ('d', '算式', '—')],
    controls=[('range', 'n', '鸽子数', 3, 12, 1, 5), ('range', 'm', '鸽巢数', 2, 5, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, m = S.m;
  const q = Math.floor(n / m), r = n % m;
  const least = q + (r > 0 ? 1 : 0);
  setStat('a', n + ' 只', C.blue);
  setStat('b', m + ' 个', C.teal);
  setStat('c', least + ' 只', C.amber);
  setStat('d', n + ' ÷ ' + m + ' = ' + q + (r > 0 ? ' …… ' + r : '（没有余数）'), C.ink2);
  const bw = 72, gap = 18, totalW = m * bw + (m - 1) * gap;
  const x0 = Math.max(20, (W - totalW) / 2), y = 128, bh = 86;
  T('把 ' + n + ' 只鸽子放进 ' + m + ' 个鸽巢', W / 2, 46, 14, C.blueD, 'center', true);
  for(let i = 0; i < m; i++){
    const cnt = i < r ? q + 1 : q;
    const bx = x0 + i * (bw + gap);
    const hi = i === 0 && r > 0;
    box(bx, y, bw, bh, hi ? C.amberL : '#f6f4ef', hi ? C.amber : C.border, 10);
    T('鸽巢 ' + (i + 1), bx + bw / 2, y - 16, 11.5, C.ink2, 'center');
    for(let k = 0; k < cnt; k++){
      const col = k % 3, row = Math.floor(k / 3);
      dot(bx + 16 + col * 20, y + 22 + row * 22, 7, hi ? C.amber : C.blue);
    }
    T(cnt + ' 只', bx + bw / 2, y + bh + 18, 12, hi ? C.amber : C.ink2, 'center', hi);
  }
  const yy = 286;
  if(r > 0){
    T(n + ' ÷ ' + m + ' = ' + q + ' …… ' + r + '，如果每个鸽巢只放 ' + q + ' 只，还剩 ' + r + ' 只，', 30, yy, 12.5, C.ink2);
    T('剩下的 ' + r + ' 只无论放进哪个鸽巢，总有一个鸽巢至少有 ' + (q + 1) + ' 只。', 30, yy + 26, 12.5, C.amber);
  } else {
    T(n + ' ÷ ' + m + ' = ' + q + '，没有余数，平均每个鸽巢放 ' + q + ' 只，', 30, yy, 12.5, C.ink2);
    T('所以总有一个鸽巢至少有 ' + q + ' 只。', 30, yy + 26, 12.5, C.amber);
  }
  $('fb').textContent = n + ' 只鸽子放进 ' + m + ' 个鸽巢：' + n + ' ÷ ' + m + ' = ' + q + (r > 0 ? ' …… ' + r : '') + '，总有一个鸽巢至少放进 ' + least + ' 只鸽子。';
}
''',
    explain=dict(
        principle='把 n 个物体任意放进 m 个抽屉（鸽巢）里，如果 n ÷ m = q …… r，那么总有一个抽屉里至少放进 q+1 个物体（r = 0 时至少 q 个）。这个结论叫抽屉原理（鸽巢原理）。证明时考虑“最坏情况”：尽量平均分，多出来的无论放哪都会使某个鸽巢达到 q+1。',
        howto='拖动鸽子数和鸽巢数，看画布上鸽子被尽量平均地放进每个鸽巢，琥珀色的鸽巢就是“至少 q+1 只”的那一个。',
        conclusion='先求商和余数：商 + 1 = 至少放进的数量（有余数时）；没有余数时，至少 = 商。',
        pitfall='“至少”指的是无论怎么放都一定会出现的数量，要考虑最平均（最坏）的放法；有余数时是商加 1，不是商；没有余数时不是商加 1；注意题目中是“总有一个”而不是“每个”。',
    ),
))

# ───────── 六下 第六单元 整理和复习 ─────────
TOOLS.append(ptool(
    path='数学/小学/小学总复习实验室.html', title='小学总复习实验室', topic='整理和复习', difficulty='中', priority='B', cognitive='比较',
    desc='切换数与代数、图形与几何、统计与概率、单位换算四个板块，用同一个数回顾小学核心知识',
    sub='小学六年学了哪些核心知识？用一张卡片串起来。',
    stats=[('a', '板块', '—'), ('b', '核心知识 1', '—'), ('c', '核心知识 2', '—'), ('d', '核心知识 3', '—')],
    controls=[('buttons', 'topic', '板块', [('num', '数与代数'), ('geo', '图形与几何'), ('stat', '统计与概率'), ('unit', '单位换算')], 'num', 'grid-column:1/-1'),
              ('range', 'x', '数值', 1, 100, 1, 12)],
    script=r'''
function gcd(a, b){ while(b){ const t = a % b; a = b; b = t; } return a || 1; }
function isPrime(n){
  if(n < 2) return false;
  for(let i = 2; i * i <= n; i++) if(n % i === 0) return false;
  return true;
}
function fnum(x){ let s = x.toFixed(2); s = s.replace(/0+$/, '').replace(/\.$/, ''); return s; }
function draw(){
  const W = clearBg();
  const x = S.x;
  const cards = [];
  if(S.topic === 'num'){
    let fc = 0;
    for(let i = 1; i <= x; i++) if(x % i === 0) fc++;
    const g = gcd(x, 100);
    cards.push(['数 ' + x, isPrime(x) ? x + ' 是质数' : (x === 1 ? '1 既不是质数也不是合数' : x + ' 是合数'), '因数有 ' + fc + ' 个']);
    cards.push(['分数 / 小数 / 百分数', x + '/100 = ' + fnum(x / 100) + ' = ' + x + '%', '约分：' + x + '/100 = ' + (x / g) + '/' + (100 / g)]);
    cards.push(['比与比例', x + ' : 100 化简为 ' + (x / g) + ' : ' + (100 / g), '比值 = ' + fnum(x / 100)]);
    cards.push(['运算定律', 'a + b = b + a（交换律）', 'a × b = b × a；a×(b+c) = ab + ac']);
    setStat('a', '数与代数', C.blue);
    setStat('b', '质数 / 合数 / 因数', C.teal);
    setStat('c', '分数 · 小数 · 百分数', C.amber);
    setStat('d', '比与比例', C.blueD);
  } else if(S.topic === 'geo'){
    const r = Math.min(10, x);
    const a = Math.min(10, x), b = 5;
    cards.push(['圆（r = ' + r + '）', '周长 C = 2πr = ' + fnum(2 * 3.14 * r), '面积 S = πr² = ' + fnum(3.14 * r * r)]);
    cards.push(['长方形（' + a + ' × ' + b + '）', '周长 = 2×(' + a + '+' + b + ') = ' + 2 * (a + b), '面积 = ' + a + ' × ' + b + ' = ' + a * b]);
    cards.push(['长方体（' + a + '×' + b + '×2）', '表面积 = 2×(' + a * b + '+' + b * 2 + '+' + a * 2 + ') = ' + 2 * (a * b + b * 2 + a * 2), '体积 = ' + a + '×' + b + '×2 = ' + a * b * 2]);
    cards.push(['三角形（底 ' + a + '，高 4）', '面积 = 底 × 高 ÷ 2 = ' + a * 4 / 2, '内角和 = 180°']);
    setStat('a', '图形与几何', C.blue);
    setStat('b', '周长与面积', C.teal);
    setStat('c', '表面积与体积', C.amber);
    setStat('d', '平面图形与立体图形', C.blueD);
  } else if(S.topic === 'stat'){
    const base = ((x - 1) % 80) + 10;
    const data = [base, base + 2, base + 4, base + 1, base + 3];
    const sum = data.reduce((s, v) => s + v, 0);
    const avg = sum / data.length;
    cards.push(['一组数据', data.join('、'), '共 ' + data.length + ' 个数据']);
    cards.push(['平均数', '总和 ÷ 个数 = ' + sum + ' ÷ ' + data.length, '= ' + fnum(avg)]);
    cards.push(['条形统计图', '能看出数量的多少', '最大 ' + Math.max.apply(null, data) + '，最小 ' + Math.min.apply(null, data)]);
    cards.push(['折线统计图', '能看出数量的增减变化', '扇形统计图：看出部分与整体的关系']);
    setStat('a', '统计与概率', C.blue);
    setStat('b', '平均数 = 总和 ÷ 个数', C.teal);
    setStat('c', '条形 / 折线 / 扇形统计图', C.amber);
    setStat('d', '可能性有大有小', C.blueD);
  } else {
    cards.push(['长度（' + x + ' 米）', x + ' 米 = ' + x * 10 + ' 分米 = ' + x * 100 + ' 厘米', '= ' + x * 1000 + ' 毫米']);
    cards.push(['面积（' + x + ' 平方米）', x + ' 平方米 = ' + x * 100 + ' 平方分米', '1 公顷 = 10000 平方米']);
    cards.push(['体积 / 容积（' + x + ' 升）', x + ' 升 = ' + x * 1000 + ' 毫升', '1 立方分米 = 1 升']);
    cards.push(['质量与时间', x + ' 千克 = ' + x * 1000 + ' 克', x + ' 分 = ' + x * 60 + ' 秒']);
    setStat('a', '单位换算', C.blue);
    setStat('b', '长度 / 面积 / 体积', C.teal);
    setStat('c', '质量 / 时间', C.amber);
    setStat('d', '进率要记牢', C.blueD);
  }
  const cw = Math.min((W - 72) / 2, 300), ch = 112;
  cards.forEach((c, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const px = 36 + col * (cw + 24), py = 44 + row * (ch + 18);
    box(px, py, cw, ch, '#faf9f5', C.border, 10);
    box(px, py, 5, ch, [C.blue, C.teal, C.amber, C.blueD][i], null, 3);
    T(c[0], px + 18, py + 24, 12.5, C.blueD, 'left', true);
    T(c[1], px + 18, py + 56, 12, C.ink2, 'left');
    T(c[2], px + 18, py + 82, 12, C.ink2, 'left');
  });
  $('fb').textContent = '小学总复习：' + cards.map(c => c[0]).join(' / ') + '。';
}
''',
    explain=dict(
        principle='小学数学的核心知识可以分成四个板块：数与代数（数的认识、四则运算、式与方程、比和比例）、图形与几何（平面图形与立体图形的特征、周长面积体积）、统计与概率（统计图、平均数、可能性）、单位换算（长度、面积、体积、质量、时间）。复习时把知识串成网，用一个数就能带出很多知识。',
        howto='切换四个板块，拖动“数值”滑杆，看四张知识卡片上的结果怎样随这个数变化，体会知识之间的联系。',
        conclusion='复习不是背公式，而是把零散知识连成结构；同一个数可以串起质数、因数、分数、比、面积、体积、平均数、单位换算等不同知识。',
        pitfall='单位换算要看进率：长度相邻单位进率是 10，面积相邻单位进率是 100，体积相邻单位进率是 1000；周长和面积单位不同；求平均数要用总和除以个数；解方程后要检验。',
    ),
))
