# -*- coding: utf-8 -*-
"""数学 · 补齐（四）：小学三年级至四年级 28 个缺单元（人教版）。"""
from math_primary_lib import ptool

TOOLS = []

# ───────── 三上 第一单元 时、分、秒 ─────────
TOOLS.append(ptool(
    path='数学/小学/时分秒实验室.html', title='时分秒实验室', topic='时、分、秒', difficulty='易', priority='B', cognitive='表征',
    desc='拖动时、分、秒，看钟面上三根针的位置，认识 1 时 = 60 分、1 分 = 60 秒',
    sub='秒针走一圈，分针走多少？分针走一圈，时针走多少？',
    stats=[('a', '时刻', '8时30分20秒'), ('b', '时针 / 分针', '8 和 9 之间 / 指向 6'), ('c', '秒针', '指向 4（20 秒）'), ('d', '单位换算', '1 时 = 60 分，1 分 = 60 秒')],
    controls=[('range', 'h', '时', 1, 12, 1, 8), ('range', 'm', '分', 0, 59, 1, 30), ('range', 's', '秒', 0, 59, 1, 20)],
    script=r'''
function draw(){
  const W = clearBg();
  const h = S.h, m = S.m, s = S.s, cx = Math.min(W * 0.3, 230), cy = 176, r = 112;
  setStat('a', h + '时' + m + '分' + s + '秒', C.blue);
  setStat('b', '时针在 ' + h + ' 和 ' + (h % 12 + 1) + ' 之间，分针指向 ' + (m === 0 ? 12 : Math.floor(m / 5)) + (m % 5 ? ' 过一点' : ''));
  setStat('c', '秒针指向 ' + (s === 0 ? 12 : Math.floor(s / 5)) + (s % 5 ? ' 过一点' : '') + '（' + s + ' 秒）', C.teal);
  setStat('d', '1 时 = 60 分，1 分 = 60 秒');
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  for(let i = 0; i < 60; i++){
    const a = i * Math.PI / 30, big = i % 5 === 0;
    seg(cx + Math.cos(a) * (r - (big ? 15 : 7)), cy + Math.sin(a) * (r - (big ? 15 : 7)), cx + Math.cos(a) * (r - 3), cy + Math.sin(a) * (r - 3), big ? C.ink2 : C.ink3, big ? 2 : 1);
  }
  for(let i = 1; i <= 12; i++){ const a = i * Math.PI / 6 - Math.PI / 2; T(i + '', cx + Math.cos(a) * (r - 34), cy + Math.sin(a) * (r - 34), 15, C.ink, 'center', true); }
  const ha = ((h % 12) + m / 60 + s / 3600) * Math.PI / 6 - Math.PI / 2;
  const ma = (m + s / 60) * Math.PI / 30 - Math.PI / 2, sa = s * Math.PI / 30 - Math.PI / 2;
  seg(cx, cy, cx + Math.cos(ha) * 52, cy + Math.sin(ha) * 52, C.blue, 5);
  seg(cx, cy, cx + Math.cos(ma) * 78, cy + Math.sin(ma) * 78, C.teal, 3);
  seg(cx, cy, cx + Math.cos(sa) * 92, cy + Math.sin(sa) * 92, C.red, 1.6);
  dot(cx, cy, 5, C.ink);
  const rx = Math.max(W * 0.56, 370);
  if(W - rx > 150){
    box(rx, 90, 180, 58, '#f6f4ef', C.ink2, 10);
    T((h < 10 ? '0' + h : h) + ':' + (m < 10 ? '0' + m : m) + ':' + (s < 10 ? '0' + s : s), rx + 90, 119, 24, C.blueD, 'center', true);
    T('时针走 1 大格 = 1 时', rx, 180, 12, C.blue);
    T('分针走 1 小格 = 1 分，1 圈 = 60 分', rx, 204, 12, C.teal);
    T('秒针走 1 小格 = 1 秒，1 圈 = 60 秒', rx, 228, 12, C.red);
    T('1 分 = 60 秒　1 时 = 60 分 = 3600 秒', rx, 262, 11.5, C.ink2);
  }
  $('fb').textContent = '钟面时刻 ' + h + '时' + m + '分' + s + '秒；秒针走 1 圈（60 秒），分针正好走 1 小格（1 分）。';
}
''',
    explain=dict(
        principle='钟面上有 12 个大格、60 个小格。时针走 1 大格是 1 时；分针走 1 小格是 1 分、走 1 圈是 60 分；秒针走 1 小格是 1 秒、走 1 圈是 60 秒。所以 1 时 = 60 分，1 分 = 60 秒。',
        howto='拖动时、分、秒三个滑杆，看钟面上时针、分针、秒针的转动与右侧电子表显示，体会三根针的联动关系。',
        conclusion='秒针走一圈，分针走 1 小格；分针走一圈，时针走 1 大格；相邻时间单位之间的进率都是 60。',
        pitfall='时间单位之间的进率是 60，不是 100（1 分 = 60 秒）；时针在两个数之间时读较小的数；计算经过时间时，如果分钟不够减，要向小时借 1 时化成 60 分。',
    ),
))

# ───────── 三上 第二单元 万以内的加法和减法（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/万以内加减法口算实验室.html', title='万以内加减法口算实验室', topic='万以内的加法和减法（一）', difficulty='易', priority='A', cognitive='分析',
    desc='拖动两个两位数，看口算时怎样把加数（减数）拆成整十数和一位数',
    sub='47 + 26 可以怎样拆开来口算？',
    stats=[('a', '算式', '47 + 26 = 73'), ('b', '拆分过程', '47 + 20 + 6'), ('c', '结果', '73'), ('d', '验算', '—')],
    controls=[('buttons', 'op', '运算', [('add', '加法'), ('sub', '减法')], 'add', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 10, 99, 1, 47), ('range', 'b', '数 b', 10, 99, 1, 26)],
    script=r'''
function draw(){
  const W = clearBg();
  let a = S.a, b = S.b, res, steps, expr, note;
  if(S.op === 'add'){
    res = a + b; expr = a + ' + ' + b + ' = ' + res;
    const bt = Math.floor(b / 10) * 10, bo = b % 10;
    steps = [a + ' + ' + bt + ' = ' + (a + bt), (a + bt) + ' + ' + bo + ' = ' + res];
    note = '把 ' + b + ' 拆成 ' + bt + ' 和 ' + bo + '，先加整十数，再加一位数';
  } else {
    if(a < b){ const t = a; a = b; b = t; }
    res = a - b; expr = a + ' − ' + b + ' = ' + res;
    const bt = Math.floor(b / 10) * 10, bo = b % 10;
    steps = [a + ' − ' + bt + ' = ' + (a - bt), (a - bt) + ' − ' + bo + ' = ' + res];
    note = '把 ' + b + ' 拆成 ' + bt + ' 和 ' + bo + '，先减整十数，再减一位数';
  }
  setStat('a', expr, C.blue); setStat('b', steps[0] + '；' + steps[1], C.teal); setStat('c', res + '', C.blueD);
  setStat('d', S.op === 'add' ? res + ' − ' + b + ' = ' + a + ' ✓' : res + ' + ' + b + ' = ' + a + ' ✓', C.amber);
  T(expr, 28, 36, 20, C.blueD, 'left', true);
  T(note, 28, 66, 12.5, C.ink2);
  box(48, 104, Math.min(W - 120, 380), 44, C.blueL, C.blue, 8); T('第 1 步：' + steps[0], 66, 126, 14, C.blueD, 'left', true);
  box(48, 162, Math.min(W - 120, 380), 44, C.tealL, C.teal, 8); T('第 2 步：' + steps[1], 66, 184, 14, C.teal, 'left', true);
  box(48, 220, Math.min(W - 120, 380), 44, C.amberL, C.amber, 8); T('口算结果：' + res, 66, 242, 14, C.amber, 'left', true);
  T('口算两位数加减两位数：先算整十数，再算个位数。', 28, H - 22, 12, C.ink3);
  $('fb').textContent = expr + '：' + steps[0] + '，' + steps[1] + '。';
}
''',
    explain=dict(
        principle='口算两位数加减两位数时，可以把一个数拆成整十数和一位数，分两步算：先加（减）整十数，再加（减）一位数；也可以把两个数都拆成整十数和一位数，整十数加整十数、一位数加一位数。',
        howto='切换加法、减法，拖动 a、b 滑杆，看画布上的两步口算过程与验算算式。',
        conclusion='口算的关键是“拆”：拆成整十数和一位数，把复杂计算变成简单的口算；加法和减法互为验算。',
        pitfall='口算减法时，如果个位不够减，要先减整十数再减一位数（或先减一位数再减整十数），不要直接算成负数；两位数减两位数时注意退位；加法的验算用减法，减法的验算用加法。',
    ),
))

# ───────── 三上 第三单元 测量 ─────────
TOOLS.append(ptool(
    path='数学/小学/测量单位换算实验室.html', title='测量单位换算实验室', topic='测量', difficulty='易', priority='A', cognitive='归纳',
    desc='选择长度或质量单位，拖动数值，看千米、米、分米、厘米、毫米（吨、千克、克）之间的换算',
    sub='1 米 = 多少毫米？1 吨 = 多少克？相邻单位之间的进率是多少？',
    stats=[('a', '当前单位', '米（m）'), ('b', '数值', '5 米'), ('c', '换算结果', '—'), ('d', '进率', '—')],
    controls=[('buttons', 'kind', '单位类别', [('len', '长度单位'), ('mass', '质量单位')], 'len', 'grid-column:1/-1'),
              ('range', 'v', '数值', 1, 99, 1, 5)],
    script=r'''
const LEN = [['千米', 'km', 1000], ['米', 'm', 10], ['分米', 'dm', 10], ['厘米', 'cm', 10], ['毫米', 'mm', 1]];
const MASS = [['吨', 't', 1000], ['千克', 'kg', 1000], ['克', 'g', 1]];
function draw(){
  const W = clearBg();
  const v = S.v, isLen = S.kind === 'len';
  const U = isLen ? LEN : MASS;
  // 以最小单位为基准换算
  const base = []; let acc = 1;
  for(let i = U.length - 1; i >= 0; i--){ base[i] = acc; acc *= U[i][2]; }
  const total = v * base[0];
  const lines = U.map((u, i) => v + ' ' + u[0] + ' = ' + (v * base[0] / base[i]) + ' ' + u[0]);
  setStat('a', U[0][0] + '（' + U[0][1] + '）', C.blue); setStat('b', v + ' ' + U[0][0], C.blue);
  setStat('c', lines.slice(1, 4).join('；'), C.teal);
  setStat('d', isLen ? '1 千米 = 1000 米，1 米 = 10 分米 = 100 厘米 = 1000 毫米' : '1 吨 = 1000 千克，1 千克 = 1000 克');
  T((isLen ? '长度单位' : '质量单位') + '换算（' + v + ' ' + U[0][0] + '）', 28, 32, 14, C.blueD, 'left', true);
  const x0 = 60, y0 = 84, rowH = 44;
  U.forEach((u, i) => {
    const y = y0 + i * rowH, on = i === 0;
    box(x0, y, Math.min(W - 140, 440), 34, on ? C.blueL : '#f6f4ef', on ? C.blue : C.border, 6);
    T(u[0] + '（' + u[1] + '）', x0 + 14, y + 17, 12.5, on ? C.blueD : C.ink2, 'left', on);
    T((v * base[0] / base[i]) + ' ' + u[0], x0 + Math.min(W - 200, 260), y + 17, 13, on ? C.blueD : C.teal, 'left', true);
    if(i < U.length - 1){
      const ratio = U[i][2] * base[i] / base[i + 1];
      T('× ' + ratio, x0 + Math.min(W - 140, 440) - 12, y + 17, 11, C.amber, 'right', true);
    }
  });
  T('大单位化小单位乘进率，小单位化大单位除以进率。', 28, H - 22, 12, C.ink2);
  $('fb').textContent = lines.slice(0, 4).join('；') + '。';
}
''',
    explain=dict(
        principle='长度单位：千米、米、分米、厘米、毫米，相邻的米、分米、厘米、毫米之间进率是 10，1 千米 = 1000 米。质量单位：吨、千克、克，1 吨 = 1000 千克，1 千克 = 1000 克。大单位化成小单位乘进率，小单位化成大单位除以进率。',
        howto='切换长度单位、质量单位，拖动数值滑杆，看换算阶梯上各单位对应的数值与进率。',
        conclusion='1 米 = 10 分米 = 100 厘米 = 1000 毫米；1 千米 = 1000 米；1 吨 = 1000 千克 = 1000000 克。换算时先想两个单位之间的进率。',
        pitfall='米、分米、厘米、毫米之间进率是 10，但米到千米进率是 1000；吨到千克、千克到克进率是 1000；比较大小或加减计算前要先统一单位；不要漏写单位。',
    ),
))

# ───────── 三上 第四单元 万以内的加法和减法（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/万以内加减法笔算实验室.html', title='万以内加减法笔算实验室', topic='万以内的加法和减法（二）', difficulty='中', priority='A', cognitive='分析',
    desc='拖动三位数，看竖式笔算时哪一位进位、哪一位退位，并学会验算',
    sub='笔算加法时哪一位满十要向前一位进 1？减法哪一位不够减要退 1？',
    stats=[('a', '算式', '356 + 287 = 643'), ('b', '进位 / 退位', '—'), ('c', '结果', '643'), ('d', '验算', '—')],
    controls=[('buttons', 'op', '运算', [('add', '加法'), ('sub', '减法')], 'add', 'grid-column:1/-1'),
              ('range', 'a', '三位数 a', 100, 999, 1, 356), ('range', 'b', '三位数 b', 100, 999, 1, 287)],
    script=r'''
function draw(){
  const W = clearBg();
  let a = S.a, b = S.b;
  if(S.op === 'sub' && a < b){ const t = a; a = b; b = t; }
  const isAdd = S.op === 'add';
  const da = [Math.floor(a / 100), Math.floor(a / 10) % 10, a % 10];
  const db = [Math.floor(b / 100), Math.floor(b / 10) % 10, b % 10];
  let res = isAdd ? a + b : a - b;
  const dr = [Math.floor(res / 100), Math.floor(res / 10) % 10, res % 10];
  let carry = [0, 0, 0], note;
  if(isAdd){
    let c = 0; for(let i = 2; i >= 0; i--){ const s = da[i] + db[i] + c; carry[i] = s >= 10 ? 1 : 0; c = s >= 10 ? 1 : 0; }
    const pos = [];
    if(carry[2]) pos.push('个位'); if(carry[1]) pos.push('十位'); if(carry[0]) pos.push('百位');
    note = pos.length ? pos.join('、') + '满十，向前一位进 1' : '各位相加都不满十，不进位';
    setStat('b', pos.length ? '进位的数位：' + pos.join('、') : '不进位', C.amber);
    setStat('d', res + ' − ' + b + ' = ' + a + ' ✓');
  } else {
    let br = 0; for(let i = 2; i >= 0; i--){ if(da[i] - br < db[i]){ carry[i] = 1; br = 1; } else br = 0; }
    const pos = [];
    if(carry[2]) pos.push('个位'); if(carry[1]) pos.push('十位'); if(carry[0]) pos.push('百位');
    note = pos.length ? pos.join('、') + '不够减，从前一位退 1 当 10' : '各位都够减，不退位';
    setStat('b', pos.length ? '退位的数位：' + pos.join('、') : '不退位', C.amber);
    setStat('d', res + ' + ' + b + ' = ' + a + ' ✓');
  }
  setStat('a', a + (isAdd ? ' + ' : ' − ') + b + ' = ' + res, C.blue); setStat('c', res + '', C.blueD);
  // 竖式
  const x0 = 110, cw = 58, y1 = 90, y2 = 138, y3 = 198;
  const fmt = n => n;
  const rows = [da, db, dr];
  // 进位/退位标记
  rows.forEach((d, r) => {
    const y = [y1, y2, y3][r];
    d.forEach((v, i) => T(v + '', x0 + i * cw, y, 22, r === 2 ? C.teal : C.ink, 'center', true));
  });
  seg(x0 - 34, y2 + 24, x0 + 2 * cw + 34, y2 + 24, C.ink2, 2);
  T(isAdd ? '+' : '−', x0 - 48, y2, 22, C.ink2, 'center', true);
  if(isAdd){ for(let i = 0; i < 3; i++) if(carry[i]) T('1', x0 + i * cw - 18, [y1, y2, y3][i] - 28, 12, C.red, 'center', true); }
  else { for(let i = 0; i < 3; i++) if(carry[i]) T('·', x0 + i * cw - 18, [y1, y2, y3][i] - 28, 20, C.red, 'center', true); }
  // 右侧说明
  const rx = Math.max(x0 + 3 * cw + 60, W * 0.5);
  if(W - rx > 150){
    T('笔算要点', rx, 90, 13, C.ink, 'left', true);
    T('1. 相同数位对齐；', rx, 120, 12, C.ink2);
    T('2. 从个位算起；', rx, 144, 12, C.ink2);
    T('3. ' + (isAdd ? '哪一位满十就向前一位进 1；' : '哪一位不够减就从前一位退 1；'), rx, 168, 12, C.ink2);
    T('4. 算完要验算。', rx, 192, 12, C.ink2);
    T(note, rx, 230, 12, C.amber, 'left', true);
  }
  $('fb').textContent = a + (isAdd ? ' + ' : ' − ') + b + ' = ' + res + '；' + note + '。';
}
''',
    explain=dict(
        principle='笔算三位数加减法：相同数位对齐，从个位算起。加法中哪一位上的数相加满十，就向前一位进 1；减法中哪一位上的数不够减，就从前一位退 1 当 10 再减。算完后可以用逆运算验算：和 − 一个加数 = 另一个加数；差 + 减数 = 被减数。',
        howto='切换加法、减法，拖动两个三位数滑杆，看竖式中哪一位有进位或退位标记，以及右侧的笔算要点与验算。',
        conclusion='笔算的关键是“数位对齐、从个位算起、满十进一、不够减退一”；验算可以检查计算是否正确。',
        pitfall='进位时不要把进上来的 1 忘记加；退位后前一位要减 1，不要忘记；减法中被减数中间有 0 时，退位后 0 要变成 9 再继续；验算用逆运算，不要用同样的方法再算一遍。',
    ),
))

# ───────── 三上 第五单元 倍的认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/倍的认识实验室.html', title='倍的认识实验室', topic='倍的认识', difficulty='易', priority='A', cognitive='表征',
    desc='拖动一份数和倍数，看第二行是第一行的几倍，理解“几个几”与倍的关系',
    sub='第一行有 3 个，第二行有 3 个 3，第二行是第一行的几倍？',
    stats=[('a', '一份数', '3 个'), ('b', '倍数', '3 倍'), ('c', '第二行数量', '9 个'), ('d', '关系式', '3 × 3 = 9')],
    controls=[('range', 'a', '一份数（第一行个数）', 1, 6, 1, 3), ('range', 'b', '几倍（第二行份数）', 1, 5, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, total = a * b;
  setStat('a', a + ' 个', C.blue); setStat('b', b + ' 倍', C.teal); setStat('c', total + ' 个', C.blueD);
  setStat('d', a + ' × ' + b + ' = ' + total + '（求一个数的几倍用乘法）');
  T('第一行（1 份）：' + a + ' 个', 28, 34, 13, C.blueD, 'left', true);
  const x0 = 60, gap = Math.min(44, (W - 120) / Math.max(total, 1));
  for(let i = 0; i < a; i++) dot(x0 + i * gap, 84, 13, C.blue);
  T('第二行（' + b + ' 份）：' + total + ' 个', 28, 140, 13, C.teal, 'left', true);
  for(let k = 0; k < b; k++){
    for(let i = 0; i < a; i++) dot(x0 + (k * a + i) * gap, 190, 13, k % 2 ? C.amber : C.teal);
    if(k > 0) seg(x0 + k * a * gap - gap / 2, 162, x0 + k * a * gap - gap / 2, 214, C.ink3, 1.2);
  }
  // 括线：每 a 个一份
  for(let k = 0; k < b; k++){
    const x1 = x0 + k * a * gap - 12, x2 = x0 + ((k + 1) * a - 1) * gap + 12;
    seg(x1, 152, x2, 152, C.ink3, 1.4);
    T('1 份', (x1 + x2) / 2, 146, 10.5, C.ink3, 'center');
  }
  T('第二行有 ' + b + ' 个 ' + a + '，所以第二行是第一行的 ' + b + ' 倍。', 28, 250, 12.5, C.ink2);
  T('求一个数的几倍是多少，用乘法：' + a + ' × ' + b + ' = ' + total + '。', 28, 276, 12.5, C.ink3);
  $('fb').textContent = '第一行 ' + a + ' 个，第二行有 ' + b + ' 个 ' + a + '，共 ' + total + ' 个，第二行是第一行的 ' + b + ' 倍。';
}
''',
    explain=dict(
        principle='倍的认识：把第一行的数量看作 1 份，第二行有这样的几份，就说第二行是第一行的几倍。求一个数的几倍是多少用乘法（一份数 × 倍数）；求一个数是另一个数的几倍用除法。',
        howto='拖动一份数和倍数滑杆，看第一行、第二行的点子与每份的划分，读关系式。',
        conclusion='“倍”是两个数量之间的关系，不是单位；1 份是几，第二行有几个这样的 1 份，就是几倍。',
        pitfall='“倍”不是单位，不能写成“3 倍个”；求“3 的 4 倍”用乘法 3×4，不是 3+4；已知“第二行是第一行的 3 倍”求第二行用乘法，求第一行用除法，要分清已知量。',
    ),
))

# ───────── 三上 第六单元 多位数乘一位数 ─────────
TOOLS.append(ptool(
    path='数学/小学/多位数乘一位数实验室.html', title='多位数乘一位数实验室', topic='多位数乘一位数', difficulty='中', priority='A', cognitive='分析',
    desc='拖动三位数与一位数，看竖式笔算中的进位与每一位的乘积',
    sub='234 × 3 时，百位、十位、个位分别怎么算？进位怎么处理？',
    stats=[('a', '算式', '234 × 3 = 702'), ('b', '拆分过程', '200×3 + 30×3 + 4×3'), ('c', '进位', '—'), ('d', '结果', '702')],
    controls=[('range', 'a', '三位数 a', 100, 999, 1, 234), ('range', 'b', '一位数 b', 2, 9, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, res = a * b;
  const d = [Math.floor(a / 100), Math.floor(a / 10) % 10, a % 10];
  const prod = [d[0] * b, d[1] * b, d[2] * b];
  setStat('a', a + ' × ' + b + ' = ' + res, C.blue);
  setStat('b', d[0] + '00×' + b + ' + ' + d[1] + '0×' + b + ' + ' + d[2] + '×' + b + ' = ' + (d[0] * b * 100) + ' + ' + (d[1] * b * 10) + ' + ' + prod[2], C.teal);
  setStat('c', (prod[2] >= 10 || prod[1] >= 10 || prod[0] >= 10) ? '有进位（个位起逐位相乘，满几十向前一位进几）' : '各位乘积不满十，不进位', C.amber);
  setStat('d', res + '', C.blueD);
  // 竖式
  const x0 = 110, cw = 58, y1 = 90, y2 = 140, y3 = 200;
  const s = '' + a;
  for(let i = 0; i < 3; i++) T(s[i], x0 + i * cw, y1, 22, C.ink, 'center', true);
  T('×', x0 - 48, y2, 22, C.ink2, 'center', true); T('' + b, x0 + 2 * cw, y2, 22, C.ink, 'center', true);
  seg(x0 - 40, y2 + 26, x0 + 2 * cw + 32, y2 + 26, C.ink2, 2);
  const rs = '' + res;
  for(let i = 0; i < rs.length; i++) T(rs[i], x0 + (3 - rs.length + i) * cw, y3, 22, C.teal, 'center', true);
  // 进位标记
  let c = 0;
  for(let i = 2; i >= 0; i--){ const p = d[i] * b + c; c = Math.floor(p / 10); if(c > 0) T(c + '', x0 + (i - 1) * cw - 4, y1 - 30, 12, C.red, 'center', true); }
  // 右侧分步
  const rx = Math.max(x0 + 3 * cw + 70, W * 0.5);
  if(W - rx > 150){
    T('分步计算', rx, 90, 13, C.ink, 'left', true);
    T('个位：' + d[2] + ' × ' + b + ' = ' + prod[2], rx, 122, 12, C.ink2);
    T('十位：' + d[1] + '0 × ' + b + ' = ' + (prod[1] * 10), rx, 146, 12, C.ink2);
    T('百位：' + d[0] + '00 × ' + b + ' = ' + (prod[0] * 100), rx, 170, 12, C.ink2);
    T('合起来：' + (prod[0] * 100) + ' + ' + (prod[1] * 10) + ' + ' + prod[2] + ' = ' + res, rx, 194, 12, C.teal, 'left', true);
    T('笔算：相同数位对齐，从个位乘起，', rx, 232, 11.5, C.ink3);
    T('哪一位乘得的积满几十，就向前一位进几。', rx, 254, 11.5, C.ink3);
  }
  $('fb').textContent = a + ' × ' + b + ' = ' + res + '：从个位起逐位相乘，满几十向前一位进几。';
}
''',
    explain=dict(
        principle='多位数乘一位数的笔算：把一位数与多位数的每一位分别相乘，从个位算起，哪一位乘得的积满几十，就向前一位进几；最后把各位的积按数位加起来。口算时可以把多位数拆成整百、整十和个位数分别乘。',
        howto='拖动三位数和一位数滑杆，看竖式中每一位的乘积、进位标记与右侧的分步计算。',
        conclusion='多位数乘一位数可以拆成整百数×一位数、整十数×一位数、个位数×一位数再相加；竖式计算要从个位起，注意进位。',
        pitfall='进位不要漏加：每一位的积要加上前一位进上来的数；积的位数可能比多位数多一位（如 234×3=702 是三位数，但 500×3=1500 是四位数）；0 乘任何数都得 0，但要注意占位。',
    ),
))

# ───────── 三上 第九单元 集合 ─────────
TOOLS.append(ptool(
    path='数学/小学/集合韦恩图实验室.html', title='集合韦恩图实验室', topic='数学广角——集合', difficulty='中', priority='B', cognitive='推理',
    desc='拖动两个小组的人数和两项都参加的人数，用韦恩图算出一共有多少人',
    sub='为什么“5 + 4”不等于总人数？重复参加的人被数了几次？',
    stats=[('a', '参加语文小组', '5 人'), ('b', '参加数学小组', '4 人'), ('c', '两项都参加', '2 人'), ('d', '一共有', '5 + 4 − 2 = 7 人')],
    controls=[('range', 'a', '参加语文小组人数', 2, 8, 1, 5), ('range', 'b', '参加数学小组人数', 2, 8, 1, 4),
              ('range', 'c', '两项都参加人数', 0, 4, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = Math.min(S.c, a, b), total = a + b - c;
  setStat('a', a + ' 人', C.blue); setStat('b', b + ' 人', C.teal); setStat('c', c + ' 人', C.amber);
  setStat('d', a + ' + ' + b + ' − ' + c + ' = ' + total + ' 人', C.blueD);
  const cx = Math.min(W * 0.3, 240), cy = 180, r = 100;
  ctx.fillStyle = 'rgba(42,92,143,.14)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.arc(cx - 44, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(15,110,86,.14)'; ctx.strokeStyle = C.teal; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.arc(cx + 44, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  T('语文', cx - 92, cy - r - 16, 13, C.blue, 'center', true); T('数学', cx + 92, cy - r - 16, 13, C.teal, 'center', true);
  T((a - c) + '', cx - 92, cy, 20, C.blueD, 'center', true);
  T((b - c) + '', cx + 92, cy, 20, C.teal, 'center', true);
  T(c + '', cx, cy, 20, C.amber, 'center', true);
  T('只参加语文', cx - 92, cy + 28, 10.5, C.ink2, 'center'); T('只参加数学', cx + 92, cy + 28, 10.5, C.ink2, 'center');
  T('两项都参加', cx, cy + 28, 10.5, C.ink2, 'center');
  // 右侧说明
  const rx = Math.max(W * 0.56, 380);
  if(W - rx > 150){
    T('容斥原理（集合思想）', rx, 84, 13, C.ink, 'left', true);
    T('只参加语文：' + a + ' − ' + c + ' = ' + (a - c) + ' 人', rx, 118, 12, C.blue);
    T('只参加数学：' + b + ' − ' + c + ' = ' + (b - c) + ' 人', rx, 142, 12, C.teal);
    T('两项都参加：' + c + ' 人', rx, 166, 12, C.amber);
    T('总人数 = ' + a + ' + ' + b + ' − ' + c + ' = ' + total + ' 人', rx, 200, 13, C.blueD, 'left', true);
    T('直接相加时，两项都参加的人被数了', rx, 238, 11.5, C.ink3);
    T('两次，所以要减去一次。', rx, 260, 11.5, C.ink3);
  }
  $('fb').textContent = '参加语文 ' + a + ' 人、数学 ' + b + ' 人，两项都参加 ' + c + ' 人，一共 ' + a + ' + ' + b + ' − ' + c + ' = ' + total + ' 人。';
}
''',
    explain=dict(
        principle='用集合（韦恩图）表示两个有重叠部分的小组：两项都参加的人在“只参加语文”和“只参加数学”里都没有被数到，直接相加时被数了两次。所以总人数 = 语文人数 + 数学人数 − 两项都参加的人数（容斥原理）。',
        howto='拖动三个滑杆，看韦恩图三个区域的人数变化与总人数算式，注意“两项都参加”不能超过任一组人数。',
        conclusion='有重叠的两部分求总数，用“两数之和 − 重叠部分”；重叠部分越多，总人数比两数之和少得越多。',
        pitfall='两项都参加的人不是 0 时，不能直接把两个小组人数相加；重叠部分不能大于任一小组的人数；画韦恩图时两个圆一定要有交集，交集里写两项都参加的人数。',
    ),
))

# ───────── 三下 第一单元 位置与方向（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/方向与位置实验室.html', title='方向与位置实验室', topic='位置与方向（一）', difficulty='易', priority='B', cognitive='表征',
    desc='点选八个方向，看它们在地图上的位置、相对方向和顺时针顺序',
    sub='地图上的方向为什么是“上北下南、左西右东”？东的对面是什么方向？',
    stats=[('a', '当前方向', '东'), ('b', '相对方向', '西'), ('c', '顺时针下一个', '南'), ('d', '生活应用', '—')],
    controls=[('buttons', 'dir', '选择方向', [('n', '北'), ('ne', '东北'), ('e', '东'), ('se', '东南'), ('s', '南'), ('sw', '西南'), ('w', '西'), ('nw', '西北')], 'e', 'grid-column:1/-1')],
    script=r'''
const D = {n:{n:'北', opp:'南', nxt:'东', tip:'地图上方；指南针红色指针指向北'}, ne:{n:'东北', opp:'西南', nxt:'东', tip:'东和北之间'},
  e:{n:'东', opp:'西', nxt:'南', tip:'地图右方；太阳从东方升起'}, se:{n:'东南', opp:'西北', nxt:'南', tip:'东和南之间'},
  s:{n:'南', opp:'北', nxt:'西', tip:'地图下方；中午太阳在南方'}, sw:{n:'西南', opp:'东北', nxt:'西', tip:'西和南之间'},
  w:{n:'西', opp:'东', nxt:'北', tip:'地图左方；太阳从西方落下'}, nw:{n:'西北', opp:'东南', nxt:'北', tip:'西和北之间'}};
const ANG = {n:-90, ne:-45, e:0, se:45, s:90, sw:135, w:180, nw:-135};
function draw(){
  const W = clearBg();
  const d = D[S.dir];
  setStat('a', d.n, C.blue); setStat('b', d.opp, C.ink2); setStat('c', d.nxt, C.teal); setStat('d', d.tip);
  const cx = Math.min(W * 0.34, 250), cy = 176, r = 118;
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = C.border; ctx.lineWidth = 1;
  seg(cx - r, cy, cx + r, cy, C.border, 1); seg(cx, cy - r, cx, cy + r, C.border, 1);
  Object.keys(ANG).forEach(k => {
    const a = ANG[k] * Math.PI / 180, on = k === S.dir;
    const x = cx + Math.cos(a) * (r - 30), y = cy + Math.sin(a) * (r - 30);
    if(on){ dot(cx + Math.cos(a) * (r - 30), cy + Math.sin(a) * (r - 30), 20, C.blueL); }
    T(D[k].n, x, y, on ? 15 : 12, on ? C.blueD : C.ink2, 'center', on);
  });
  // 指针
  const a = ANG[S.dir] * Math.PI / 180;
  arrow(ctx, cx, cy, cx + Math.cos(a) * (r - 58), cy + Math.sin(a) * (r - 58), C.red, 3.5, 10);
  dot(cx, cy, 5, C.ink);
  // 右侧
  const rx = Math.max(W * 0.6, 390);
  if(W - rx > 150){
    T('地图上的方向', rx, 84, 13, C.ink, 'left', true);
    T('上北　下南', rx, 116, 13, C.ink2);
    T('左西　右东', rx, 140, 13, C.ink2);
    T('当前：' + d.n, rx, 180, 15, C.blueD, 'left', true);
    T('相对：' + d.opp + '（相反方向）', rx, 210, 12.5, C.ink2);
    T('顺时针下一个：' + d.nxt, rx, 234, 12.5, C.teal);
    T('八个方向：北 → 东北 → 东 → 东南', rx, 270, 11.5, C.ink3);
    T('→ 南 → 西南 → 西 → 西北 → 北', rx, 290, 11.5, C.ink3);
  }
  $('fb').textContent = d.n + '的相对方向是' + d.opp + '，顺时针下一个方向是' + d.nxt + '。';
}
''',
    explain=dict(
        principle='地图上通常按“上北下南、左西右东”确定方向，东和北之间是东北，东和南之间是东南，依此类推共八个方向。东与西相对，南与北相对，东北与西南相对，东南与西北相对。',
        howto='点选八个方向，看罗盘上箭头指向、高亮的方向以及右侧的相对方向、顺时针下一个方向。',
        conclusion='八个方向按顺时针顺序为：北、东北、东、东南、南、西南、西、西北；判断相对方向就是找相反的方向。',
        pitfall='地图上“上北下南、左西右东”，不要与面对地图时自己的左右混淆；东北是“东和北之间”，不是“东偏北 45°”以外的任意方向（通常指正中间）；描述路线时要说清方向和距离。',
    ),
))

# ───────── 三下 第二单元 除数是一位数的除法 ─────────
TOOLS.append(ptool(
    path='数学/小学/除数是一位数的除法实验室.html', title='除数是一位数的除法实验室', topic='除数是一位数的除法', difficulty='中', priority='A', cognitive='分析',
    desc='拖动两位数和一位数除数，看竖式笔算的每一步：商、余数和验算',
    sub='72 ÷ 6 时，十位的 7 除以 6 商几写在哪一位？余下的 1 怎么办？',
    stats=[('a', '算式', '72 ÷ 6 = 12'), ('b', '商', '12'), ('c', '余数', '0'), ('d', '验算', '6 × 12 = 72 ✓')],
    controls=[('range', 'a', '被除数（两位数）', 10, 99, 1, 72), ('range', 'b', '除数（一位数）', 2, 9, 1, 6)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, q = Math.floor(a / b), r = a % b;
  const t = Math.floor(a / 10), o = a % 10, qt = Math.floor(t / b), qo = Math.floor((t % b * 10 + o) / b);
  setStat('a', a + ' ÷ ' + b + ' = ' + q + (r ? ' …… ' + r : ''), C.blue);
  setStat('b', q + '', C.blueD); setStat('c', r + '', r ? C.amber : C.ink2);
  setStat('d', b + ' × ' + q + (r ? ' + ' + r : '') + ' = ' + a + ' ✓', C.teal);
  // 竖式
  const x0 = 120, y0 = 100, cw = 52;
  T('' + b, x0 - 44, y0 + 26, 20, C.ink, 'center', true);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(x0 - 28, y0 + 10); ctx.lineTo(x0 - 28, y0 + 46); ctx.lineTo(x0 + 3 * cw, y0 + 46); ctx.stroke();
  T('' + a, x0 + 26, y0 + 26, 20, C.ink, 'center', true);
  // 商
  const qs = '' + q;
  for(let i = 0; i < qs.length; i++) T(qs[i], x0 + 26 + i * cw, y0 - 6, 20, C.teal, 'center', true);
  // 第一步
  T('' + (qt * b), x0 + 26, y0 + 66, 18, C.ink2, 'center');
  seg(x0, y0 + 80, x0 + cw + 8, y0 + 80, C.ink3, 1.4);
  T('' + (t % b * 10 + o), x0 + 26 + cw, y0 + 96, 18, C.ink2, 'center');
  T('' + (qo * b), x0 + 26 + cw, y0 + 128, 18, C.ink2, 'center');
  seg(x0 + cw - 4, y0 + 142, x0 + 2 * cw + 8, y0 + 142, C.ink3, 1.4);
  T('' + r, x0 + 26 + cw, y0 + 160, 18, C.amber, 'center', true);
  // 右侧步骤
  const rx = Math.max(x0 + 2 * cw + 70, W * 0.52);
  if(W - rx > 160){
    T('笔算步骤', rx, 96, 13, C.ink, 'left', true);
    T('1. 先除十位：' + t + ' ÷ ' + b + ' 商 ' + qt + '，写在十位上；', rx, 128, 11.5, C.ink2);
    T('2. ' + qt + ' × ' + b + ' = ' + (qt * b) + '，' + t + ' − ' + (qt * b) + ' = ' + (t - qt * b) + '；', rx, 152, 11.5, C.ink2);
    T('3. 落下个位 ' + o + '，得 ' + (t % b * 10 + o) + '；', rx, 176, 11.5, C.ink2);
    T('4. ' + (t % b * 10 + o) + ' ÷ ' + b + ' 商 ' + qo + '，写在个位上；', rx, 200, 11.5, C.ink2);
    T('5. 余数 ' + r + (r < b ? '（余数必须比除数小）' : ''), rx, 224, 11.5, C.amber);
    T('验算：商 × 除数 + 余数 = 被除数', rx, 260, 11.5, C.ink3);
  }
  $('fb').textContent = a + ' ÷ ' + b + ' = ' + q + (r ? ' 余 ' + r : '') + '；验算：' + b + ' × ' + q + (r ? ' + ' + r : '') + ' = ' + a + '。';
}
''',
    explain=dict(
        principle='除数是一位数的除法笔算：从被除数的最高位除起，除到哪一位，商就写在那一位的上面；每次除得的余数必须比除数小；求出商的最高位后，如果被除数的哪一位不够商 1，就在那一位上商 0。验算：商 × 除数 + 余数 = 被除数。',
        howto='拖动被除数和除数滑杆，看竖式中每一位的商、余数的位置与右侧的分步说明，并用验算检查。',
        conclusion='笔算除法从高位除起，商写在对应数位上；余数一定小于除数；可以用“商×除数+余数=被除数”验算。',
        pitfall='商要写在被除的那一位上面，不能都写在个位上；余数必须比除数小，余数大了说明商小了；被除数中间或末尾哪一位不够商 1 时要商 0 占位；验算时不要忘记加余数。',
    ),
))

# ───────── 三下 第三单元 复式统计表 ─────────
TOOLS.append(ptool(
    path='数学/小学/复式统计表实验室.html', title='复式统计表实验室', topic='复式统计表', difficulty='易', priority='B', cognitive='归纳',
    desc='把两个班男、女生最喜欢的运动数据合并成一张复式统计表，看合计与对比',
    sub='复式统计表和两张单式统计表相比，有什么好处？',
    stats=[('a', '当前项目', '跳绳'), ('b', '男生合计', '14 人'), ('c', '女生合计', '12 人'), ('d', '总人数', '26 人')],
    controls=[('range', 'item', '高亮项目', 0, 3, 1, 0)],
    script=r'''
const ITEMS = ['跳绳', '篮球', '足球', '乒乓球'];
const B1 = [8, 6, 4, 5], G1 = [10, 3, 3, 2], B2 = [6, 8, 5, 4], G2 = [2, 4, 6, 3];
function draw(){
  const W = clearBg();
  const k = S.item;
  const bt = B1[k] + B2[k], gt = G1[k] + G2[k], rowT = bt + gt;
  const totalB = B1.reduce((s, v) => s + v, 0) + B2.reduce((s, v) => s + v, 0);
  const totalG = G1.reduce((s, v) => s + v, 0) + G2.reduce((s, v) => s + v, 0);
  setStat('a', ITEMS[k], C.blue); setStat('b', bt + ' 人', C.blue); setStat('c', gt + ' 人', C.teal); setStat('d', rowT + ' 人（' + ITEMS[k] + '）', C.blueD);
  T('三（1）班、三（2）班同学最喜欢的运动（复式统计表）', 28, 28, 13, C.blueD, 'left', true);
  const x0 = 40, y0 = 56, cw = Math.min((W - 80) / 5, 130), ch = 40;
  const heads = ['班级', '性别', '跳绳', '篮球', '足球', '乒乓球', '合计'];
  const cols = 7, cw2 = Math.min((W - 80) / 7, 120);
  heads.forEach((h, i) => {
    box(x0 + i * cw2, y0, cw2, ch, '#f2f0ea', C.ink2, 0);
    T(h, x0 + i * cw2 + cw2 / 2, y0 + ch / 2, 12, C.ink, 'center', true);
  });
  const rows = [
    ['三（1）班', '男生', ...B1, B1.reduce((s, v) => s + v, 0)],
    ['', '女生', ...G1, G1.reduce((s, v) => s + v, 0)],
    ['三（2）班', '男生', ...B2, B2.reduce((s, v) => s + v, 0)],
    ['', '女生', ...G2, G2.reduce((s, v) => s + v, 0)],
    ['合计', '男生', ...B1.map((v, i) => v + B2[i]), totalB],
    ['', '女生', ...G1.map((v, i) => v + G2[i]), totalG]
  ];
  rows.forEach((row, r) => {
    const y = y0 + (r + 1) * ch;
    row.forEach((v, c) => {
      const hi = (c === k + 2) && r < 4;
      box(x0 + c * cw2, y, cw2, ch, hi ? C.blueL : (r >= 4 ? C.tealL : '#fff'), hi ? C.blue : C.border, 0);
      T('' + v, x0 + c * cw2 + cw2 / 2, y + ch / 2, 12, hi ? C.blueD : (r >= 4 ? C.teal : C.ink), 'center', hi);
    });
  });
  T('合计行 = 两个班相加；复式统计表能同时反映多个组的数据，便于对比。', 28, H - 22, 11.5, C.ink2);
  $('fb').textContent = ITEMS[k] + '：男生共 ' + bt + ' 人，女生共 ' + gt + ' 人，合计 ' + rowT + ' 人；全部项目男生 ' + totalB + ' 人、女生 ' + totalG + ' 人。';
}
''',
    explain=dict(
        principle='复式统计表是把几个单式统计表合并成一张表，能同时反映多个组的数据。表中一般有表头（项目、班级、性别）、数据行和合计行；合计 = 各部分相加，总人数 = 男生合计 + 女生合计。',
        howto='拖动滑杆高亮不同运动项目，看对应列在各班、各性别的人数与合计行，比较男生、女生喜欢哪项运动的人多。',
        conclusion='复式统计表便于比较不同组的数据，信息集中、便于发现规律；合计行与总计可以帮助检查数据。',
        pitfall='填写合计时不要漏加某一组；表头要写清“班级、性别、项目”三个维度，否则数据含义不明；读表时先看表头确定每一行、每一列表示什么。',
    ),
))

# ───────── 三下 第四单元 两位数乘两位数 ─────────
TOOLS.append(ptool(
    path='数学/小学/两位数乘两位数实验室.html', title='两位数乘两位数实验室', topic='两位数乘两位数', difficulty='中', priority='A', cognitive='分析',
    desc='拖动两个两位数，看竖式中先乘个位、再乘十位的两步计算',
    sub='34 × 26 的竖式里，第二行 68 表示什么？为什么要错一位写？',
    stats=[('a', '算式', '34 × 26 = 884'), ('b', '第一步', '34 × 6 = 204'), ('c', '第二步', '34 × 20 = 680'), ('d', '结果', '884')],
    controls=[('range', 'a', '两位数 a', 11, 99, 1, 34), ('range', 'b', '两位数 b', 11, 99, 1, 26)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, res = a * b;
  const bo = b % 10, bt = Math.floor(b / 10) * 10;
  setStat('a', a + ' × ' + b + ' = ' + res, C.blue);
  setStat('b', a + ' × ' + bo + ' = ' + (a * bo), C.teal);
  setStat('c', a + ' × ' + bt + ' = ' + (a * bt), C.amber); setStat('d', res + '', C.blueD);
  // 竖式
  const x0 = 120, cw = 50, y1 = 84, y2 = 130, y3 = 176, y4 = 222;
  const sa = '' + a, sb = '' + b;
  for(let i = 0; i < 2; i++) T(sa[i], x0 + i * cw, y1, 21, C.ink, 'center', true);
  T('×', x0 - 46, y2, 21, C.ink2, 'center', true);
  for(let i = 0; i < 2; i++) T(sb[i], x0 + i * cw, y2, 21, C.ink, 'center', true);
  seg(x0 - 40, y2 + 24, x0 + 2 * cw + 30, y2 + 24, C.ink2, 2);
  // 第一步
  const p1 = '' + (a * bo), p2 = '' + (a * bt);
  for(let i = 0; i < p1.length; i++) T(p1[i], x0 + cw + (2 - p1.length + i) * cw, y3, 19, C.teal, 'center', true);
  for(let i = 0; i < p2.length; i++) T(p2[i], x0 + cw + (2 - p2.length + i) * cw, y4, 19, C.amber, 'center', true);
  T('← ' + a + ' × ' + bo, x0 + 2 * cw + 46, y3, 11.5, C.teal, 'left');
  T('← ' + a + ' × ' + bt, x0 + 2 * cw + 46, y4, 11.5, C.amber, 'left');
  seg(x0 - 40, y4 + 22, x0 + 3 * cw + 30, y4 + 22, C.ink2, 2);
  const sr = '' + res;
  for(let i = 0; i < sr.length; i++) T(sr[i], x0 + cw + (3 - sr.length + i) * cw, y4 + 44, 20, C.blueD, 'center', true);
  // 右侧说明
  const rx = Math.max(x0 + 3 * cw + 110, W * 0.56);
  if(W - rx > 130){
    T('笔算要点', rx, 90, 13, C.ink, 'left', true);
    T('① 先用第二个乘数个位上的 ' + bo, rx, 122, 11.5, C.ink2);
    T('　 去乘 ' + a + '，得 ' + (a * bo) + '；', rx, 144, 11.5, C.ink2);
    T('② 再用十位上的 ' + Math.floor(b / 10) + ' 去乘 ' + a + '，', rx, 168, 11.5, C.ink2);
    T('　 得 ' + p2 + '，末位与十位对齐；', rx, 190, 11.5, C.ink2);
    T('③ 把两次的积相加得 ' + res + '。', rx, 214, 11.5, C.ink2);
    T('注意：第二步的积表示多少个十。', rx, 250, 11.5, C.amber);
  }
  $('fb').textContent = a + ' × ' + b + ' = ' + (a * bo) + ' + ' + (a * bt) + ' = ' + res + '。';
}
''',
    explain=dict(
        principle='两位数乘两位数的笔算：先用第二个乘数个位上的数去乘第一个乘数，积的末位与个位对齐；再用十位上的数去乘第一个乘数，积的末位与十位对齐；最后把两次的积相加。',
        howto='拖动两个两位数滑杆，看竖式中第一行、第二行积的对位与右侧的笔算要点。',
        conclusion='两位数乘两位数 = 两位数 × 个位数 + 两位数 × 整十数；第二行积的末位要与十位对齐（因为表示几个十）。',
        pitfall='第二步乘得的积不要与个位对齐，要与十位对齐；乘十位上的数时不要忘记它是几十；最后相加时注意进位；估算可以用来检查结果是否合理。',
    ),
))

# ───────── 三下 第六单元 年、月、日 ─────────
TOOLS.append(ptool(
    path='数学/小学/年月日实验室.html', title='年月日实验室', topic='年、月、日', difficulty='易', priority='B', cognitive='归纳',
    desc='选择年份和月份，看平年闰年的判断、该月天数和月历',
    sub='为什么有的年份 2 月有 29 天？怎样判断平年和闰年？',
    stats=[('a', '年份', '2024 年'), ('b', '平年 / 闰年', '闰年'), ('c', '该月天数', '2 月 29 天'), ('d', '全年天数', '366 天')],
    controls=[('range', 'y', '年份', 1900, 2100, 1, 2024), ('range', 'm', '月份', 1, 12, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const y = S.y, m = S.m, leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
  const days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
  setStat('a', y + ' 年', C.blue); setStat('b', leap ? '闰年（全年 366 天）' : '平年（全年 365 天）', leap ? C.teal : C.ink2);
  setStat('c', m + ' 月 ' + days + ' 天', C.blueD); setStat('d', (leap ? '366' : '365') + ' 天；' + m + ' 月有 ' + days + ' 天');
  T(y + ' 年 ' + m + ' 月', 28, 28, 16, C.blueD, 'left', true);
  const first = new Date(y, m - 1, 1).getDay();
  const x0 = 50, y0 = 78, cw = Math.min((W - 100) / 7, 58), ch = 38;
  const wd = ['日', '一', '二', '三', '四', '五', '六'];
  wd.forEach((w, i) => T(w, x0 + i * cw + cw / 2, y0 - 18, 11.5, i === 0 || i === 6 ? C.red : C.ink2, 'center', true));
  for(let i = 0; i < 42; i++){
    const d = i - first + 1;
    const x = x0 + (i % 7) * cw, yy = y0 + Math.floor(i / 7) * ch;
    if(d >= 1 && d <= days){
      box(x + 2, yy + 2, cw - 4, ch - 4, '#fff', C.border, 5);
      T(d + '', x + cw / 2, yy + ch / 2, 12, (i % 7 === 0 || i % 7 === 6) ? C.red : C.ink, 'center');
    }
  }
  const rx = Math.max(x0 + 7 * cw + 30, W * 0.62);
  if(W - rx > 140){
    T('大月（31 天）：1、3、5、7、8、10、12 月', rx, 90, 11.5, C.ink2);
    T('小月（30 天）：4、6、9、11 月', rx, 114, 11.5, C.ink2);
    T('2 月：平年 28 天，闰年 29 天', rx, 138, 11.5, C.ink2);
    T('闰年判断：公历年份是 4 的倍数', rx, 178, 11.5, C.teal);
    T('一般是闰年；整百年份要是 400 的倍数。', rx, 200, 11.5, C.teal);
    T(y + ' 年：' + (leap ? '是闰年' : '是平年'), rx, 236, 13, leap ? C.teal : C.amber, 'left', true);
  }
  $('fb').textContent = y + ' 年是' + (leap ? '闰年（366 天）' : '平年（365 天）') + '，' + m + ' 月有 ' + days + ' 天。';
}
''',
    explain=dict(
        principle='一年有 12 个月，其中 1、3、5、7、8、10、12 月是大月（31 天），4、6、9、11 月是小月（30 天），2 月平年 28 天、闰年 29 天。平年全年 365 天，闰年全年 366 天。公历年份是 4 的倍数的一般是闰年；整百年份必须是 400 的倍数才是闰年。',
        howto='拖动年份、月份滑杆，看月历上该月的天数和排列，读上方平年/闰年与全年天数的判断。',
        conclusion='一三五七八十腊，三十一天永不差；四六九冬三十天；平年二月二十八，闰年二月二十九。',
        pitfall='2 月只有平年 28 天、闰年 29 天，不是固定 28 天；整百年份（如 1900 年）要能被 400 整除才是闰年；一年有 4 个季度，每个季度 3 个月，不是“每季 90 天”；1 天 = 24 时。',
    ),
))

# ───────── 三下 第七单元 小数的初步认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/小数的初步认识实验室.html', title='小数的初步认识实验室', topic='小数的初步认识', difficulty='易', priority='B', cognitive='表征',
    desc='拖动两位小数，看它表示多少元多少角多少分，以及在米尺上的位置',
    sub='0.36 元是几角几分？0.36 米又是多少分米多少厘米？',
    stats=[('a', '小数', '0.36'), ('b', '读作', '零点三六'), ('c', '元 / 角 / 分', '0 元 3 角 6 分'), ('d', '米 / 分米 / 厘米', '0 米 3 分米 6 厘米')],
    controls=[('range', 'n', '百分位数字（0.01 的个数）', 1, 99, 1, 36)],
    script=r'''
const CN = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
function draw(){
  const W = clearBg();
  const n = S.n, s = (n / 100).toFixed(2), t = Math.floor(n / 10), o = n % 10;
  setStat('a', s, C.blue); setStat('b', '零点' + CN[t] + CN[o], C.ink2);
  setStat('c', '0 元 ' + t + ' 角 ' + o + ' 分', C.blueD); setStat('d', '0 米 ' + t + ' 分米 ' + o + ' 厘米', C.teal);
  T('小数 ' + s + ' = ' + t + '/10 + ' + o + '/100 = ' + t + ' 个 0.1 和 ' + o + ' 个 0.01', 28, 30, 13, C.blueD, 'left', true);
  // 米尺（1 米 = 10 分米 = 100 厘米）
  const x0 = 50, x1 = W - 50, y0 = 110;
  box(x0 - 10, y0 - 20, x1 - x0 + 20, 58, '#f6f4ef', C.ink2, 6);
  for(let i = 0; i <= 100; i++){
    const x = x0 + (x1 - x0) * i / 100;
    seg(x, y0, x, y0 + (i % 10 === 0 ? 22 : i % 5 === 0 ? 14 : 8), C.ink2, i % 10 === 0 ? 1.6 : 1);
  }
  for(let i = 0; i <= 10; i++) T(i + ' 分米', x0 + (x1 - x0) * i / 10, y0 + 38, 10, C.ink2, 'center');
  const px = x0 + (x1 - x0) * n / 100;
  seg(px, y0 - 14, px, y0 + 26, C.red, 2.4); dot(px, y0 - 14, 5, C.red);
  T(s + ' 米', px, y0 - 32, 12, C.red, 'center', true);
  // 方格图：100 格中的 n 格
  const gx = 50, gy = 200, cell = Math.min((W - 100) / 20, 14);
  for(let i = 0; i < 100; i++){
    const cx = gx + (i % 20) * cell, cy = gy + Math.floor(i / 20) * cell;
    ctx.fillStyle = i < n ? C.blue : '#fff'; ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.fillRect(cx, cy, cell, cell); ctx.strokeRect(cx, cy, cell, cell);
  }
  T('把 1 平均分成 100 份，涂色 ' + n + ' 份，就是 ' + s, gx + 20 * cell + 24, gy + 26, 12, C.ink2);
  T('1 角 = 0.1 元，1 分 = 0.01 元；1 分米 = 0.1 米，1 厘米 = 0.01 米。', 28, H - 20, 11.5, C.ink3);
  $('fb').textContent = s + ' 读作零点' + CN[t] + CN[o] + '；= ' + t + ' 角 ' + o + ' 分 = ' + t + ' 分米 ' + o + ' 厘米。';
}
''',
    explain=dict(
        principle='把 1 平均分成 10 份，每份是 0.1；平均分成 100 份，每份是 0.01。小数由整数部分、小数点和小数部分组成，小数点左边是整数部分，右边第一位是十分位、第二位是百分位。1 角 = 0.1 元，1 分 = 0.01 元；1 分米 = 0.1 米，1 厘米 = 0.01 米。',
        howto='拖动滑杆，看米尺上红点位置与 100 格中涂色的格数，读小数、读法和元角分、米分米厘米的对应。',
        conclusion='两位小数表示几个 0.1 和几个 0.01；小数点后第一位是十分位、第二位是百分位；元角分、米分米厘米之间的进率都是 10 或 100。',
        pitfall='0.36 的 3 在十分位表示 3 个 0.1，不是 3；读小数时小数点读作“点”，小数部分按数字顺序读，如 0.36 读作“零点三六”，不读“零点三十六”；小数末尾添 0 大小不变，但计数单位变了。',
    ),
))

# ───────── 三下 第八单元 数学广角——搭配（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/搭配与组合实验室.html', title='搭配与组合实验室', topic='数学广角——搭配（二）', difficulty='中', priority='B', cognitive='归纳',
    desc='看服装搭配、数字组数与握手问题，用连线或乘法算出所有搭配方法',
    sub='2 件上衣配 3 件下装，一共有多少种不同的穿法？',
    stats=[('a', '问题', '服装搭配'), ('b', '第一类', '2 件上衣'), ('c', '第二类', '3 件下装'), ('d', '总数', '2 × 3 = 6 种')],
    controls=[('buttons', 'mode', '搭配问题', [('cloth', '服装搭配'), ('num', '数字组数'), ('hand', '握手问题')], 'cloth', 'grid-column:1/-1')],
    script=r'''
function draw(){
  const W = clearBg();
  const m = S.mode;
  if(m === 'cloth'){
    const tops = ['上衣 A', '上衣 B'], bots = ['下装 1', '下装 2', '下装 3'];
    setStat('a', '服装搭配', C.blue); setStat('b', '2 件上衣', C.ink2); setStat('c', '3 件下装', C.teal);
    setStat('d', '2 × 3 = 6 种', C.blueD);
    const x1 = Math.min(W * 0.22, 160), x2 = Math.min(W * 0.6, 430);
    tops.forEach((t, i) => { const y = 80 + i * 100; box(x1, y, 90, 46, C.blueL, C.blue, 8); T(t, x1 + 45, y + 23, 12.5, C.blueD, 'center', true); });
    bots.forEach((b, j) => { const y = 62 + j * 72; box(x2, y, 90, 46, C.tealL, C.teal, 8); T(b, x2 + 45, y + 23, 12.5, C.teal, 'center', true); });
    tops.forEach((t, i) => bots.forEach((b, j) => seg(x1 + 90, 103 + i * 100, x2, 85 + j * 72, C.ink3, 1.3)));
    T('每件上衣都可以配 3 件下装：2 × 3 = 6 种', 28, H - 24, 12, C.ink2);
    $('fb').textContent = '2 件上衣、3 件下装，每件上衣有 3 种配法，共 2 × 3 = 6 种。';
  } else if(m === 'num'){
    const D = [1, 2, 3], nums = [];
    D.forEach(a => D.forEach(b => { if(a !== b) nums.push('' + a + b); }));
    setStat('a', '数字组数', C.blue); setStat('b', '十位 3 种选法', C.ink2); setStat('c', '个位 2 种选法', C.teal);
    setStat('d', '3 × 2 = 6 个', C.blueD);
    T('用 1、2、3 组成没有重复数字的两位数', 28, 32, 13, C.blueD, 'left', true);
    D.forEach((a, i) => {
      box(70, 80 + i * 70, 60, 40, C.blueL, C.blue, 8); T(a + '', 100, 100 + i * 70, 16, C.blueD, 'center', true);
      let k = 0;
      D.forEach(b => { if(b === a) return; const y = 70 + (i * 2 + k) * 46; seg(130, 100 + i * 70, 200, y + 20, C.ink3, 1.3); box(200, y, 60, 40, C.tealL, C.teal, 8); T(b + '', 230, y + 20, 16, C.teal, 'center', true); T('→ ' + a + b, 276, y + 20, 12.5, C.blueD, 'left', true); k++; });
    });
    T('固定十位，依次换个位：' + nums.join('、') + '，共 6 个。', 28, H - 24, 12, C.ink2);
    $('fb').textContent = '用 1、2、3 组成没有重复数字的两位数共 3 × 2 = 6 个：' + nums.join('、') + '。';
  } else {
    const N = ['甲', '乙', '丙', '丁'];
    setStat('a', '握手问题', C.blue); setStat('b', '4 个人', C.ink2); setStat('c', '每两人握一次', C.teal);
    setStat('d', '3 + 2 + 1 = 6 次', C.blueD);
    const cx = Math.min(W * 0.34, 240), cy = 170, r = 105;
    const pts = N.map((_, i) => [cx + Math.cos(-Math.PI / 2 + i * Math.PI / 2) * r, cy + Math.sin(-Math.PI / 2 + i * Math.PI / 2) * r]);
    for(let i = 0; i < 4; i++) for(let j = i + 1; j < 4; j++) seg(pts[i][0], pts[i][1], pts[j][0], pts[j][1], C.ink3, 1.5);
    pts.forEach((p, i) => { dot(p[0], p[1], 24, C.blueL); ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(p[0], p[1], 24, 0, Math.PI * 2); ctx.stroke(); T(N[i], p[0], p[1], 14, C.blueD, 'center', true); });
    T('甲要和其他 3 人各握一次（3 次）', 28, 60, 12, C.ink2);
    T('乙还要和丙、丁握（2 次）；丙再和丁握（1 次）', 28, 86, 12, C.ink2);
    T('一共 3 + 2 + 1 = 6 次', 28, 112, 12, C.blueD, 'left', true);
    T('握手、比赛等“不分顺序”的搭配，每两人之间只算一次。', 28, H - 24, 12, C.ink3);
    $('fb').textContent = '4 个人每两人握一次手，一共 3 + 2 + 1 = 6 次。';
  }
}
''',
    explain=dict(
        principle='搭配问题：如果第一类有 m 种选择，第二类有 n 种选择，那么一共有 m×n 种不同的搭配（乘法原理）。排列（如组两位数）要注意顺序，十位与个位交换是不同的数；组合（如握手）不分顺序，每两人之间只算一次。',
        howto='切换「服装搭配 / 数字组数 / 握手问题」，看连线图与算式，数一数一共有多少种。',
        conclusion='两类事物搭配用乘法；有顺序的排列用 n×(n−1)；不分顺序的组合（握手）用 3+2+1 或 总数÷2。',
        pitfall='搭配要有序思考，先固定一类再去配另一类，避免重复或遗漏；组两位数时十位不能为 0；握手问题中“甲和乙握手”与“乙和甲握手”是同一次，不能重复计数。',
    ),
))

# ───────── 四上 第一单元 大数的认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/大数的认识实验室.html', title='大数的认识实验室', topic='大数的认识', difficulty='中', priority='A', cognitive='表征',
    desc='选择数字和数位，看它在数位顺序表上的位置、读法以及改写成“万”“亿”作单位',
    sub='300000 怎么读？改写成用“万”作单位是多少？',
    stats=[('a', '数', '300000'), ('b', '读作', '三十万'), ('c', '最高位', '十万位'), ('d', '改写', '30 万')],
    controls=[('range', 'd', '数字（1~9）', 1, 9, 1, 3), ('range', 'p', '后面 0 的个数（数位）', 0, 8, 1, 5)],
    script=r'''
const PLACE = ['个位', '十位', '百位', '千位', '万位', '十万位', '百万位', '千万位', '亿位'];
const READ = ['', '十', '百', '千', '万', '十万', '百万', '千万', '亿'];
const CN = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
function draw(){
  const W = clearBg();
  const d = S.d, p = S.p, num = d * Math.pow(10, p);
  let read;
  if(p === 0) read = CN[d];
  else if(d === 1 && (p === 1 || p === 5)) read = READ[p];
  else read = CN[d] + READ[p];
  let rewrite = num + '';
  if(p >= 8) rewrite = (num / 1e8) + ' 亿';
  else if(p >= 4) rewrite = (num / 1e4) + ' 万';
  setStat('a', num.toLocaleString('en-US'), C.blue); setStat('b', read, C.blueD);
  setStat('c', PLACE[p], C.teal); setStat('d', p >= 4 ? rewrite : '不够一万，不能改写成“万”');
  // 数位顺序表
  const cols = 9, cw = Math.min((W - 60) / cols, 76), x0 = (W - cols * cw) / 2, y0 = 80, ch = 40;
  for(let i = 0; i < cols; i++){
    const x = x0 + i * cw, digit = (8 - i === p) ? d : (8 - i < p ? 0 : '');
    box(x, y0, cw, ch, i === 8 - p ? C.blueL : '#f6f4ef', i === 8 - p ? C.blue : C.border, 0);
    T(PLACE[8 - i], x + cw / 2, y0 - 16, 10.5, C.ink2, 'center');
    T(digit === '' ? '' : '' + digit, x + cw / 2, y0 + ch / 2, 18, i === 8 - p ? C.blueD : C.ink, 'center', true);
  }
  // 分级线
  seg(x0 + 4 * cw, y0 - 4, x0 + 4 * cw, y0 + ch + 4, C.red, 1.6);
  seg(x0 + 8 * cw, y0 - 4, x0 + 8 * cw, y0 + ch + 4, C.red, 1.6);
  T('← 个级', x0 + 2 * cw, y0 + ch + 20, 11, C.ink3, 'center');
  T('万级 →', x0 + 6 * cw, y0 + ch + 20, 11, C.ink3, 'center');
  T('亿级', x0 + 8.4 * cw, y0 + ch + 20, 11, C.ink3, 'center');
  // 下方读数与改写
  T('读作：' + read, 40, 196, 16, C.blueD, 'left', true);
  T('改写：' + (p >= 4 ? num + ' = ' + rewrite : '不足 1 万，不需要改写'), 40, 230, 13, C.ink2);
  T('从右边起每四位一级：个级（个、十、百、千）、万级、亿级。', 40, 268, 11.5, C.ink3);
  $('fb').textContent = num.toLocaleString('en-US') + ' 读作' + read + '，最高位是' + PLACE[p] + (p >= 4 ? '，改写成 ' + rewrite : '') + '。';
}
''',
    explain=dict(
        principle='数位顺序表：从右边起，第一位是个位、第二位是十位……第九位是亿位。按照我国的计数习惯，从右边起每四个数位是一级：个级（个、十、百、千）、万级（万、十万、百万、千万）、亿级（亿……）。读大数时先分级，从最高级读起；改写成用“万”或“亿”作单位的数，去掉末尾 4 个或 8 个 0，添上“万”或“亿”。',
        howto='拖动数字和 0 的个数滑杆，看数位顺序表上数字所在的位置、读法和改写结果。',
        conclusion='同一个数字所在的数位不同，表示的大小也不同；读数分级、写数从高位到低位；整万、整亿的数可以改写成用“万”“亿”作单位的数。',
        pitfall='读数时每级末尾的 0 不读，中间有一个 0 或连续几个 0 都只读一个“零”；改写用“万”“亿”作单位时去掉 4 个或 8 个 0，不能多去或少去；比较两个大数的大小时，先看位数，位数多的数大。',
    ),
))

# ───────── 四上 第二单元 公顷和平方千米 ─────────
TOOLS.append(ptool(
    path='数学/小学/公顷和平方千米实验室.html', title='公顷和平方千米实验室', topic='公顷和平方千米', difficulty='易', priority='B', cognitive='表征',
    desc='选择面积数值和单位，看它相当于多少公顷、多少平方米，感受 1 公顷、1 平方千米有多大',
    sub='1 公顷等于多少平方米？1 平方千米等于多少公顷？',
    stats=[('a', '面积', '25 公顷'), ('b', '换算成平方米', '250000 平方米'), ('c', '换算成平方千米', '0.25 平方千米'), ('d', '边长', '500 米 × 500 米')],
    controls=[('buttons', 'unit', '单位', [('ha', '公顷'), ('km2', '平方千米'), ('m2', '平方米')], 'ha', 'grid-column:1/-1'),
              ('range', 'n', '数值', 1, 100, 1, 25)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, u = S.unit;
  const m2 = u === 'ha' ? n * 10000 : u === 'km2' ? n * 1000000 : n;
  const ha = m2 / 10000, km2 = m2 / 1000000;
  const side = Math.sqrt(m2);
  setStat('a', u === 'ha' ? n + ' 公顷' : u === 'km2' ? n + ' 平方千米' : n + ' 平方米', C.blue);
  setStat('b', m2.toLocaleString('en-US') + ' 平方米', C.ink2);
  setStat('c', ha.toLocaleString('en-US', { maximumFractionDigits: 2 }) + ' 公顷 / ' + (+km2.toFixed(4)) + ' 平方千米', C.teal);
  setStat('d', '边长约 ' + (side >= 1000 ? (side / 1000).toFixed(2) + ' 千米' : side.toFixed(1) + ' 米') + ' 的正方形');
  T('面积单位换算', 28, 30, 14, C.blueD, 'left', true);
  // 阶梯
  const bx = 50, bw = Math.min(W - 100, 520), y0 = 78;
  const rows = [['平方千米（km²）', km2, C.blue], ['公顷（ha）', ha, C.teal], ['平方米（m²）', m2, C.amber]];
  rows.forEach((r, i) => {
    const y = y0 + i * 46;
    box(bx, y, bw, 34, '#f6f4ef', C.border, 6);
    T(r[0], bx + 14, y + 17, 12, C.ink2, 'left');
    T(r[1].toLocaleString('en-US', { maximumFractionDigits: 4 }) + ' ' + r[0].split('（')[0], bx + bw - 14, y + 17, 13, r[2], 'right', true);
    if(i < 2) T('× 100', bx + bw / 2, y + 42, 10.5, C.ink3, 'center');
  });
  // 正方形示意
  const sx = 60, sy = 236, sidePx = Math.min(120, 40 + Math.sqrt(n) * 6);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.fillStyle = 'rgba(42,92,143,.10)';
  ctx.fillRect(sx, sy, sidePx, sidePx); ctx.strokeRect(sx, sy, sidePx, sidePx);
  T('1 公顷 = 边长 100 米的正方形面积', sx + sidePx + 20, sy + 20, 12, C.ink2);
  T('1 平方千米 = 边长 1000 米的正方形面积', sx + sidePx + 20, sy + 46, 12, C.ink2);
  T('1 平方千米 = 100 公顷 = 1000000 平方米', sx + sidePx + 20, sy + 78, 12, C.teal, 'left', true);
  T('教室面积约 50 平方米，200 间教室约 1 公顷。', 28, H - 18, 11.5, C.ink3);
  $('fb').textContent = n + (u === 'ha' ? ' 公顷' : u === 'km2' ? ' 平方千米' : ' 平方米') + ' = ' + m2.toLocaleString('en-US') + ' 平方米 = ' + ha.toLocaleString('en-US', { maximumFractionDigits: 2 }) + ' 公顷 = ' + (+km2.toFixed(4)) + ' 平方千米。';
}
''',
    explain=dict(
        principle='常用的面积单位有平方米、公顷、平方千米。1 公顷 = 10000 平方米（边长 100 米的正方形面积）；1 平方千米 = 100 公顷 = 1000000 平方米（边长 1000 米的正方形面积）。大单位化小单位乘进率，小单位化大单位除以进率。',
        howto='选择单位并拖动数值滑杆，看换算阶梯上平方千米、公顷、平方米对应的数值与正方形边长的描述。',
        conclusion='1 平方千米 = 100 公顷；1 公顷 = 10000 平方米；1 平方千米 = 1000000 平方米。测量较大的土地面积用公顷或平方千米。',
        pitfall='公顷和平方米的进率是 10000，不是 100；平方千米和公顷的进率是 100，不是 1000；公顷与平方千米之间的进率不是 10000；写面积单位时不要漏掉“平方”二字。',
    ),
))

# ───────── 四上 第四单元 三位数乘两位数 ─────────
TOOLS.append(ptool(
    path='数学/小学/三位数乘两位数实验室.html', title='三位数乘两位数实验室', topic='三位数乘两位数', difficulty='中', priority='A', cognitive='分析',
    desc='拖动三位数和两位数，看竖式中两步部分积的计算与对位',
    sub='246 × 35 的竖式里，第二行的积为什么末尾要和十位对齐？',
    stats=[('a', '算式', '246 × 35 = 8610'), ('b', '第一步', '246 × 5 = 1230'), ('c', '第二步', '246 × 30 = 7380'), ('d', '结果', '8610')],
    controls=[('range', 'a', '三位数 a', 100, 999, 1, 246), ('range', 'b', '两位数 b', 10, 99, 1, 35)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, res = a * b, bo = b % 10, bt = Math.floor(b / 10) * 10;
  setStat('a', a + ' × ' + b + ' = ' + res, C.blue);
  setStat('b', a + ' × ' + bo + ' = ' + (a * bo), C.teal);
  setStat('c', a + ' × ' + bt + ' = ' + (a * bt), C.amber); setStat('d', res + '', C.blueD);
  const x0 = 110, cw = 48, y1 = 84, y2 = 130, y3 = 176, y4 = 222;
  const sa = '' + a, sb = '' + b;
  for(let i = 0; i < 3; i++) T(sa[i], x0 + i * cw, y1, 21, C.ink, 'center', true);
  T('×', x0 - 46, y2, 21, C.ink2, 'center', true);
  for(let i = 0; i < 2; i++) T(sb[i], x0 + (1 + i) * cw, y2, 21, C.ink, 'center', true);
  seg(x0 - 40, y2 + 24, x0 + 3 * cw + 30, y2 + 24, C.ink2, 2);
  const p1 = '' + (a * bo), p2 = '' + (a * bt);
  for(let i = 0; i < p1.length; i++) T(p1[i], x0 + (4 - p1.length + i) * cw, y3, 19, C.teal, 'center', true);
  for(let i = 0; i < p2.length; i++) T(p2[i], x0 + (4 - p2.length + i) * cw, y4, 19, C.amber, 'center', true);
  seg(x0 - 40, y4 + 22, x0 + 4 * cw + 30, y4 + 22, C.ink2, 2);
  const sr = '' + res;
  for(let i = 0; i < sr.length; i++) T(sr[i], x0 + (4 - sr.length + i) * cw, y4 + 44, 20, C.blueD, 'center', true);
  const rx = Math.max(x0 + 4 * cw + 60, W * 0.56);
  if(W - rx > 140){
    T('计算步骤', rx, 90, 13, C.ink, 'left', true);
    T('① ' + a + ' × ' + bo + ' = ' + (a * bo), rx, 124, 12, C.teal);
    T('② ' + a + ' × ' + bt + ' = ' + (a * bt), rx, 150, 12, C.amber);
    T('　（末位与十位对齐）', rx, 172, 11, C.ink3);
    T('③ ' + (a * bo) + ' + ' + (a * bt) + ' = ' + res, rx, 200, 12, C.blueD, 'left', true);
    T('因数末尾有 0 时，可以先算 0 前面', rx, 240, 11.5, C.ink3);
    T('的数的乘积，再在积的末尾添 0。', rx, 262, 11.5, C.ink3);
  }
  $('fb').textContent = a + ' × ' + b + ' = ' + (a * bo) + ' + ' + (a * bt) + ' = ' + res + '。';
}
''',
    explain=dict(
        principle='三位数乘两位数的笔算与两位数乘两位数相同：先用两位数个位上的数去乘三位数，积的末位与个位对齐；再用十位上的数去乘三位数，积的末位与十位对齐；最后把两次的积相加。',
        howto='拖动三位数、两位数滑杆，看竖式中两步部分积与右侧的计算步骤，注意第二行积的对位。',
        conclusion='三位数乘两位数 = 三位数 × 个位数 + 三位数 × 整十数；每一步都要注意进位与数位对齐。',
        pitfall='第二行的积要与十位对齐，不能与个位对齐；每一步乘的时候不要忘记进位；因数末尾有 0 时，简便写法要注意 0 的个数；估算结果可以用来检验精确结果是否合理。',
    ),
))

# ───────── 四上 第五单元 平行四边形和梯形 ─────────
TOOLS.append(ptool(
    path='数学/小学/平行四边形和梯形实验室.html', title='平行四边形和梯形实验室', topic='平行四边形和梯形', difficulty='易', priority='B', cognitive='比较',
    desc='切换平行四边形、梯形、等腰梯形和长方形，看对边关系、底和高',
    sub='平行四边形和梯形都有四条边，它们最大的区别是什么？',
    stats=[('a', '图形', '平行四边形'), ('b', '对边关系', '两组对边分别平行'), ('c', '底和高', '—'), ('d', '特征', '—')],
    controls=[('buttons', 'shape', '选择图形', [('para', '平行四边形'), ('trap', '梯形'), ('iso', '等腰梯形'), ('rect', '长方形')], 'para', 'grid-column:1/-1'),
              ('range', 'p', '倾斜程度 / 上底长度', 10, 90, 5, 40)],
    script=r'''
function draw(){
  const W = clearBg();
  const s = S.shape, p = S.p / 100;
  let name, rel, feat, pts, baseLabel;
  const cx = Math.min(W * 0.3, 230), cy = 170, bw = 220, h = 110;
  if(s === 'para'){
    name = '平行四边形'; rel = '两组对边分别平行且相等'; feat = '容易变形（不稳定性）'; baseLabel = '底';
    const off = (p - 0.5) * 120;
    pts = [[cx - bw / 2 + off, cy - h / 2], [cx + bw / 2 + off, cy - h / 2], [cx + bw / 2, cy + h / 2], [cx - bw / 2, cy + h / 2]];
  } else if(s === 'rect'){
    name = '长方形'; rel = '两组对边分别平行且相等，四个角都是直角'; feat = '是特殊的平行四边形'; baseLabel = '长';
    pts = [[cx - bw / 2, cy - h / 2], [cx + bw / 2, cy - h / 2], [cx + bw / 2, cy + h / 2], [cx - bw / 2, cy + h / 2]];
  } else {
    name = s === 'iso' ? '等腰梯形' : '梯形'; rel = '只有一组对边平行（上底和下底）'; feat = s === 'iso' ? '两腰相等，同一底上的两个角相等' : '另一组对边叫腰，不平行'; baseLabel = '下底';
    const top = bw * (0.35 + p * 0.35), off = s === 'iso' ? 0 : (p - 0.5) * 60;
    pts = [[cx - top / 2 + off, cy - h / 2], [cx + top / 2 + off, cy - h / 2], [cx + bw / 2, cy + h / 2], [cx - bw / 2, cy + h / 2]];
  }
  setStat('a', name, C.blue); setStat('b', rel); setStat('c', '底 × 高（高是底边到对边的垂直距离）', C.teal); setStat('d', feat);
  ctx.fillStyle = 'rgba(42,92,143,.10)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
  ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.fill(); ctx.stroke();
  // 高（虚线）
  const topY = cy - h / 2, botY = cy + h / 2, hx = cx - bw / 4;
  ctx.setLineDash([6, 4]); ctx.strokeStyle = C.amber; ctx.lineWidth = 1.8;
  ctx.beginPath(); ctx.moveTo(hx, topY); ctx.lineTo(hx, botY); ctx.stroke(); ctx.setLineDash([]);
  T('高', hx - 12, cy, 11, C.amber, 'center', true);
  ctx.strokeStyle = C.amber; ctx.lineWidth = 1.4; ctx.strokeRect(hx, botY - 12, 12, 12);
  T(baseLabel, cx, botY + 18, 11.5, C.ink2, 'center');
  // 平行标记
  T('∥', cx - bw / 2 - 18, topY, 12, C.teal, 'center'); T('∥', cx - bw / 2 - 18, botY, 12, C.teal, 'center');
  // 右侧
  const rx = Math.max(W * 0.58, 380);
  if(W - rx > 150){
    T(name, rx, 70, 17, C.blueD, 'left', true);
    T('对边：' + rel, rx, 112, 12, C.ink2);
    T('特征：' + feat, rx, 140, 12, C.teal);
    T('四边形内角和是 360°', rx, 180, 12, C.ink2);
    T('平行四边形易变形，长方形、正方形', rx, 212, 11.5, C.ink3);
    T('是特殊的平行四边形。', rx, 234, 11.5, C.ink3);
  }
  $('fb').textContent = name + '：' + rel + '；' + feat + '。';
}
''',
    explain=dict(
        principle='两组对边分别平行的四边形叫平行四边形，它容易变形（不稳定性）；只有一组对边平行的四边形叫梯形，平行的两边叫上底和下底，不平行的两边叫腰，两腰相等的梯形叫等腰梯形。长方形是特殊的平行四边形。从平行四边形一条边上的一点向对边引垂线，这点到垂足间的线段叫高。',
        howto='切换四种图形，拖动倾斜程度/上底长度滑杆，看图形变化、底与高的标注，以及右侧的对边关系和特征。',
        conclusion='平行四边形两组对边都平行，梯形只有一组对边平行；平行四边形易变形，三角形具有稳定性；长方形、正方形都是特殊的平行四边形。',
        pitfall='平行四边形和梯形都是四边形，但梯形不是平行四边形；平行四边形的高有无数条，但必须在两条平行边之间画垂线；画高要用三角尺的直角边，不要画成斜线。',
    ),
))

# ───────── 四上 第六单元 除数是两位数的除法 ─────────
TOOLS.append(ptool(
    path='数学/小学/除数是两位数的除法实验室.html', title='除数是两位数的除法实验室', topic='除数是两位数的除法', difficulty='中', priority='A', cognitive='分析',
    desc='拖动三位数和两位数除数，看竖式笔算的试商、商和余数',
    sub='368 ÷ 24 时，应该把 24 看作多少来试商？',
    stats=[('a', '算式', '368 ÷ 24 = 15 …… 8'), ('b', '试商', '把 24 看作 20 试商'), ('c', '商', '15'), ('d', '余数', '8（比 24 小）')],
    controls=[('range', 'a', '被除数（三位数）', 100, 999, 1, 368), ('range', 'b', '除数（两位数）', 10, 99, 1, 24)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, q = Math.floor(a / b), r = a % b;
  const b10 = Math.round(b / 10) * 10;
  setStat('a', a + ' ÷ ' + b + ' = ' + q + (r ? ' …… ' + r : ''), C.blue);
  setStat('b', '把 ' + b + ' 看作 ' + b10 + ' 试商', C.ink2); setStat('c', q + '', C.blueD);
  setStat('d', r + '（余数必须比除数 ' + b + ' 小）', r ? C.amber : C.teal);
  // 竖式
  const x0 = 120, y0 = 96, cw = 50;
  T('' + b, x0 - 50, y0 + 26, 20, C.ink, 'center', true);
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(x0 - 34, y0 + 10); ctx.lineTo(x0 - 34, y0 + 46); ctx.lineTo(x0 + 4 * cw, y0 + 46); ctx.stroke();
  T('' + a, x0 + 24, y0 + 26, 20, C.ink, 'center', true);
  const qs = '' + q;
  for(let i = 0; i < qs.length; i++) T(qs[i], x0 + 24 + (2 - qs.length + i) * cw, y0 - 6, 20, C.teal, 'center', true);
  // 两步部分积
  const q1 = Math.floor(q / 10) * 10, q2 = q % 10;
  T('' + (q1 * b), x0 + 24 + cw, y0 + 66, 18, C.ink2, 'center');
  seg(x0 - 8, y0 + 80, x0 + 2 * cw + 8, y0 + 80, C.ink3, 1.4);
  T('' + (a - q1 * b), x0 + 24 + cw, y0 + 98, 18, C.ink2, 'center');
  if(q2){ T('' + (q2 * b), x0 + 24 + 2 * cw, y0 + 130, 18, C.ink2, 'center'); seg(x0 + cw - 6, y0 + 144, x0 + 3 * cw + 8, y0 + 144, C.ink3, 1.4); }
  T('' + r, x0 + 24 + 2 * cw, y0 + 164, 18, C.amber, 'center', true);
  const rx = Math.max(x0 + 3 * cw + 70, W * 0.56);
  if(W - rx > 140){
    T('试商方法', rx, 96, 13, C.ink, 'left', true);
    T('1. 把 ' + b + ' 看作 ' + b10 + ' 来试商；', rx, 128, 11.5, C.ink2);
    T('2. 商写在被除数相应数位上；', rx, 152, 11.5, C.ink2);
    T('3. 商 × 除数，积不能超过被除数；', rx, 176, 11.5, C.ink2);
    T('4. 余数必须比除数小；', rx, 200, 11.5, C.ink2);
    T('5. 验算：' + b + ' × ' + q + (r ? ' + ' + r : '') + ' = ' + a, rx, 228, 11.5, C.teal);
    T('若商大了要调小，商小了要调大。', rx, 262, 11.5, C.amber);
  }
  $('fb').textContent = a + ' ÷ ' + b + ' = ' + q + (r ? ' 余 ' + r : '') + '；把 ' + b + ' 看作 ' + b10 + ' 试商，余数 ' + r + ' 比除数小。';
}
''',
    explain=dict(
        principle='除数是两位数的除法：把除数看作与它接近的整十数来试商；先看被除数的前两位，够除就把商写在十位上，不够除就看前三位；每次除得的余数必须比除数小；商大了要调小，商小了要调大。验算：商 × 除数 + 余数 = 被除数。',
        howto='拖动被除数和除数滑杆，看竖式中试商、两步部分积与余数，以及右侧的试商步骤。',
        conclusion='除数是两位数时用“四舍五入”把除数看作整十数试商；商的书写位置由被除数前几位够不够除决定；余数一定小于除数。',
        pitfall='试商只是估计，商可能偏大或偏小，需要调整；余数比除数大说明商小了；商的位置要写在被除数的对应数位上；被除数前两位不够除时要用前三位，商写在个位上。',
    ),
))

# ───────── 四上 第八单元 数学广角——优化 ─────────
TOOLS.append(ptool(
    path='数学/小学/优化问题实验室.html', title='优化问题实验室', topic='数学广角——优化', difficulty='中', priority='B', cognitive='分析',
    desc='看沏茶、烙饼和田忌赛马三个问题，用时间轴和表格找出最省时的安排',
    sub='烧水的时候可以同时做什么？3 张饼为什么只要 9 分钟？',
    stats=[('a', '问题', '沏茶问题'), ('b', '最少时间', '11 分钟'), ('c', '安排方案', '—'), ('d', '规律', '能同时做的事同时做')],
    controls=[('buttons', 'mode', '问题', [('tea', '沏茶问题'), ('pancake', '烙饼问题'), ('race', '田忌赛马')], 'tea', 'grid-column:1/-1'),
              ('range', 'n', '烙饼张数（烙饼问题）', 1, 6, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const m = S.mode;
  if(m === 'tea'){
    setStat('a', '沏茶问题', C.blue); setStat('b', '11 分钟', C.blueD);
    setStat('c', '洗水壶 1 分 → 接水 1 分 → 烧水 8 分（同时洗茶杯 2 分、找茶叶 1 分）→ 沏茶 1 分');
    setStat('d', '能同时做的事情同时做，最省时间');
    const tasks = [['洗水壶', 0, 1, C.blue], ['接水', 1, 1, C.blue], ['烧水', 2, 8, C.amber], ['洗茶杯', 2, 2, C.teal], ['找茶叶', 4, 1, C.teal], ['沏茶', 10, 1, C.blueD]];
    T('安排时间轴（分钟）', 28, 32, 13, C.blueD, 'left', true);
    const x0 = 110, unit = Math.min((W - 160) / 11, 56), y0 = 80;
    for(let i = 0; i <= 11; i++){ const x = x0 + i * unit; seg(x, y0 - 8, x, y0 + 6 * 36, C.border, 1); T(i + '', x, y0 - 20, 10, C.ink3, 'center'); }
    tasks.forEach((t, i) => {
      const y = y0 + i * 36;
      T(t[0], x0 - 10, y + 12, 11.5, C.ink2, 'right');
      box(x0 + t[1] * unit + 1, y + 2, t[2] * unit - 2, 22, '#f6f4ef', t[3], 4);
      T(t[2] + '分', x0 + t[1] * unit + t[2] * unit / 2, y + 13, 10.5, t[3], 'center', true);
    });
    T('洗水壶 1 + 接水 1 + 烧水 8 + 沏茶 1 = 11 分钟；洗茶杯、找茶叶在烧水时完成。', 28, H - 22, 11.5, C.ink2);
    $('fb').textContent = '沏茶最少 11 分钟：烧水的 8 分钟里同时洗茶杯（2 分）和找茶叶（1 分）。';
  } else if(m === 'pancake'){
    const n = S.n, time = n === 1 ? 6 : n * 3;
    setStat('a', '烙饼问题（' + n + ' 张饼）', C.blue); setStat('b', time + ' 分钟', C.blueD);
    setStat('c', n === 1 ? '1 张饼要烙正、反两面：3 + 3 = 6 分钟' : '每面 3 分钟，每次最多烙 2 张：' + n + ' × 3 = ' + time + ' 分钟');
    setStat('d', 'n ≥ 2 时，最少时间 = 3n 分钟（锅里尽量不空）');
    T('每张饼两面各烙 3 分钟，锅里每次最多放 2 张', 28, 32, 13, C.blueD, 'left', true);
    const rounds = n === 1 ? 2 : n, x0 = 80, unit = Math.min((W - 140) / Math.max(rounds, 1), 110), y0 = 86;
    for(let i = 0; i < rounds; i++){
      const x = x0 + i * unit;
      box(x + 3, y0, unit - 8, 62, i % 2 ? C.tealL : C.blueL, i % 2 ? C.teal : C.blue, 8);
      T('第 ' + (i + 1) + ' 次', x + unit / 2, y0 + 16, 11.5, C.ink2, 'center');
      let txt;
      if(n === 1) txt = i === 0 ? '饼1 正面' : '饼1 反面';
      else if(n === 2) txt = i === 0 ? '饼1正 + 饼2正' : '饼1反 + 饼2反';
      else {
        if(i === 0) txt = '饼1正 + 饼2正';
        else if(i === n - 1) txt = '饼' + (n - 1) + '反 + 饼' + n + '反';
        else if(i === n - 2) txt = '饼1反 + 饼' + n + '正';
        else txt = '饼' + (i + 1) + '反 + 饼' + (i + 2) + '正';
      }
      T(txt, x + unit / 2, y0 + 42, 11, C.ink, 'center', true);
      T('3 分钟', x + unit / 2, y0 + 78, 10.5, C.ink3, 'center');
    }
    T(n === 1 ? '只有 1 张饼时，锅里空着一个位置，需要 6 分钟。' : '3 张饼交替烙：每次锅里都放 2 张，9 分钟正好烙完。', 28, 220, 12, C.ink2);
    T('规律：n 张饼（n ≥ 2）最少需要 3n 分钟。', 28, 248, 12, C.teal, 'left', true);
    T('如果每次只能烙 1 张，时间就变成 6n 分钟。', 28, 274, 11.5, C.ink3);
    $('fb').textContent = n + ' 张饼最少需要 ' + time + ' 分钟（每次烙 2 面，锅里不空）。';
  } else {
    setStat('a', '田忌赛马', C.blue); setStat('b', '田忌 2 : 1 胜', C.teal);
    setStat('c', '下等马对齐王上等马；上等马对齐王中等马；中等马对齐王下等马');
    setStat('d', '合理安排出场顺序，以弱胜强');
    T('齐王：上等马 > 中等马 > 下等马（同等级田忌的马都稍弱）', 28, 32, 12, C.blueD, 'left', true);
    const rows = [['齐王', '上等马', '中等马', '下等马'], ['田忌', '下等马', '上等马', '中等马'], ['结果', '齐王胜', '田忌胜', '田忌胜']];
    const x0 = 60, y0 = 76, cw = Math.min((W - 120) / 4, 150), ch = 50;
    rows.forEach((row, r) => row.forEach((v, c) => {
      const x = x0 + c * cw, y = y0 + r * ch;
      const win = r === 2 && c > 0 && v.indexOf('田忌') >= 0;
      box(x, y, cw, ch, r === 0 ? '#fbe9e9' : r === 1 ? C.blueL : (win ? C.tealL : '#f6f4ef'), C.border, 0);
      T(v, x + cw / 2, y + ch / 2, 12, r === 2 && win ? C.teal : C.ink, 'center', r !== 1);
    }));
    T('田忌的马整体不如齐王，但用下等马“牺牲”掉齐王的上等马，', 28, 260, 12, C.ink2);
    T('再用上等马对中等马、中等马对下等马，就能 2 : 1 获胜。', 28, 284, 12, C.ink2);
    $('fb').textContent = '田忌赛马：下对上、上对中、中对下，田忌以 2 : 1 获胜——合理搭配能“以弱胜强”。';
  }
}
''',
    explain=dict(
        principle='优化问题：在完成一件事的多个步骤中，能同时做的事情要同时做，从而节省时间（沏茶问题）；烙饼问题中让锅里尽量不空着，n 张饼（n≥2）每次烙 2 张、每面 3 分钟，最少 3n 分钟；田忌赛马用“下对上、上对中、中对下”的搭配策略，以弱胜强。',
        howto='切换「沏茶问题 / 烙饼问题 / 田忌赛马」，烙饼问题还可以拖动张数滑杆，看时间轴与每次烙的饼、总时间的变化。',
        conclusion='优化就是合理安排顺序、让能并行的事情同时进行；解决优化问题可以用时间轴、列表或枚举比较，找出最省时（或最有利）的方案。',
        pitfall='沏茶时不能把“烧水”和“洗水壶”同时做（要先洗水壶再接水再烧水）；烙饼时锅里空着会浪费时间；优化问题要先理清哪些事有先后顺序、哪些可以同时做，不能随意打乱顺序。',
    ),
))

# ───────── 四下 第一单元 四则运算 ─────────
TOOLS.append(ptool(
    path='数学/小学/四则运算顺序实验室.html', title='四则运算顺序实验室', topic='四则运算', difficulty='易', priority='A', cognitive='分析',
    desc='切换两级运算、含括号与有关 0 的运算，复习四则运算的顺序和规则',
    sub='四则混合运算的顺序是什么？0 能做除数吗？',
    stats=[('a', '算式', '6 + 2 × 3'), ('b', '运算顺序', '先乘后加'), ('c', '结果', '12'), ('d', '规则', '先乘除后加减，有括号先算括号里')],
    controls=[('buttons', 'mode', '类型', [('mix', '两级运算'), ('br', '含括号'), ('zero', '有关 0 的运算')], 'mix', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 1, 9, 1, 6), ('range', 'b', '数 b', 1, 9, 1, 2), ('range', 'c', '数 c', 1, 9, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = S.c, m = S.mode;
  let expr, order, res, rule, steps;
  if(m === 'mix'){
    expr = a + ' + ' + b + ' × ' + c; order = '先算乘法，再算加法'; res = a + b * c; rule = '既有加减又有乘除，先乘除后加减';
    steps = [b + ' × ' + c + ' = ' + (b * c), a + ' + ' + (b * c) + ' = ' + res];
  } else if(m === 'br'){
    expr = '(' + a + ' + ' + b + ') × ' + c; order = '先算小括号里面的'; res = (a + b) * c; rule = '有小括号先算小括号里的，再算括号外的';
    steps = [a + ' + ' + b + ' = ' + (a + b), (a + b) + ' × ' + c + ' = ' + res];
  } else {
    expr = a + ' × 0 + ' + b + ' − 0'; order = '0 乘任何数得 0，0 除以非 0 的数得 0'; res = b;
    rule = '0 不能作除数；被减数等于减数差是 0';
    steps = [a + ' × 0 = 0', '0 + ' + b + ' − 0 = ' + res];
  }
  setStat('a', expr, C.blue); setStat('b', order, C.teal); setStat('c', res + '', C.blueD); setStat('d', rule, C.ink2);
  T(expr + ' = ?', 28, 44, 20, C.blueD, 'left', true);
  steps.forEach((s, i) => {
    box(48, 92 + i * 58, Math.min(W - 120, 380), 42, i === steps.length - 1 ? C.tealL : C.blueL, i === steps.length - 1 ? C.teal : C.blue, 8);
    T((i + 1) + '. ' + s, 66, 113 + i * 58, 14, i === steps.length - 1 ? C.teal : C.blueD, 'left', true);
  });
  T(m === 'zero' ? '0 ÷ 任何非 0 的数 = 0；0 不能作除数（0 ÷ 0 没有意义）' : '同级运算从左往右；两级运算先乘除后加减；括号改变顺序。', 28, H - 24, 11.5, C.ink3);
  $('fb').textContent = expr + '：' + order + '，' + steps.join('；') + '，结果 ' + res + '。';
}
''',
    explain=dict(
        principle='四则混合运算的顺序：同级运算从左往右；既有加减又有乘除，先乘除后加减；有小括号先算小括号里的，再算括号外的。有关 0 的运算：0 乘任何数得 0；0 除以任何非 0 的数得 0；0 不能作除数。',
        howto='切换三种类型，拖动 a、b、c 滑杆，看算式、运算顺序与两步计算过程。',
        conclusion='运算顺序不能随意改变；小括号可以改变运算顺序；0 不能作除数；脱式计算每一步写一个等号，没算的部分照抄。',
        pitfall='0 不能作除数，但 0 可以作被除数；a + b × c 中不能先算加法；括号里的算式要全部算完才能去掉括号；四则运算的顺序不是“先加减后乘除”。',
    ),
))

# ───────── 四下 第二单元 观察物体（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/观察物体二实验室.html', title='观察物体二实验室', topic='观察物体（二）', difficulty='易', priority='B', cognitive='表征',
    desc='从前面、左面、上面观察四个小正方体搭成的物体，画出对应的平面图形',
    sub='同一个立体图形，从前面、左面、上面看到的图形分别是什么样？',
    stats=[('a', '观察方向', '前面'), ('b', '看到的图形', '—'), ('c', '小正方形个数', '—'), ('d', '结论', '不同方向看到的图形可能不同')],
    controls=[('buttons', 'view', '观察方向', [('front', '前面'), ('left', '左面'), ('top', '上面')], 'front', 'grid-column:1/-1'),
              ('range', 'p', '最左列层数 p', 1, 3, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const p = S.p, HGT = [[p, 1, 1], [1, 0, 0]];
  const cs = 26, ox = Math.min(W * 0.2, 160), oy = 214;
  const iso = (i, j, k) => [ox + (i - j) * cs * 0.87, oy + (i + j) * cs * 0.5 - k * cs];
  for(let i = 0; i < 2; i++) for(let j = 0; j < 3; j++) for(let k = 0; k < HGT[i][j]; k++){
    const face = (pts, fill) => { ctx.fillStyle = fill; ctx.beginPath(); pts.forEach((q, idx) => idx ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.fill(); ctx.strokeStyle = C.ink2; ctx.lineWidth = 1; ctx.stroke(); };
    face([iso(i, j + 1, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i, j + 1, k)], '#dbe7f3');
    face([iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i + 1, j, k)], '#b9cfe4');
    face([iso(i, j, k + 1), iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i, j + 1, k + 1)], '#f4f8fc');
  }
  T('立体图形（4 个位置上的小正方体）', 24, 40, 11.5, C.ink2);
  const vx = W * 0.52, vy = 86;
  const nm = { front: '从前面看', left: '从左面看', top: '从上面看' }[S.view];
  T(nm, vx, 52, 13, C.blueD, 'left', true);
  let cnt = 0, desc = '';
  if(S.view === 'front'){
    const hs = [0, 1, 2].map(j => Math.max(HGT[0][j], HGT[1][j]));
    const maxH = Math.max(...hs);
    hs.forEach((h, c) => { for(let k = 0; k < h; k++) box(vx + c * 36, vy + (maxH - 1 - k) * 36, 36, 36, C.blueL, C.blue, 2); cnt += h; });
    desc = '3 列高度 ' + hs.join('、');
  } else if(S.view === 'left'){
    const hs = [0, 1].map(i => Math.max(...HGT[i]));
    const maxH = Math.max(...hs);
    hs.forEach((h, c) => { for(let k = 0; k < h; k++) box(vx + c * 36, vy + (maxH - 1 - k) * 36, 36, 36, C.tealL, C.teal, 2); cnt += h; });
    desc = '3 列高度 ' + hs.join('、');
  } else {
    for(let i = 0; i < 2; i++) for(let j = 0; j < 3; j++){
      if(HGT[i][j] > 0){ box(vx + j * 36, vy + i * 36, 36, 36, C.tealL, C.teal, 2); cnt++; }
      else box(vx + j * 36, vy + i * 36, 36, 36, '#f6f4ef', C.border, 2);
    }
    desc = '2 行 3 列，占 ' + cnt + ' 个位置';
  }
  setStat('a', { front: '前面', left: '左面', top: '上面' }[S.view], C.blue);
  setStat('b', desc); setStat('c', cnt + ' 个'); setStat('d', '不同方向看到的图形可能不同');
  T('从前面看反映每列的高度；从左面看反映每行的高度；从上面看反映底面的占位。', 24, H - 24, 11.5, C.ink2);
  $('fb').textContent = nm + '：' + desc + '，一共 ' + cnt + ' 个小正方形。';
}
''',
    explain=dict(
        principle='从前面、左面、上面观察由小正方体搭成的物体，看到的都是平面图形。从前面看主要反映每一列的高度；从左面看反映每一行（前后）的高度；从上面看反映底面的占位形状。',
        howto='切换「前面 / 左面 / 上面」，拖动最左列层数滑杆改变立体图形，看右侧对应视图中方块的排列与个数。',
        conclusion='同一个立体图形从不同方向看到的平面图形可能不同；根据三视图可以想象出立体图形的形状；观察时视线要正对观察的面。',
        pitfall='从上面看到的图形不是立体图，而是底面的平面占位；被挡住的小正方体在视图中看不到；从左面看时，左右顺序与从前面看相反，要按从左往右的顺序画。',
    ),
))

# ───────── 四下 第三单元 运算定律 ─────────
TOOLS.append(ptool(
    path='数学/小学/运算定律实验室.html', title='运算定律实验室', topic='运算定律', difficulty='中', priority='A', cognitive='归纳', canvas_h=360,
    desc='验证加法、乘法交换律、结合律、乘法分配律和减法性质，看等式两边结果相同',
    sub='25 × 4 × 8 怎样算更简便？为什么 (a + b) × c = a × c + b × c？',
    stats=[('a', '定律', '加法交换律'), ('b', '字母表示', 'a + b = b + a'), ('c', '验证', '—'), ('d', '简便计算', '—')],
    controls=[('buttons', 'law', '运算定律', [('add', '加法运算定律'), ('mul', '乘法运算定律'), ('dist', '乘法分配律'), ('sub', '减法性质')], 'add', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 1, 20, 1, 12), ('range', 'b', '数 b', 1, 20, 1, 8), ('range', 'c', '数 c', 1, 10, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = S.c, l = S.law;
  let title, forms, checks, tip;
  if(l === 'add'){
    title = '加法交换律、结合律'; forms = ['a + b = b + a', '(a + b) + c = a + (b + c)'];
    checks = [a + ' + ' + b + ' = ' + (a + b) + '，' + b + ' + ' + a + ' = ' + (b + a), '(' + a + '+' + b + ')+' + c + ' = ' + (a + b + c) + '，' + a + '+(' + b + '+' + c + ') = ' + (a + b + c)];
    tip = '凑整十、整百：' + a + ' + ' + b + ' + ' + (10 - b) + ' = ' + a + ' + 10';
  } else if(l === 'mul'){
    title = '乘法交换律、结合律'; forms = ['a × b = b × a', '(a × b) × c = a × (b × c)'];
    checks = [a + ' × ' + b + ' = ' + (a * b) + '，' + b + ' × ' + a + ' = ' + (b * a), '(' + a + '×' + b + ')×' + c + ' = ' + (a * b * c) + '，' + a + '×(' + b + '×' + c + ') = ' + (a * b * c)];
    tip = '找好朋友：25 × 4 = 100，125 × 8 = 1000';
  } else if(l === 'dist'){
    title = '乘法分配律'; forms = ['(a + b) × c = a × c + b × c'];
    checks = ['(' + a + ' + ' + b + ') × ' + c + ' = ' + ((a + b) * c), a + ' × ' + c + ' + ' + b + ' × ' + c + ' = ' + (a * c + b * c)];
    tip = '两个数的和乘一个数，可以分别乘再相加：' + a + '×' + c + ' + ' + b + '×' + c;
  } else {
    title = '减法的性质'; forms = ['a − b − c = a − (b + c)'];
    const aa = Math.max(a, b + c);
    checks = [aa + ' − ' + b + ' − ' + c + ' = ' + (aa - b - c), aa + ' − (' + b + ' + ' + c + ') = ' + (aa - b - c)];
    tip = '连续减去两个数，等于减去这两个数的和：' + aa + ' − ' + (b + c);
  }
  setStat('a', title, C.blue); setStat('b', forms.join('；'), C.ink2);
  setStat('c', checks.join('；') + '（两边相等 ✓）', C.teal); setStat('d', tip, C.amber);
  T(title, 28, 36, 18, C.blueD, 'left', true);
  forms.forEach((f, i) => { box(48, 76 + i * 52, Math.min(W - 120, 440), 40, C.blueL, C.blue, 8); T(f, 66, 96 + i * 52, 15, C.blueD, 'left', true); });
  const y0 = 76 + forms.length * 52 + 18;
  checks.forEach((s, i) => { box(48, y0 + i * 46, Math.min(W - 120, 440), 36, C.tealL, C.teal, 8); T(s, 66, y0 + i * 46 + 18, 13, C.teal, 'left', true); });
  T('验证结果：等式两边相等 ✓', 48, y0 + checks.length * 46 + 22, 12, C.ink2);
  T(tip, 48, y0 + checks.length * 46 + 48, 12, C.amber);
  $('fb').textContent = title + '：' + forms.join('；') + '；验证：' + checks.join('；') + '。';
}
''',
    explain=dict(
        principle='加法交换律 a + b = b + a；加法结合律 (a + b) + c = a + (b + c)；乘法交换律 a × b = b × a；乘法结合律 (a × b) × c = a × (b × c)；乘法分配律 (a + b) × c = a × c + b × c；减法的性质 a − b − c = a − (b + c)。',
        howto='切换四种运算定律，拖动 a、b、c 滑杆，看等式两边的计算与验证结果，思考怎样用定律使计算简便。',
        conclusion='运算定律可以改变运算顺序、凑出整十整百，使计算更简便；使用时要观察数的特点（如 25 和 4、125 和 8）。',
        pitfall='乘法分配律对两个数的和乘一个数成立，不能随意推广到除法（如 (a+b)÷c = a÷c + b÷c 在整除意义下才成立）；乘法结合律只改变括号位置，不改变运算符号；减法性质中减去的是两个数的和，不是差。',
    ),
))

# ───────── 四下 第五单元 三角形分类 ─────────
TOOLS.append(ptool(
    path='数学/小学/三角形分类与内角和实验室.html', title='三角形分类与内角和实验室', topic='三角形', difficulty='易', priority='B', cognitive='分类',
    desc='点选不同类型的三角形，看角的特征、边的特征和内角和',
    sub='按角分三角形有哪几类？等边三角形和等腰三角形有什么关系？',
    stats=[('a', '三角形类型', '锐角三角形'), ('b', '三个角', '—'), ('c', '边的特征', '—'), ('d', '内角和', '180°')],
    controls=[('buttons', 'kind', '三角形类型', [('acute', '锐角三角形'), ('right', '直角三角形'), ('obtuse', '钝角三角形'), ('iso', '等腰三角形'), ('equi', '等边三角形')], 'acute', 'grid-column:1/-1'),
              ('range', 'p', '顶角 / 最大角', 30, 120, 5, 70, '°')],
    script=r'''
function draw(){
  const W = clearBg();
  const k = S.kind, p = S.p;
  let name, angTxt, sideTxt, A, B, Cc, base, apex;
  if(k === 'acute'){ A = 50 + p * 0.3; B = 60; Cc = 180 - A - B; name = '锐角三角形'; angTxt = '三个角都是锐角（< 90°）'; sideTxt = '三条边不一定相等'; }
  else if(k === 'right'){ A = 90; B = p * 0.6; Cc = 90 - B; name = '直角三角形'; angTxt = '有一个角是直角（90°），两锐角互余'; sideTxt = '斜边最长'; }
  else if(k === 'obtuse'){ A = 90 + p * 0.3; B = 35; Cc = 180 - A - B; name = '钝角三角形'; angTxt = '有一个角是钝角（> 90°）'; sideTxt = '钝角所对的边最长'; }
  else if(k === 'iso'){ A = p; B = (180 - p) / 2; Cc = B; name = '等腰三角形'; angTxt = '两个底角相等'; sideTxt = '两条腰相等（两腰所对的角相等）'; }
  else { A = 60; B = 60; Cc = 60; name = '等边三角形'; angTxt = '三个角都是 60°'; sideTxt = '三条边都相等（是特殊的等腰三角形）'; }
  setStat('a', name, C.blue); setStat('b', A.toFixed(0) + '°、' + B.toFixed(0) + '°、' + Cc.toFixed(0) + '°');
  setStat('c', sideTxt); setStat('d', '内角和 = ' + (A + B + Cc).toFixed(0) + '°');
  // 画三角形：底边水平，两底角为 B、C，顶点 A
  const L = Math.min(W * 0.44, 300), ax = 70, ay = 260, bx = ax + L, by = ay;
  const AC = L * Math.sin(B * Math.PI / 180) / Math.sin(Cc * Math.PI / 180);
  const cx = ax + AC * Math.cos(A * Math.PI / 180), cy = ay - AC * Math.sin(A * Math.PI / 180);
  ctx.fillStyle = 'rgba(42,92,143,.08)'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
  ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(cx, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
  T('A', ax - 14, ay + 6, 13, C.blueD, 'center', true); T('B', bx + 14, by + 6, 13, C.blueD, 'center', true); T('C', cx, cy - 16, 13, C.blueD, 'center', true);
  const arc = (vx, vy, a1, a2, r, col, label) => { ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(vx, vy, r, a1, a2); ctx.stroke(); const am = (a1 + a2) / 2; T(label, vx + Math.cos(am) * (r + 16), vy + Math.sin(am) * (r + 16), 11, col, 'center', true); };
  arc(ax, ay, 0, -A * Math.PI / 180, 32, C.blue, A.toFixed(0) + '°');
  arc(bx, by, Math.PI - B * Math.PI / 180, Math.PI, 32, C.teal, B.toFixed(0) + '°');
  const aA = Math.atan2(ay - cy, ax - cx), aB = Math.atan2(by - cy, bx - cx);
  arc(cx, cy, aB, aA, 28, C.amber, Cc.toFixed(0) + '°');
  if(k === 'right'){ ctx.strokeStyle = C.red; ctx.lineWidth = 1.8; ctx.strokeRect(ax, ay - 18, 18, 18); }
  if(k === 'iso' || k === 'equi'){ seg(ax, ay, (bx + cx) / 2, (by + cy) / 2, C.ink3, 1.4); seg(bx, by, (ax + cx) / 2, (ay + cy) / 2, C.ink3, 1.4); seg(cx, cy, (ax + bx) / 2, (ay + by) / 2, C.ink3, 1.4); }
  const rx = Math.max(W * 0.56, 380);
  if(W - rx > 140){
    T(name, rx, 80, 16, C.blueD, 'left', true);
    T('按角看：' + angTxt, rx, 122, 12, C.ink2);
    T('按边看：' + sideTxt, rx, 148, 12, C.teal);
    T('任意三角形内角和都是 180°', rx, 186, 12, C.ink2);
    T('三角形具有稳定性。', rx, 212, 11.5, C.ink3);
  }
  $('fb').textContent = name + '：三个角 ' + A.toFixed(0) + '°、' + B.toFixed(0) + '°、' + Cc.toFixed(0) + '°，' + sideTxt + '；内角和 180°。';
}
''',
    explain=dict(
        principle='三角形按角分：三个角都是锐角的叫锐角三角形，有一个角是直角的叫直角三角形，有一个角是钝角的叫钝角三角形。按边分：两条边相等的叫等腰三角形，三条边都相等的叫等边三角形（正三角形），等边三角形是特殊的等腰三角形。任意三角形的内角和都是 180°。',
        howto='点选五种三角形，拖动顶角/最大角滑杆，看三角形的形状、三个角的度数与边的特征。',
        conclusion='三角形按角分有三类；等腰三角形两腰相等、两底角相等；等边三角形三边相等、三个角都是 60°；三角形具有稳定性。',
        pitfall='一个三角形最多有一个直角或一个钝角；等边三角形是特殊的等腰三角形，但等腰不一定是等边；按角分和按边分是两种不同的分类标准，不要混在一起分；三角形内角和是 180°，不是 360°。',
    ),
))

# ───────── 四下 第六单元 小数的加法和减法 ─────────
TOOLS.append(ptool(
    path='数学/小学/小数加减法实验室.html', title='小数加减法实验室', topic='小数的加法和减法', difficulty='中', priority='A', cognitive='分析',
    desc='拖动两个两位小数，看竖式中小数点对齐、相同数位相加减的过程',
    sub='计算小数加减法时，为什么要把小数点对齐？',
    stats=[('a', '算式', '3.56 + 1.28 = 4.84'), ('b', '对齐方式', '小数点对齐（相同数位对齐）'), ('c', '结果', '4.84'), ('d', '注意', '得数的小数点与上面小数点对齐')],
    controls=[('buttons', 'op', '运算', [('add', '加法'), ('sub', '减法')], 'add', 'grid-column:1/-1'),
              ('range', 'a', '第一个数（÷100）', 100, 999, 1, 356), ('range', 'b', '第二个数（÷100）', 100, 999, 1, 128)],
    script=r'''
function draw(){
  const W = clearBg();
  let a = S.a / 100, b = S.b / 100;
  if(S.op === 'sub' && a < b){ const t = a; a = b; b = t; }
  const res = S.op === 'add' ? a + b : a - b;
  const isAdd = S.op === 'add';
  setStat('a', a.toFixed(2) + (isAdd ? ' + ' : ' − ') + b.toFixed(2) + ' = ' + res.toFixed(2), C.blue);
  setStat('b', '小数点对齐（相同数位对齐）'); setStat('c', res.toFixed(2), C.blueD);
  setStat('d', '得数的小数点与横线上的小数点对齐', C.amber);
  // 竖式
  const x0 = 130, cw = 42, y1 = 96, y2 = 144, y3 = 200;
  const sa = a.toFixed(2), sb = b.toFixed(2), sr = res.toFixed(2);
  const drawNum = (s, y, col) => { for(let i = 0; i < s.length; i++) T(s[i], x0 + i * cw, y, 21, col, 'center', true); };
  drawNum(sa, y1, C.ink); drawNum(sb, y2, C.ink);
  T(isAdd ? '+' : '−', x0 - 34, y2, 21, C.ink2, 'center', true);
  seg(x0 - 26, y2 + 26, x0 + 4 * cw + 8, y2 + 26, C.ink2, 2);
  drawNum(sr, y3, C.teal);
  // 小数点对齐线
  ctx.setLineDash([5, 4]); ctx.strokeStyle = C.red; ctx.lineWidth = 1.4;
  ctx.beginPath(); ctx.moveTo(x0 + 1 * cw + 2, y1 - 22); ctx.lineTo(x0 + 1 * cw + 2, y3 + 24); ctx.stroke(); ctx.setLineDash([]);
  T('小数点对齐', x0 + 1 * cw + 2, y1 - 34, 11, C.red, 'center', true);
  // 右侧说明
  const rx = Math.max(x0 + 4 * cw + 70, W * 0.52);
  if(W - rx > 150){
    T('小数加减法法则', rx, 96, 13, C.ink, 'left', true);
    T('1. 小数点对齐（相同数位对齐）；', rx, 128, 11.5, C.ink2);
    T('2. 按整数加减法的方法计算；', rx, 152, 11.5, C.ink2);
    T('3. 得数的小数点与上面的小数点对齐；', rx, 176, 11.5, C.ink2);
    T('4. 得数末尾有 0 的一般要把 0 去掉。', rx, 200, 11.5, C.ink2);
    T('为什么？小数点对齐了，相同数位才对齐。', rx, 238, 11.5, C.amber);
  }
  $('fb').textContent = a.toFixed(2) + (isAdd ? ' + ' : ' − ') + b.toFixed(2) + ' = ' + res.toFixed(2) + '；小数点对齐就是相同数位对齐。';
}
''',
    explain=dict(
        principle='小数加减法：先把小数点对齐（也就是相同数位对齐），再按照整数加减法的法则进行计算，最后在得数里对齐横线上的小数点，点上小数点。得数末尾有 0 的一般要把 0 去掉。',
        howto='切换加法、减法，拖动两个数滑杆，看竖式中小数点对齐的红虚线与每一步的计算结果。',
        conclusion='小数点对齐，相同数位就对齐了；小数加减法与整数加减法的计算方法相同；得数的小数点要与加数（被减数、减数）的小数点对齐。',
        pitfall='不是把末位对齐，而是把小数点对齐；得数的小数点不能忘记点；被减数位数不够时要在末尾补 0；得数末尾的 0 要去掉，但中间的 0 不能去掉。',
    ),
))

# ───────── 四下 第七单元 图形的运动（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/图形的运动二实验室.html', title='图形的运动二实验室', topic='图形的运动（二）', difficulty='易', priority='B', cognitive='表征',
    desc='在方格纸上补全轴对称图形、平移图形，数一数移动了几格',
    sub='补全轴对称图形时，对称点到对称轴的距离有什么关系？平移时数什么？',
    stats=[('a', '运动方式', '补全轴对称图形'), ('b', '关键', '—'), ('c', '格数 / 距离', '—'), ('d', '特征', '形状、大小不变')],
    controls=[('buttons', 'mode', '内容', [('sym', '补全轴对称图形'), ('trans', '平移格子')], 'sym', 'grid-column:1/-1'),
              ('range', 'p', '平移格数 / 对称轴位置', 0, 8, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const m = S.mode, p = S.p;
  const gx = 60, gy = 70, cell = Math.min(36, (W - 120) / 14), cols = 14, rows = 6;
  for(let i = 0; i <= cols; i++) seg(gx + i * cell, gy, gx + i * cell, gy + rows * cell, C.border, 1);
  for(let j = 0; j <= rows; j++) seg(gx, gy + j * cell, gx + cols * cell, gy + j * cell, C.border, 1);
  if(m === 'sym'){
    const axis = 7;
    seg(gx + axis * cell, gy - 10, gx + axis * cell, gy + rows * cell + 10, C.red, 2);
    T('对称轴', gx + axis * cell, gy - 22, 11, C.red, 'center', true);
    // 左半图形：类似小旗（三角形+矩形），右半按 p 淡入镜像
    const drawHalf = (dir, alpha) => {
      ctx.save(); ctx.globalAlpha = alpha; ctx.translate(gx + axis * cell, 0); ctx.scale(dir, 1);
      ctx.fillStyle = dir === 1 ? C.blueL : C.tealL; ctx.strokeStyle = dir === 1 ? C.blue : C.teal; ctx.lineWidth = 2;
      ctx.beginPath();
      const pts = [[-3, 1], [-1, 1], [-1, 3], [-3, 3]];
      ctx.moveTo(pts[0][0] * cell, gy + pts[0][1] * cell);
      for(let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0] * cell, gy + pts[i][1] * cell);
      ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-1 * cell, gy + 1 * cell); ctx.lineTo(0, gy + 2 * cell); ctx.lineTo(-1 * cell, gy + 3 * cell); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.restore();
    };
    drawHalf(-1, 1);
    drawHalf(1, 0.25 + p / 8 * 0.75);
    setStat('a', '补全轴对称图形', C.blue); setStat('b', '对应点到对称轴的距离相等');
    setStat('c', '对称轴在方格线第 ' + axis + ' 列', C.ink2); setStat('d', '对折后两边完全重合', C.teal);
    T('左边是已知的一半，右边是补全的一半（对称点到对称轴距离相等）。', 28, H - 20, 11.5, C.ink2);
    $('fb').textContent = '补全轴对称图形：找到已知图形的关键点，数出每个点到对称轴的格数，在另一侧相同距离处描点连线。';
  } else {
    const shape = (ox, oy, fill, stroke) => {
      ctx.fillStyle = fill; ctx.strokeStyle = stroke; ctx.lineWidth = 2;
      ctx.beginPath();
      [[0, 1], [2, 1], [2, 0], [3, 0], [1.5, -2], [0, 0]].forEach((q, i) => i ? ctx.lineTo(ox + q[0] * cell, oy + q[1] * cell) : ctx.moveTo(ox + q[0] * cell, oy + q[1] * cell));
      ctx.closePath(); ctx.fill(); ctx.stroke();
    };
    const oy = gy + 4 * cell;
    shape(gx + 1 * cell, oy, 'rgba(42,92,143,.12)', C.ink3);
    shape(gx + (1 + p) * cell, oy, C.tealL, C.teal);
    arrow(ctx, gx + 1 * cell, oy + 26, gx + (1 + p) * cell, oy + 26, C.amber, 2, 8);
    T('平移 ' + p + ' 格', gx + (1 + p / 2) * cell, oy + 40, 12, C.amber, 'center', true);
    setStat('a', '平移', C.blue); setStat('b', '沿水平方向向右平移'); setStat('c', '平移了 ' + p + ' 格', C.teal); setStat('d', '形状、大小、方向都不变');
    T('虚线图形是原来的位置，实线图形是平移后的位置。', 28, H - 20, 11.5, C.ink2);
    $('fb').textContent = '平移：图形向右平移了 ' + p + ' 格，形状、大小和方向都不变，只是位置改变；数格数要数对应点移动的格数。';
  }
}
''',
    explain=dict(
        principle='补全轴对称图形：先找出已知图形的关键点，数出每个关键点到对称轴的距离（格数），在对称轴另一侧相同距离处描出对应点，再顺次连线。平移图形：确定平移的方向和格数，把图形的每个关键点按相同方向移动相同格数，再连线。',
        howto='切换「补全轴对称图形 / 平移格子」，拖动滑杆看对称图形补全的程度和平移的格数，注意数对应点之间的格数。',
        conclusion='轴对称图形对应点到对称轴的距离相等；平移时图形形状、大小、方向都不变，只是位置变了；数平移格数要数对应点移动的格数。',
        pitfall='平移的格数不是数两个图形之间空出的格数，而是数对应点之间的格数；画对称图形时对应点到对称轴的距离要相等；平移后图形的方向不能改变。',
    ),
))

# ───────── 四下 第八单元 平均数与条形统计图 ─────────
TOOLS.append(ptool(
    path='数学/小学/平均数与条形统计图实验室.html', title='平均数与条形统计图实验室', topic='平均数与条形统计图', difficulty='中', priority='A', cognitive='分析',
    desc='看 5 名同学收集矿泉水瓶的条形统计图，用“移多补少”理解平均数',
    sub='平均数一定比最大的数小、比最小的数大吗？',
    stats=[('a', '总数', '65 个'), ('b', '人数', '5 人'), ('c', '平均数', '13 个'), ('d', '当前组', '第 3 名')],
    controls=[('buttons', 'mode', '内容', [('bar', '条形统计图'), ('avg', '移多补少')], 'bar', 'grid-column:1/-1'),
              ('range', 'k', '高亮第几组', 0, 4, 1, 2)],
    script=r'''
const DATA = [12, 15, 9, 18, 11], NAMES = ['小明', '小红', '小刚', '小丽', '小华'];
function draw(){
  const W = clearBg();
  const k = S.k, total = DATA.reduce((s, v) => s + v, 0), avg = total / 5;
  setStat('a', total + ' 个', C.blue); setStat('b', '5 人', C.ink2); setStat('c', avg.toFixed(1) + ' 个', C.teal);
  setStat('d', NAMES[k] + '：' + DATA[k] + ' 个（' + (DATA[k] > avg ? '比平均数多' : DATA[k] < avg ? '比平均数少' : '等于平均数') + '）');
  T('5 名同学收集矿泉水瓶的数量（个）', 28, 30, 13, C.blueD, 'left', true);
  const bx = 56, by = 60, bw = W - 100, bh = 190, maxY = 20, unit = bh / maxY;
  ctx.strokeStyle = C.ink2; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.stroke();
  for(let v = 0; v <= maxY; v += 5){ const y = by + bh - v * unit; ctx.strokeStyle = '#efede6'; ctx.beginPath(); ctx.moveTo(bx, y); ctx.lineTo(bx + bw, y); ctx.stroke(); T(v + '', bx - 8, y, 10, C.ink3, 'right'); }
  const gw = bw / 5;
  DATA.forEach((v, i) => {
    const h = v * unit, x = bx + i * gw + gw * 0.22, on = i === k;
    box(x, by + bh - h, gw * 0.56, h, on ? C.blue : '#c9d8e8', null, 4);
    T(v + '', x + gw * 0.28, by + bh - h - 12, 11, on ? C.blueD : C.ink2, 'center', true);
    T(NAMES[i], x + gw * 0.28, by + bh + 16, 11.5, C.ink2, 'center');
  });
  if(S.mode === 'avg'){
    const ay = by + bh - avg * unit;
    ctx.setLineDash([7, 5]); ctx.strokeStyle = C.teal; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(bx, ay); ctx.lineTo(bx + bw, ay); ctx.stroke(); ctx.setLineDash([]);
    T('平均数 ' + avg.toFixed(1), bx + bw - 4, ay - 12, 11.5, C.teal, 'right', true);
    // 移多补少箭头
    DATA.forEach((v, i) => { if(v > avg) arrow(ctx, bx + i * gw + gw * 0.5, by + bh - v * unit + 6, bx + i * gw + gw * 0.5, ay + 6, C.amber, 1.6, 6); });
    T('移多补少：把多的部分补给少的，使每一组同样多，这个同样多的数就是平均数。', 28, H - 20, 11.5, C.ink2);
  } else {
    T('条形统计图能清楚地看出每个人收集的数量，也便于比较多少。', 28, H - 20, 11.5, C.ink2);
  }
  $('fb').textContent = '总数 ' + total + ' ÷ 5 = ' + avg.toFixed(1) + ' 个；' + NAMES[k] + '收集 ' + DATA[k] + ' 个。';
}
''',
    explain=dict(
        principle='平均数 = 一组数据的总和 ÷ 数据的个数，它反映一组数据的整体水平。也可以用“移多补少”的方法求平均数：把多的部分移给少的，使每份同样多。条形统计图用直条的长短表示数量多少，便于比较。',
        howto='切换「条形统计图 / 移多补少」，拖动高亮滑杆看每位同学的数据与平均数的关系，观察平均数虚线和移多补少的箭头。',
        conclusion='平均数在最大数和最小数之间；平均数不一定等于某一个具体数据；求平均数用“总数 ÷ 个数”；条形图能直观比较数量多少。',
        pitfall='平均数不是“每人的实际数量”，而是“假如每人一样多时每人的数量”；求平均数要用总数除以总份数，不要漏掉数据；平均数的单位与被平均的数据单位相同。',
    ),
))

# ───────── 四下 第九单元 数学广角——鸡兔同笼 ─────────
TOOLS.append(ptool(
    path='数学/小学/鸡兔同笼实验室.html', title='鸡兔同笼实验室', topic='数学广角——鸡兔同笼', difficulty='中', priority='B', cognitive='分析',
    desc='调节鸡和兔的数量，看头和脚的数量，用假设法（抬腿法）算出鸡兔各有几只',
    sub='如果 8 个头、26 只脚，鸡和兔各有几只？假设全是鸡会怎样？',
    stats=[('a', '鸡', '6 只'), ('b', '兔', '4 只'), ('c', '头 / 脚', '10 头 / 28 脚'), ('d', '假设法', '—')],
    controls=[('range', 'h', '鸡的只数', 1, 10, 1, 6), ('range', 'r', '兔的只数', 0, 10, 1, 4)],
    script=r'''
function draw(){
  const W = clearBg();
  const h = S.h, r = S.r, heads = h + r, legs = 2 * h + 4 * r;
  // 假设全当鸡：脚 = 2*heads，多出的脚 ÷ 2 = 兔
  const extra = legs - 2 * heads, rAssume = extra / 2;
  setStat('a', h + ' 只', C.blue); setStat('b', r + ' 只', C.amber);
  setStat('c', heads + ' 个头 / ' + legs + ' 只脚', C.blueD);
  setStat('d', '假设全是鸡：' + 2 * heads + ' 只脚，多 ' + extra + ' 只，兔 = ' + extra + ' ÷ 2 = ' + rAssume + ' 只', C.teal);
  T('鸡（2 只脚）和兔（4 只脚）', 28, 30, 13, C.blueD, 'left', true);
  // 画鸡和兔
  const x0 = 50, y0 = 80, gap = Math.min(46, (W - 100) / Math.max(heads, 1));
  for(let i = 0; i < h; i++){
    const x = x0 + i * gap, y = y0;
    dot(x, y, 13, C.blueL); ctx.strokeStyle = C.blue; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(x, y, 13, 0, Math.PI * 2); ctx.stroke();
    T('鸡', x, y, 11, C.blueD, 'center', true);
    seg(x - 5, y + 13, x - 5, y + 24, C.blue, 2); seg(x + 5, y + 13, x + 5, y + 24, C.blue, 2);
  }
  for(let i = 0; i < r; i++){
    const x = x0 + i * gap, y = y0 + 60;
    dot(x, y, 13, C.amberL); ctx.strokeStyle = C.amber; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(x, y, 13, 0, Math.PI * 2); ctx.stroke();
    T('兔', x, y, 11, C.amber, 'center', true);
    for(let k = 0; k < 4; k++) seg(x - 8 + k * 5, y + 13, x - 8 + k * 5, y + 24, C.amber, 1.6);
  }
  // 假设法步骤
  const sy = 196;
  box(40, sy, Math.min(W - 100, 460), 36, C.blueL, C.blue, 8); T('① 假设全是鸡：脚数 = 头数 × 2 = ' + heads + ' × 2 = ' + (2 * heads) + '（只）', 56, sy + 18, 12, C.blueD, 'left');
  box(40, sy + 44, Math.min(W - 100, 460), 36, C.amberL, C.amber, 8); T('② 实际比假设多：' + legs + ' − ' + (2 * heads) + ' = ' + extra + '（只）', 56, sy + 62, 12, C.amber, 'left');
  box(40, sy + 88, Math.min(W - 100, 460), 36, C.tealL, C.teal, 8); T('③ 每只兔比鸡多 2 只脚，兔 = ' + extra + ' ÷ 2 = ' + rAssume + '（只），鸡 = ' + heads + ' − ' + rAssume + ' = ' + (heads - rAssume) + '（只）', 56, sy + 106, 12, C.teal, 'left');
  $('fb').textContent = '鸡 ' + h + ' 只、兔 ' + r + ' 只：共 ' + heads + ' 个头、' + legs + ' 只脚；假设全是鸡，兔 = (' + legs + ' − ' + 2 * heads + ') ÷ 2 = ' + rAssume + ' 只。';
}
''',
    explain=dict(
        principle='鸡兔同笼问题：已知总头数和总脚数，求鸡、兔各几只。假设法：假设全是鸡，则脚数为 头数×2，比实际少算的脚数是 (实际脚数 − 头数×2)；每只兔比鸡多 2 只脚，所以兔的只数 = (实际脚数 − 2×头数) ÷ 2，鸡的只数 = 头数 − 兔的只数。也可以用方程：设兔 x 只，则 4x + 2(头数 − x) = 总脚数。',
        howto='拖动鸡和兔的只数滑杆，看画布上鸡、兔的数量与头、脚总数，并对照下方“假设全是鸡”的三步计算。',
        conclusion='假设法三步：假设全是鸡 → 算多出的脚数 → 除以 2 得兔的只数；也可以假设全是兔；鸡兔同笼问题也可以用列表法或方程解。',
        pitfall='每只兔比鸡多 2 只脚（4 − 2），不是 4 只；假设全是鸡时，多出的脚是“实际 − 假设”，不能反着减；最后鸡的只数 = 总头数 − 兔的只数；不要忘记检验头数和脚数。',
    ),
))
