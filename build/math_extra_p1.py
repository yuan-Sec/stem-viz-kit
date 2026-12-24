# -*- coding: utf-8 -*-
"""数学 · 补齐（三）：小学一年级至二年级 20 个缺单元（人教版）。"""
from math_primary_lib import ptool

TOOLS = []

# ───────── 一上 第二单元 位置 ─────────
TOOLS.append(ptool(
    path='数学/小学/上下前后左右位置实验室.html',
    title='上下前后左右位置实验室', topic='位置', difficulty='易', priority='B', cognitive='表征',
    desc='用方向按钮在座位表里移动小明，说出他的位置以及前后左右分别是谁',
    sub='小明坐在第几行第几列？他的前面、后面、左面、右面分别是谁？',
    stats=[('a', '小明的位置', '第2行第2列'), ('b', '前面', '—'), ('c', '后面', '—'), ('d', '左面 / 右面', '—')],
    controls=[('buttons', 'dir', '移动小明', [('up', '上'), ('down', '下'), ('left', '左'), ('right', '右')], 'up', 'grid-column:1/-1'),
              ('range', 'pos', '座位编号（从左到右、从上到下 0–8）', 0, 8, 1, 4)],
    script=r'''
const NAMES = ['小红', '小刚', '小丽', '小明', '小华', '小强', '小美', '小军', '小芳'];
function onBtn(g, v){
  if(g !== 'dir') return;
  let p = S.pos, r = Math.floor(p / 3), c = p % 3;
  if(v === 'up' && r > 0) p -= 3;
  if(v === 'down' && r < 2) p += 3;
  if(v === 'left' && c > 0) p -= 1;
  if(v === 'right' && c < 2) p += 1;
  $('c_pos').value = p;
}
function draw(){
  const W = clearBg();
  const gx = Math.min(W * 0.12, 90), gy = 74, cs = 86;
  const r = Math.floor(S.pos / 3), c = S.pos % 3;
  for(let i = 0; i < 3; i++){
    T('第' + (i + 1) + '行', gx - 10, gy + i * cs + cs / 2, 11, C.ink2, 'right');
    for(let j = 0; j < 3; j++){
      const x = gx + j * cs, y = gy + i * cs, k = i * 3 + j, on = k === S.pos;
      box(x + 4, y + 4, cs - 8, cs - 8, on ? C.blueL : '#f6f4ef', on ? C.blue : C.border, 8);
      T(NAMES[k], x + cs / 2, y + cs / 2, 13, on ? C.blueD : C.ink2, 'center', on);
    }
  }
  for(let j = 0; j < 3; j++) T('第' + (j + 1) + '列', gx + j * cs + cs / 2, gy + 3 * cs + 16, 11, C.ink2, 'center');
  T('↑ 上', gx + 1.5 * cs, gy - 22, 12, C.ink2, 'center');
  T('↓ 下', gx + 1.5 * cs, gy + 3 * cs + 38, 12, C.ink2, 'center');
  T('← 左', gx - 46, gy + 1.5 * cs, 12, C.ink2, 'center');
  T('右 →', gx + 3 * cs + 46, gy + 1.5 * cs, 12, C.ink2, 'center');
  const front = r > 0 ? NAMES[(r - 1) * 3 + c] : '无（第一排）';
  const back = r < 2 ? NAMES[(r + 1) * 3 + c] : '无（最后一排）';
  const left = c > 0 ? NAMES[r * 3 + c - 1] : '无';
  const right = c < 2 ? NAMES[r * 3 + c + 1] : '无';
  setStat('a', '第' + (r + 1) + '行第' + (c + 1) + '列', C.blue); setStat('b', front); setStat('c', back);
  setStat('d', '左：' + left + '　右：' + right, C.teal);
  $('fb').textContent = '小明在第' + (r + 1) + '行第' + (c + 1) + '列，前面是' + front + '，后面是' + back + '，左面是' + left + '，右面是' + right + '。';
}
''',
    explain=dict(
        principle='确定位置要用两个信息：第几行、第几列（或上下、前后、左右）。在座位表中一般先数列（从左往右），再数行（从前往后）；描述“谁在谁的哪一面”时，要先找准“参照物”。',
        howto='点击「上 / 下 / 左 / 右」按钮让小明在 3×3 座位表里移动（也可以拖座位编号滑杆），看上方读数和下方结论里小明的位置与前后左右的同学。',
        conclusion='说位置要说清“第几行第几列”；“前面/后面”与行有关，“左面/右面”与列有关；到了边界就没有对应方向的同学。',
        pitfall='“第几行”从前往后数，“第几列”从左往右数，不要数反；说“小红的右边是谁”要以小红为参照，不能以自己为参照；第一排前面没有人，不要凭空编一个。',
    ),
))

# ───────── 一上 第四单元 认识图形（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/认识立体图形实验室.html',
    title='认识立体图形实验室', topic='认识图形（一）', difficulty='易', priority='B', cognitive='分类',
    desc='点选长方体、正方体、圆柱、球和三棱柱，看它们的面、棱、顶点与能不能滚动',
    sub='为什么球可以到处滚，而长方体只能推着走？',
    stats=[('a', '图形名称', '长方体'), ('b', '面 / 棱 / 顶点', '—'), ('c', '能不能滚动', '—'), ('d', '生活实例', '—')],
    controls=[('buttons', 'shape', '选择立体图形', [('cuboid', '长方体'), ('cube', '正方体'), ('cyl', '圆柱'), ('sphere', '球'), ('prism', '三棱柱')], 'cuboid', 'grid-column:1/-1')],
    script=r'''
const INFO = {
  cuboid:{n:'长方体', f:'6 个面（长方形）、12 条棱、8 个顶点', roll:'不能滚动，只能推动', ex:'文具盒、冰箱、砖块'},
  cube:{n:'正方体', f:'6 个面（完全相同的正方形）、12 条棱、8 个顶点', roll:'不能滚动，只能推动', ex:'魔方、骰子、方糖'},
  cyl:{n:'圆柱', f:'2 个圆面 + 1 个曲面，没有顶点', roll:'放倒可以滚动，立着不能滚', ex:'易拉罐、水杯、圆柱形积木'},
  sphere:{n:'球', f:'1 个曲面，没有顶点', roll:'可以向各个方向滚动', ex:'皮球、地球仪、汤圆'},
  prism:{n:'三棱柱', f:'5 个面（2 个三角形 + 3 个长方形）、9 条棱、6 个顶点', roll:'不能滚动', ex:'三棱柱积木、帐篷'}
};
function draw(){
  const W = clearBg();
  const cx = Math.min(W * 0.3, 230), cy = 178;
  const s = S.shape, info = INFO[s];
  setStat('a', info.n, C.blue); setStat('b', info.f); setStat('c', info.roll, C.teal); setStat('d', info.ex);
  if(s === 'cuboid' || s === 'cube'){
    const w = s === 'cube' ? 110 : 140, h = s === 'cube' ? 110 : 78, d = 46;
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - w / 2, cy - h / 2); ctx.lineTo(cx + w / 2, cy - h / 2); ctx.lineTo(cx + w / 2, cy + h / 2); ctx.lineTo(cx - w / 2, cy + h / 2); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#cfe0ef'; ctx.beginPath(); ctx.moveTo(cx - w / 2, cy - h / 2); ctx.lineTo(cx - w / 2 + d, cy - h / 2 - d); ctx.lineTo(cx + w / 2 + d, cy - h / 2 - d); ctx.lineTo(cx + w / 2, cy - h / 2); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#b7cfe4'; ctx.beginPath(); ctx.moveTo(cx + w / 2, cy - h / 2); ctx.lineTo(cx + w / 2 + d, cy - h / 2 - d); ctx.lineTo(cx + w / 2 + d, cy + h / 2 - d); ctx.lineTo(cx + w / 2, cy + h / 2); ctx.closePath(); ctx.fill(); ctx.stroke();
    T('面', cx, cy, 12, C.blueD, 'center', true);
  } else if(s === 'cyl'){
    const w = 110, h = 150;
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - w / 2, cy - h / 2); ctx.lineTo(cx - w / 2, cy + h / 2);
    ctx.ellipse(cx, cy + h / 2, w / 2, 18, 0, Math.PI, 0, true);
    ctx.lineTo(cx + w / 2, cy - h / 2); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#e8f0f8'; ctx.beginPath(); ctx.ellipse(cx, cy - h / 2, w / 2, 18, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    T('圆面', cx, cy - h / 2, 11, C.blueD, 'center');
  } else if(s === 'sphere'){
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(cx, cy, 78, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,.65)'; ctx.beginPath(); ctx.ellipse(cx - 26, cy - 28, 20, 12, -0.6, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(42,92,143,.35)'; ctx.beginPath(); ctx.ellipse(cx, cy, 78, 24, 0, 0, Math.PI * 2); ctx.stroke();
    T('曲面', cx, cy + 44, 11, C.blueD, 'center');
  } else {
    ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx - 60, cy + 60); ctx.lineTo(cx + 60, cy + 60); ctx.lineTo(cx, cy - 56); ctx.closePath(); ctx.fill(); ctx.stroke();
    const dx = 46, dy = -28;
    ctx.fillStyle = '#cfe0ef'; ctx.beginPath(); ctx.moveTo(cx - 60, cy + 60); ctx.lineTo(cx - 60 + dx, cy + 60 + dy); ctx.lineTo(cx + dx, cy - 56 + dy); ctx.lineTo(cx, cy - 56); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#b7cfe4'; ctx.beginPath(); ctx.moveTo(cx + 60, cy + 60); ctx.lineTo(cx + 60 + dx, cy + 60 + dy); ctx.lineTo(cx + dx, cy - 56 + dy); ctx.lineTo(cx, cy - 56); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  // 右侧信息
  const rx = Math.max(W * 0.55, 360), rw = W - rx - 24;
  if(rw > 130){
    T(info.n, rx, 70, 18, C.blueD, 'left', true);
    T('面、棱、顶点：', rx, 108, 12, C.ink2);
    T(info.f, rx, 132, 12.5, C.ink);
    T('滚动：' + info.roll, rx, 164, 12.5, C.teal);
    T('生活实例：' + info.ex, rx, 196, 12.5, C.ink2);
    T('摸一摸：长方体、正方体有平平的面；', rx, 236, 11.5, C.ink3);
    T('圆柱、球有弯曲的面（曲面）。', rx, 258, 11.5, C.ink3);
  }
  $('fb').textContent = info.n + '：' + info.f + '；' + info.roll + '；如' + info.ex + '。';
}
''',
    explain=dict(
        principle='长方体、正方体、圆柱、球、三棱柱都是立体图形。长方体有 6 个面（一般都是长方形）、12 条棱、8 个顶点；正方体的 6 个面是完全相同的正方形；圆柱有两个圆面和一个曲面；球只有一个曲面。',
        howto='点选五种立体图形，看画布上的图形与右侧信息：面、棱、顶点的数量，能不能滚动，以及生活中的实例。',
        conclusion='平面围成的立体图形（长方体、正方体、三棱柱）有棱和顶点，不能滚动；有曲面的图形（圆柱、球）可以滚动，球能向任意方向滚动。',
        pitfall='正方体是特殊的长方体（长、宽、高都相等）；圆柱放倒才能滚，立着不能滚；球没有平平的面，也没有顶点；数棱和顶点时要按顺序数，不要漏数或重复。',
    ),
))

# ───────── 一上 第五单元 6~10 的认识和加减法 ─────────
TOOLS.append(ptool(
    path='数学/小学/6到10的认识与加减法实验室.html',
    title='6到10的认识与加减法实验室', topic='6~10的认识和加减法', difficulty='易', priority='A', cognitive='表征',
    desc='拖动两个数，看 6~10 的分与合以及对应的加法和减法算式',
    sub='6 可以分成几和几？6 + 2 = 8 还能想到哪两道减法算式？',
    stats=[('a', '数的组成', '6 = 2 + 4'), ('b', '算式', '6 + 2 = 8'), ('c', '结果', '8'), ('d', '说明', '—')],
    controls=[('buttons', 'mode', '内容', [('split', '分与合'), ('add', '加法'), ('sub', '减法')], 'split', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 1, 10, 1, 6),
              ('range', 'b', '数 b', 0, 9, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, m = S.mode;
  ctx.fillStyle = C.ink; ctx.textBaseline = 'middle';
  if(m === 'split'){
    const bb = Math.min(b, a), c = a - bb;
    setStat('a', a + ' = ' + bb + ' + ' + c, C.blue); setStat('b', '分与合', C.ink2); setStat('c', a + ' 可以分成 ' + bb + ' 和 ' + c, C.teal); setStat('d', '交换两个部分，合起来还是 ' + a);
    T(a + ' 可以分成 ' + bb + ' 和 ' + c, 30, 34, 15, C.blueD, 'left', true);
    const x0 = 70, y0 = 150, r = 15, gap = 40;
    for(let i = 0; i < a; i++){
      const x = x0 + i * gap, y = y0;
      dot(x, y, r, i < bb ? C.blue : C.teal);
      if(i === bb - 1 && c > 0){ seg(x + gap / 2, y - 34, x + gap / 2, y + 34, C.ink3, 1.5); }
    }
    T(bb + ' 个', x0 + Math.max(0, bb - 1) * gap / 2, y0 + 44, 12, C.blue, 'center', true);
    if(c > 0) T(c + ' 个', x0 + bb * gap + (c - 1) * gap / 2, y0 + 44, 12, C.teal, 'center', true);
    // 分与合树
    const bx = Math.min(W * 0.62, 470), by = 90;
    T('分与合', bx, by - 24, 12, C.ink2, 'left');
    T(a + '', bx + 60, by, 20, C.blueD, 'center', true);
    seg(bx + 60, by + 16, bx + 20, by + 60, C.ink3, 1.5); seg(bx + 60, by + 16, bx + 100, by + 60, C.ink3, 1.5);
    T(bb + '', bx + 20, by + 78, 18, C.teal, 'center', true); T(c + '', bx + 100, by + 78, 18, C.teal, 'center', true);
  } else if(m === 'add'){
    const sum = a + b;
    setStat('a', '加法', C.ink2); setStat('b', a + ' + ' + b + ' = ' + sum, C.blue); setStat('c', sum + '', C.teal); setStat('d', '把 a 和 b 合起来用加法');
    T(a + ' + ' + b + ' = ' + sum, 30, 34, 18, C.blueD, 'left', true);
    const x0 = 60, y0 = 130, gap = Math.min(38, (W - 140) / Math.max(sum, 1));
    for(let i = 0; i < a; i++) dot(x0 + i * gap, y0, 14, C.blue);
    T('+', x0 + a * gap + 4, y0, 22, C.ink2, 'center', true);
    for(let i = 0; i < b; i++) dot(x0 + (a + 1) * gap + i * gap, y0, 14, C.amber);
    T('=' + sum, x0 + (sum + 2) * gap + 10, y0, 22, C.teal, 'left', true);
    T('a = ' + a + ' 个蓝点，b = ' + b + ' 个黄点，合起来一共 ' + sum + ' 个', 60, y0 + 60, 12.5, C.ink2);
  } else {
    const bb = Math.min(b, a), res = a - bb;
    setStat('a', '减法', C.ink2); setStat('b', a + ' − ' + bb + ' = ' + res, C.blue); setStat('c', res + '', C.teal); setStat('d', '从 a 里去掉 bb，用减法');
    T(a + ' − ' + bb + ' = ' + res, 30, 34, 18, C.blueD, 'left', true);
    const x0 = 60, y0 = 130, gap = Math.min(38, (W - 140) / Math.max(a, 1));
    for(let i = 0; i < a; i++){
      const on = i >= a - bb;
      dot(x0 + i * gap, y0, 14, on ? '#d8d5cc' : C.blue);
      if(on){ seg(x0 + i * gap - 8, y0 - 8, x0 + i * gap + 8, y0 + 8, C.red, 1.6); seg(x0 + i * gap + 8, y0 - 8, x0 + i * gap - 8, y0 + 8, C.red, 1.6); }
    }
    T('划掉 ' + bb + ' 个，还剩 ' + res + ' 个', 60, y0 + 60, 12.5, C.ink2);
  }
  $('fb').textContent = m === 'split' ? a + ' 可以分成 ' + Math.min(b, a) + ' 和 ' + (a - Math.min(b, a)) + '。' : m === 'add' ? a + ' + ' + b + ' = ' + (a + b) + '。' : a + ' − ' + Math.min(b, a) + ' = ' + (a - Math.min(b, a)) + '。';
}
''',
    explain=dict(
        principle='6~10 各数都可以分成两个数，也可以由两个数合成；分与合是 10 以内加减法的基础。把两个数合起来用加法，从总数里去掉一部分用减法；加减法互为逆运算。',
        howto='切换「分与合 / 加法 / 减法」，拖动数 a、数 b 滑杆，看点子的分合、划掉与算式结果。',
        conclusion='一个数可以有好几种分法（如 6 = 1+5 = 2+4 = 3+3）；加法表示“合起来”，减法表示“去掉一部分”；算减法可以想加法。',
        pitfall='“分与合”中两个部分交换位置结果不变，但不要漏掉 0；算减法时被减数要写在前，减数写在后；看图列式时要分清“一共”用加法，“还剩”用减法。',
    ),
))

# ───────── 一上 第六单元 11~20 各数的认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/11到20各数的认识实验室.html',
    title='11到20各数的认识实验室', topic='11~20各数的认识', difficulty='易', priority='B', cognitive='表征',
    desc='拖动数，看 1 捆小棒和单根小棒、计数器上的珠子，认识十位和个位',
    sub='15 里面的 1 表示什么？为什么 10 个一要捆成一捆？',
    stats=[('a', '数', '15'), ('b', '十位', '1'), ('c', '个位', '5'), ('d', '组成 / 读作', '1 个十和 5 个一，读作十五')],
    controls=[('range', 'n', '选择数（11~20）', 11, 20, 1, 15)],
    script=r'''
const CN = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
function draw(){
  const W = clearBg();
  const n = S.n, tens = Math.floor(n / 10), ones = n % 10;
  const read = n === 20 ? '二十' : '十' + CN[ones];
  setStat('a', n + '', C.blue); setStat('b', tens + '', C.blue); setStat('c', ones + '', C.teal);
  setStat('d', tens + ' 个十和 ' + ones + ' 个一，读作' + read);
  T(n + '：' + tens + ' 个十和 ' + ones + ' 个一', 28, 32, 15, C.blueD, 'left', true);
  // 小棒
  const bx = 50, by = 86;
  for(let t = 0; t < tens; t++){
    const x = bx + t * 78;
    box(x, by, 62, 96, C.amberL, C.amber, 8);
    for(let k = 0; k < 10; k++) seg(x + 8 + k * 4.8, by + 8, x + 8 + k * 4.8, by + 88, C.amber, 1.4);
    T('10 根', x + 31, by + 112, 11, C.amber, 'center');
  }
  const sx = bx + tens * 78 + 14;
  for(let k = 0; k < ones; k++) seg(sx + k * 10, by + 10, sx + k * 10, by + 90, C.teal, 4);
  if(ones > 0) T(ones + ' 根', sx + (ones - 1) * 5, by + 112, 11, C.teal, 'center');
  // 计数器
  const cx = Math.min(W * 0.66, 520), cy = 96;
  T('计数器', cx, cy - 18, 12, C.ink2, 'left');
  box(cx, cy, 170, 130, '#f6f4ef', C.ink2, 10);
  T('十位', cx + 48, cy + 148, 12, C.ink2, 'center'); T('个位', cx + 122, cy + 148, 12, C.ink2, 'center');
  seg(cx + 48, cy + 14, cx + 48, cy + 118, C.ink3, 3); seg(cx + 122, cy + 14, cx + 122, cy + 118, C.ink3, 3);
  for(let k = 0; k < tens; k++){ dot(cx + 48, cy + 106 - k * 22, 11, C.blue); }
  for(let k = 0; k < ones; k++){ dot(cx + 122, cy + 106 - k * 14, 8, C.teal); }
  T('十位上的 ' + tens + ' 表示 ' + (tens * 10) + '，个位上的 ' + ones + ' 表示 ' + ones, 28, 260, 12.5, C.ink2);
  T('10 个一 = 1 个十：满十进一', 28, 286, 12.5, C.ink3);
  $('fb').textContent = n + ' 由 ' + tens + ' 个十和 ' + ones + ' 个一组成，读作' + read + '；十位上的 ' + tens + ' 表示 ' + (tens * 10) + '。';
}
''',
    explain=dict(
        principle='11~20 各数都由 1 个十和几个一组成：十位上的数表示几个十，个位上的数表示几个一。10 个一是 1 个十（满十进一）。从右边起第一位是个位，第二位是十位。',
        howto='拖动滑杆在 11~20 之间切换，看小棒（1 捆是 10 根）和计数器上十位、个位的珠子数量，读出这个数。',
        conclusion='11~19 都是 1 个十和几个一；20 是 2 个十；十位上的 1 表示 10，个位上的数表示几个一。',
        pitfall='12 中的 1 在十位上表示 1 个十（即 10），不是 1；20 的个位是 0，0 表示一个也没有，不能省略不写；读数时 11 读作“十一”不读“一十一”。',
    ),
))

# ───────── 一下 第一单元 认识图形（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/认识平面图形实验室.html',
    title='认识平面图形实验室', topic='认识图形（二）', difficulty='易', priority='B', cognitive='分类',
    desc='点选长方形、正方形、三角形、圆和平行四边形，看边和角的特征',
    sub='长方形和正方形都有四条边，它们有什么不同？圆为什么没有角？',
    stats=[('a', '图形名称', '长方形'), ('b', '边的特征', '—'), ('c', '角的特征', '—'), ('d', '生活实例', '—')],
    controls=[('buttons', 'shape', '选择平面图形', [('rect', '长方形'), ('square', '正方形'), ('tri', '三角形'), ('circle', '圆'), ('para', '平行四边形')], 'rect', 'grid-column:1/-1')],
    script=r'''
const INFO = {
  rect:{n:'长方形', side:'4 条边，对边相等（2 条长、2 条宽）', ang:'4 个角，都是直角', ex:'课本封面、黑板面、门'},
  square:{n:'正方形', side:'4 条边，四条边都相等', ang:'4 个角，都是直角', ex:'方巾、魔方的一个面、方桌面'},
  tri:{n:'三角形', side:'3 条边，3 条边不一定相等', ang:'3 个角', ex:'红领巾、三角尺、屋顶'},
  circle:{n:'圆', side:'1 条曲线围成，没有直边', ang:'没有角', ex:'硬币、钟面、车轮'},
  para:{n:'平行四边形', side:'4 条边，对边平行且相等', ang:'4 个角，对角相等（不是直角）', ex:'伸缩门、停车位、七巧板'}
};
function draw(){
  const W = clearBg();
  const cx = Math.min(W * 0.3, 230), cy = 178, s = S.shape, info = INFO[s];
  setStat('a', info.n, C.blue); setStat('b', info.side); setStat('c', info.ang, C.teal); setStat('d', info.ex);
  ctx.fillStyle = C.blueL; ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
  if(s === 'rect'){ ctx.beginPath(); ctx.rect(cx - 80, cy - 50, 160, 100); ctx.fill(); ctx.stroke(); T('长', cx, cy + 64, 11, C.ink2, 'center'); T('宽', cx + 92, cy, 11, C.ink2, 'center'); }
  else if(s === 'square'){ ctx.beginPath(); ctx.rect(cx - 65, cy - 65, 130, 130); ctx.fill(); ctx.stroke(); }
  else if(s === 'tri'){ ctx.beginPath(); ctx.moveTo(cx - 80, cy + 55); ctx.lineTo(cx + 80, cy + 55); ctx.lineTo(cx - 10, cy - 70); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  else if(s === 'circle'){ ctx.beginPath(); ctx.arc(cx, cy, 72, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); seg(cx, cy, cx + 72, cy, C.ink3, 1.5); T('r', cx + 36, cy - 12, 11, C.ink2, 'center'); }
  else { ctx.beginPath(); ctx.moveTo(cx - 70, cy + 50); ctx.lineTo(cx + 40, cy + 50); ctx.lineTo(cx + 80, cy - 50); ctx.lineTo(cx - 30, cy - 50); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  const rx = Math.max(W * 0.55, 360), rw = W - rx - 24;
  if(rw > 130){
    T(info.n, rx, 66, 18, C.blueD, 'left', true);
    T('边：' + info.side, rx, 110, 12.5, C.ink);
    T('角：' + info.ang, rx, 142, 12.5, C.teal);
    T('生活实例：' + info.ex, rx, 174, 12.5, C.ink2);
    T('用 4 条边围成的是四边形；', rx, 220, 11.5, C.ink3);
    T('圆由一条曲线围成，没有角。', rx, 242, 11.5, C.ink3);
  }
  $('fb').textContent = info.n + '：' + info.side + '，' + info.ang + '；如' + info.ex + '。';
}
''',
    explain=dict(
        principle='长方形、正方形、三角形、圆、平行四边形都是平面图形。长方形对边相等、4 个直角；正方形 4 条边相等、4 个直角；三角形有 3 条边、3 个角；圆由一条曲线围成，没有角；平行四边形对边平行且相等。',
        howto='点选五种平面图形，看画布上的图形和右侧关于边、角与生活实例的说明。',
        conclusion='正方形是特殊的长方形（长和宽相等）；按边的条数可以把多边形分类；圆是曲线图形，没有直边和角。',
        pitfall='正方形是特殊的长方形，但长方形不一定是正方形；圆没有角，不要把它说成“1 个角”；平行四边形有 4 个角，但一般不是直角；三角形按角分有锐角、直角、钝角三角形。',
    ),
))

# ───────── 一下 第二单元 20 以内的退位减法 ─────────
TOOLS.append(ptool(
    path='数学/小学/20以内的退位减法实验室.html',
    title='20以内的退位减法实验室', topic='20以内的退位减法', difficulty='易', priority='A', cognitive='分析',
    desc='拖动被减数和减数，用“破十法”和“想加算减”算出十几减几的退位减法',
    sub='13 − 5 为什么可以先用 10 − 5？想加算减又怎么想？',
    stats=[('a', '算式', '13 − 5 = 8'), ('b', '破十法', '10 − 5 = 5，5 + 3 = 8'), ('c', '想加算减', '5 + 8 = 13'), ('d', '结果', '8')],
    controls=[('range', 'a', '被减数（11~18）', 11, 18, 1, 13),
              ('range', 'b', '减数（2~9，退位）', 2, 9, 1, 5)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b0 = S.b, b = Math.min(b0, a - 10), rest = a - 10, res = a - b;
  setStat('a', a + ' − ' + b + ' = ' + res, C.blue);
  setStat('b', '10 − ' + b + ' = ' + (10 - b) + '，' + (10 - b) + ' + ' + rest + ' = ' + res, C.teal);
  setStat('c', b + ' + ' + res + ' = ' + a, C.amber); setStat('d', res + '', C.blueD);
  T('破十法：把 ' + a + ' 分成 10 和 ' + rest + '，先用 10 减 ' + b, 28, 32, 13.5, C.blueD, 'left', true);
  // 10 根一捆 + rest 根
  const bx = 56, by = 86;
  box(bx, by, 70, 100, C.amberL, C.amber, 8);
  for(let k = 0; k < 10; k++){
    const x = bx + 9 + k * 5.6;
    const cut = k < b;
    seg(x, by + 8, x, by + 92, cut ? '#c9c5bb' : C.amber, 2.4);
    if(cut) seg(x - 4, by + 50, x + 4, by + 50, C.red, 1.4);
  }
  T('10 根', bx + 35, by + 116, 11, C.amber, 'center');
  for(let k = 0; k < rest; k++) seg(bx + 100 + k * 12, by + 10, bx + 100 + k * 12, by + 90, C.teal, 4);
  T(rest + ' 根', bx + 100 + Math.max(0, rest - 1) * 6, by + 116, 11, C.teal, 'center');
  T('从 10 根里划掉 ' + b + ' 根，剩下 ' + (10 - b) + ' 根', bx, by + 146, 12.5, C.ink2);
  T('再加上原来的 ' + rest + ' 根：' + (10 - b) + ' + ' + rest + ' = ' + res, bx, by + 170, 12.5, C.ink2);
  // 想加算减
  const rx = Math.max(W * 0.56, 400);
  if(W - rx > 140){
    T('想加算减', rx, 92, 13, C.ink, 'left', true);
    T('因为 ' + b + ' + ' + res + ' = ' + a, rx, 124, 13, C.amber, 'left', true);
    T('所以 ' + a + ' − ' + b + ' = ' + res, rx, 152, 13, C.blueD, 'left', true);
    T('十几减几（退位）：个位不够减，', rx, 194, 11.5, C.ink3);
    T('就从十位借 1 个十，10 减完再加个位。', rx, 216, 11.5, C.ink3);
  }
  $('fb').textContent = a + ' − ' + b + ' = ' + res + '：破十法 ' + (10 - b) + ' + ' + rest + ' = ' + res + '；想加算减 ' + b + ' + ' + res + ' = ' + a + '。';
}
''',
    explain=dict(
        principle='20 以内的退位减法：当被减数的个位不够减时，把十几分成 10 和几，先用 10 减去减数，再把剩下的数和个位上的数相加（破十法）；也可以用“想加算减”：想“减数 + 几 = 被减数”。',
        howto='拖动被减数（11~18）和减数（2~9）滑杆，看小棒图上从 10 根里划掉减数、再把剩下的与单根相加，以及右侧的“想加算减”。',
        conclusion='十几减几（退位）可以用破十法：10 − 减数 + 个位数；也可以想对应的加法算式；两种方法结果相同。',
        pitfall='破十法是用 10 去减，不是用个位数去减；减数大于被减数的个位数时才是退位减法；算完可以用加法验算（差 + 减数 = 被减数）；“十几减 9”等要熟练到脱口而出。',
    ),
))

# ───────── 一下 第三单元 分类与整理 ─────────
TOOLS.append(ptool(
    path='数学/小学/分类与整理实验室.html',
    title='分类与整理实验室', topic='分类与整理', difficulty='易', priority='B', cognitive='分类',
    desc='把同一堆图形按形状或颜色分类，数出每类有几个并比较多少',
    sub='同样一堆图形，为什么按形状分和按颜色分的结果不一样？',
    stats=[('a', '分类标准', '按形状分'), ('b', '类别数', '3 类'), ('c', '各类数量', '圆 4、三角 4、正方 4'), ('d', '结论', '—')],
    controls=[('buttons', 'by', '分类标准', [('shape', '按形状分'), ('color', '按颜色分')], 'shape', 'grid-column:1/-1'),
              ('range', 'k', '高亮第几类', 0, 2, 1, 0)],
    script=r'''
const SHAPES = ['圆', '三角形', '正方形'], COLORS = ['红色', '蓝色'], CFILL = ['#f6d5d5', '#d5e3f2'], CSTROKE = ['#b84040', '#2a5c8f'];
function draw(){
  const W = clearBg();
  const by = S.by, groups = by === 'shape' ? SHAPES : COLORS;
  const counts = by === 'shape' ? [4, 4, 4] : [6, 6];
  const g = Math.min(S.k, groups.length - 1);
  setStat('a', by === 'shape' ? '按形状分' : '按颜色分', C.blue);
  setStat('b', groups.length + ' 类'); setStat('c', groups.map((n, i) => n + ' ' + counts[i]).join('、'));
  setStat('d', counts.every(v => v === counts[0]) ? '每类同样多' : '最多的是' + groups[counts.indexOf(Math.max(...counts))], C.teal);
  T('12 个图形（3 种形状 × 2 种颜色，每种 2 个）', 28, 26, 12.5, C.ink2);
  // 散落的 12 个图形
  for(let i = 0; i < 12; i++){
    const sh = i % 3, co = Math.floor(i / 6), x = 56 + (i % 6) * 92 + (co ? 24 : 0), y = 76 + Math.floor(i / 6) * 62 + (i % 2) * 8;
    ctx.fillStyle = CFILL[co]; ctx.strokeStyle = CSTROKE[co]; ctx.lineWidth = 1.8;
    ctx.beginPath();
    if(sh === 0) ctx.arc(x, y, 15, 0, Math.PI * 2);
    else if(sh === 1){ ctx.moveTo(x, y - 16); ctx.lineTo(x + 16, y + 13); ctx.lineTo(x - 16, y + 13); ctx.closePath(); }
    else ctx.rect(x - 14, y - 14, 28, 28);
    ctx.fill(); ctx.stroke();
  }
  // 分类结果
  const ty = 218, tw = Math.min((W - 80) / groups.length, 150);
  groups.forEach((nm, i) => {
    const x = 40 + i * tw, on = i === g;
    box(x + 4, ty, tw - 10, 84, on ? C.blueL : '#f6f4ef', on ? C.blue : C.border, 8);
    T(nm, x + tw / 2 - 1, ty + 22, 12.5, on ? C.blueD : C.ink2, 'center', true);
    T(counts[i] + ' 个', x + tw / 2 - 1, ty + 52, 16, on ? C.blue : C.ink, 'center', true);
    T(by === 'shape' ? '形状相同' : '颜色相同', x + tw / 2 - 1, ty + 72, 10.5, C.ink3, 'center');
  });
  $('fb').textContent = '按' + (by === 'shape' ? '形状' : '颜色') + '分成 ' + groups.length + ' 类：' + groups.map((n, i) => n + ' ' + counts[i] + ' 个').join('，') + '；分类标准不同，分类的结果也可能不同。';
}
''',
    explain=dict(
        principle='分类与整理：先确定分类标准（按什么分），再把物体按标准分成若干类，最后数出每类有多少个。分类标准不同，分类的结果可能不同，但总数不变。',
        howto='点选「按形状分 / 按颜色分」切换分类标准，拖动「高亮第几类」滑杆看对应类别的数量；同一堆图形按两种标准分别数一数。',
        conclusion='按形状分可以分成圆、三角形、正方形三类各 4 个；按颜色分可以分成红色、蓝色两类各 6 个；无论怎么分，总数都是 12 个。',
        pitfall='分类时每个图形只能属于一类，不能重复也不能漏掉；分类标准一旦确定，就要按同一标准分到底；“分的结果不同”不代表“总数变了”。',
    ),
))

# ───────── 一下 第四单元 100 以内数的认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/100以内数的认识实验室.html',
    title='100以内数的认识实验室', topic='100以内数的认识', difficulty='易', priority='A', cognitive='表征',
    desc='拖动数，看小棒、计数器和数轴，认识 100 以内的数位与组成',
    sub='47 里面的 4 在十位上表示多少？和 47 相邻的两个数是谁？',
    stats=[('a', '数', '47'), ('b', '十位 / 个位', '4 / 7'), ('c', '组成', '4 个十和 7 个一'), ('d', '相邻数', '46 和 48')],
    controls=[('range', 'n', '选择数（1~100）', 1, 100, 1, 47)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, tens = Math.floor(n / 10), ones = n % 10;
  setStat('a', n + '', C.blue); setStat('b', tens + ' / ' + ones, C.blue);
  setStat('c', tens + ' 个十和 ' + ones + ' 个一', C.teal);
  setStat('d', (n > 1 ? (n - 1) : '—') + ' 和 ' + (n < 100 ? (n + 1) : '—'));
  T(n + ' = ' + tens + ' × 10 + ' + ones, 28, 30, 15, C.blueD, 'left', true);
  // 小棒（最多 10 捆）
  const bx = 40, by = 66;
  for(let t = 0; t < tens; t++){
    const x = bx + (t % 5) * 52, y = by + Math.floor(t / 5) * 74;
    box(x, y, 42, 58, C.amberL, C.amber, 6);
    for(let k = 0; k < 10; k++) seg(x + 5 + k * 3.5, y + 5, x + 5 + k * 3.5, y + 53, C.amber, 1.1);
  }
  const sx = bx + 5 * 52 + 14, sy = by;
  for(let k = 0; k < ones; k++) seg(sx + k * 11, sy + 6, sx + k * 11, sy + 54, C.teal, 4);
  T(tens + ' 捆（每捆 10 根）', bx, by + (tens > 5 ? 152 : 78), 11, C.amber, 'left');
  if(ones > 0) T(ones + ' 根', sx, sy + 70, 11, C.teal, 'left');
  // 数轴 0~100
  const lx0 = 50, lx1 = W - 50, ly = 290;
  seg(lx0, ly, lx1, ly, C.ink2, 2);
  for(let i = 0; i <= 10; i++){
    const x = lx0 + (lx1 - lx0) * i / 10;
    seg(x, ly - 5, x, ly + 5, C.ink3, 1.2);
    T(i * 10 + '', x, ly + 16, 10, C.ink3, 'center');
  }
  const px = lx0 + (lx1 - lx0) * n / 100;
  dot(px, ly, 7, C.blue); T(n + '', px, ly - 18, 12, C.blueD, 'center', true);
  T('十位上的 ' + tens + ' 表示 ' + (tens * 10) + '，个位上的 ' + ones + ' 表示 ' + ones, 28, 246, 12.5, C.ink2);
  $('fb').textContent = n + ' 由 ' + tens + ' 个十和 ' + ones + ' 个一组成；十位上是 ' + tens + '，个位上是 ' + ones + '；相邻的数是 ' + (n - 1) + ' 和 ' + (n + 1) + '。';
}
''',
    explain=dict(
        principle='100 以内的数由几个十和几个一组成：十位上的数表示几个十，个位上的数表示几个一。10 个一是 1 个十，10 个十是 1 个百（100）。数位顺序：从右边起第一位是个位，第二位是十位，第三位是百位。',
        howto='拖动滑杆在 1~100 之间选数，看小棒（每捆 10 根）和数轴上点的位置，读十位、个位与组成。',
        conclusion='一个两位数 = 十位数字 × 10 + 个位数字；100 是三位数，百位上是 1，十位和个位都是 0；相邻的两个数相差 1。',
        pitfall='47 中的 4 表示 4 个十（40），不是 4；读数时十位是几就读“几十”，个位是几就读“几”；100 的十位和个位都是 0，不能读成“一百零”；比较大小先比十位，十位相同再比个位。',
    ),
))

# ───────── 二上 第一单元 长度单位 ─────────
TOOLS.append(ptool(
    path='数学/小学/长度单位与测量实验室.html',
    title='长度单位与测量实验室', topic='长度单位', difficulty='易', priority='B', cognitive='表征',
    desc='用直尺量一量，认识厘米和米，知道 1 米 = 100 厘米',
    sub='量一支铅笔用什么单位？量教室的长又用什么单位？',
    stats=[('a', '测量结果', '8 厘米'), ('b', '使用的单位', '厘米（cm）'), ('c', '换算', '1 米 = 100 厘米'), ('d', '说明', '—')],
    controls=[('buttons', 'unit', '单位', [('cm', '厘米（cm）'), ('m', '米（m）')], 'cm', 'grid-column:1/-1'),
              ('range', 'len', '物体长度（厘米数）', 1, 15, 1, 8)],
    script=r'''
function draw(){
  const W = clearBg();
  const len = S.len, isM = S.unit === 'm';
  if(!isM){
    setStat('a', len + ' 厘米'); setStat('b', '厘米（cm）'); setStat('c', '1 米 = 100 厘米');
    setStat('d', len < 5 ? '较短的物体用厘米作单位' : '用直尺量，从 0 刻度开始');
    T('用直尺量一量：从 0 刻度开始，到 ' + len + ' 厘米', 28, 30, 13, C.blueD, 'left', true);
    const x0 = 50, x1 = W - 50, y0 = 160, cm = (x1 - x0) / 15;
    box(x0 - 12, y0 - 30, x1 - x0 + 24, 74, '#f6f4ef', C.ink2, 6);
    seg(x0, y0, x1, y0, C.ink2, 1.6);
    for(let i = 0; i <= 15; i++){
      const x = x0 + i * cm;
      seg(x, y0, x, y0 + (i % 5 === 0 ? 18 : 11), C.ink2, i % 5 === 0 ? 1.6 : 1);
      T(i + '', x, y0 + 32, 10, C.ink2, 'center');
    }
    T('cm', x1 - 6, y0 - 14, 11, C.ink3, 'right');
    // 铅笔
    const py = y0 - 34, plen = len * cm;
    box(x0, py - 9, plen, 18, C.amberL, C.amber, 4);
    ctx.fillStyle = C.amber; ctx.beginPath(); ctx.moveTo(x0 + plen, py - 9); ctx.lineTo(x0 + plen + 20, py); ctx.lineTo(x0 + plen, py + 9); ctx.closePath(); ctx.fill();
    T(len + ' cm', x0 + plen / 2, py - 22, 12, C.amber, 'center', true);
    T('1 厘米有多长？大约一个手指甲的宽度。', 28, 250, 12, C.ink2);
    T('测量时尺子要放平，物体的一端对准 0 刻度。', 28, 274, 12, C.ink3);
    $('fb').textContent = '物体长 ' + len + ' 厘米；量较短的物体用厘米（cm）作单位，从 0 刻度量起。';
  } else {
    setStat('a', len + ' 米'); setStat('b', '米（m）'); setStat('c', len + ' 米 = ' + (len * 100) + ' 厘米');
    setStat('d', '量较长的距离用米作单位');
    T('1 米有多长？两手张开大约 1 米', 28, 30, 13, C.blueD, 'left', true);
    const x0 = 50, x1 = W - 50, y0 = 120, m = (x1 - x0) / 5;
    // 1 米尺
    box(x0, y0, x1 - x0, 44, C.amberL, C.amber, 6);
    for(let i = 0; i <= 50; i++){ const x = x0 + (x1 - x0) * i / 50; seg(x, y0, x, y0 + (i % 10 === 0 ? 18 : 9), C.amber, 1); }
    for(let i = 0; i <= 5; i++) T(i + ' 米', x0 + i * m, y0 + 32, 11, C.amber, 'center');
    T('1 米 = 100 厘米', 28, 206, 16, C.teal, 'left', true);
    T(len + ' 米 = ' + (len * 100) + ' 厘米', 28, 240, 13, C.ink2);
    T('量操场、教室的长用米作单位；量铅笔、橡皮用厘米作单位。', 28, 278, 12, C.ink3);
    $('fb').textContent = len + ' 米 = ' + (len * 100) + ' 厘米；1 米 = 100 厘米，量较长的物体用米作单位。';
  }
}
''',
    explain=dict(
        principle='常用的长度单位有厘米（cm）和米（m），1 米 = 100 厘米。测量物体长度时，把物体的一端对准直尺的 0 刻度，另一端对着几就是几厘米。量较短的物体用厘米作单位，量较长的距离用米作单位。',
        howto='切换「厘米 / 米」，拖动长度滑杆，看直尺上的铅笔长度（厘米）或米尺上的长度，并读换算结果。',
        conclusion='1 米 = 100 厘米；用尺子量长度要从 0 刻度开始；选择单位要结合物体长短：铅笔、橡皮用厘米，教室、操场用米。',
        pitfall='测量时物体一端没有对准 0 刻度，读出的数要减去起点刻度；不是从尺子边缘量起，而是从 0 刻度线量起；1 米 = 100 厘米，不是 10 厘米；填单位时要联系生活实际。',
    ),
))

# ───────── 二上 第三单元 角的初步认识 ─────────
TOOLS.append(ptool(
    path='数学/小学/角的初步认识实验室.html',
    title='角的初步认识实验室', topic='角的初步认识', difficulty='易', priority='B', cognitive='分类',
    desc='拖动角度，认识锐角、直角、钝角，知道角有一个顶点和两条边',
    sub='怎样判断一个角是锐角、直角还是钝角？',
    stats=[('a', '角的类型', '锐角'), ('b', '角的度数', '60°'), ('c', '与直角比较', '比直角小'), ('d', '角的组成', '1 个顶点、2 条边')],
    controls=[('buttons', 'type', '快速选择', [('acute', '锐角'), ('right', '直角'), ('obtuse', '钝角')], 'acute', 'grid-column:1/-1'),
              ('range', 'ang', '角的度数', 10, 170, 5, 60, '°')],
    script=r'''
function onBtn(g, v){ if(g === 'type'){ $('c_ang').value = v === 'acute' ? 50 : v === 'right' ? 90 : 130; } }
function draw(){
  const W = clearBg();
  const ang = S.ang, rad = ang * Math.PI / 180;
  const vx = Math.min(W * 0.3, 230), vy = 250, len = Math.min(W * 0.36, 240);
  const type = ang < 90 ? '锐角' : ang === 90 ? '直角' : '钝角';
  const cmp = ang < 90 ? '比直角小' : ang === 90 ? '等于直角' : '比直角大';
  setStat('a', type, C.blue); setStat('b', ang + '°', C.blue); setStat('c', cmp, C.teal); setStat('d', '1 个顶点、2 条边');
  // 两条边
  seg(vx, vy, vx + len, vy, C.ink, 3);
  seg(vx, vy, vx + len * Math.cos(rad), vy - len * Math.sin(rad), C.ink, 3);
  // 角弧
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.4;
  ctx.beginPath(); ctx.arc(vx, vy, 58, -rad, 0); ctx.stroke();
  T(ang + '°', vx + Math.cos(rad / 2) * 88, vy - Math.sin(rad / 2) * 88, 14, C.blueD, 'center', true);
  dot(vx, vy, 5, C.ink);
  T('顶点', vx - 8, vy + 20, 11, C.ink2, 'right'); T('边', vx + len - 12, vy + 18, 11, C.ink2, 'center');
  T('边', vx + len * 0.55 * Math.cos(rad) + 14, vy - len * 0.55 * Math.sin(rad) - 10, 11, C.ink2, 'left');
  if(ang === 90){ ctx.strokeStyle = C.teal; ctx.lineWidth = 2; ctx.strokeRect(vx, vy - 22, 22, 22); }
  // 直角三角尺对比
  const rx = Math.max(W * 0.58, 380), ry = 120;
  if(W - rx > 150){
    T('和三角尺上的直角比一比', rx, ry - 28, 12.5, C.ink2);
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(rx, ry + 110); ctx.lineTo(rx + 120, ry + 110); ctx.lineTo(rx, ry); ctx.closePath(); ctx.stroke();
    ctx.strokeStyle = C.teal; ctx.strokeRect(rx, ry + 88, 22, 22);
    T('直角 = 90°', rx + 60, ry + 130, 11.5, C.teal, 'center', true);
    T('锐角 < 90°', rx + 150, ry + 40, 11.5, C.blue, 'left');
    T('钝角 > 90°', rx + 150, ry + 66, 11.5, C.amber, 'left');
    T('角的大小只与两条边张开的', rx + 150, ry + 98, 11, C.ink3, 'left');
    T('程度有关，与边的长短无关。', rx + 150, ry + 118, 11, C.ink3, 'left');
  }
  $('fb').textContent = '这是一个' + type + '（' + ang + '°），' + cmp + '；角由一个顶点和两条边组成，角的大小与边的长短无关。';
}
''',
    explain=dict(
        principle='角由一个顶点和两条边组成。角的大小与两条边张开的程度有关，与边的长短无关。三角尺上有一个角是直角（90°）；比直角小的角叫锐角，比直角大的角叫钝角。',
        howto='点选「锐角 / 直角 / 钝角」快速切换，或拖动角度滑杆，看角弧与度数的变化，并与右侧的三角尺直角比较。',
        conclusion='锐角 < 直角（90°）< 钝角；判断一个角是不是直角，可以用三角尺上的直角去比一比；角的大小只看张口大小。',
        pitfall='角的大小与边画得长短无关，不要把边画得长就当成角大；直角是 90°，不是“看起来方方的”；用三角尺比直角时，顶点要对准角的顶点，一条边要对齐。',
    ),
))

# ───────── 二上 第五单元 观察物体（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/观察物体一实验室.html',
    title='观察物体一实验室', topic='观察物体（一）', difficulty='易', priority='B', cognitive='表征',
    desc='从正面、侧面、上面观察同一组小正方体，看看到的图形有什么不同',
    sub='同一个物体，为什么从不同位置看到的形状不一样？',
    stats=[('a', '观察位置', '正面'), ('b', '看到的形状', '—'), ('c', '小正方形个数', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'view', '观察位置', [('front', '正面'), ('side', '侧面'), ('top', '上面')], 'front', 'grid-column:1/-1'),
              ('range', 'p', '最高的层数 p', 1, 3, 1, 2)],
    script=r'''
function draw(){
  const W = clearBg();
  const p = S.p, HGT = [[p, 1], [1, 0]];
  const cs = 26, ox = Math.min(W * 0.22, 170), oy = 216;
  const iso = (i, j, k) => [ox + (i - j) * cs * 0.87, oy + (i + j) * cs * 0.5 - k * cs];
  for(let i = 0; i < 2; i++) for(let j = 0; j < 2; j++) for(let k = 0; k < HGT[i][j]; k++){
    const face = (pts, fill) => { ctx.fillStyle = fill; ctx.beginPath(); pts.forEach((q, idx) => idx ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.fill(); ctx.strokeStyle = C.ink2; ctx.lineWidth = 1; ctx.stroke(); };
    face([iso(i, j + 1, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i, j + 1, k)], '#dbe7f3');
    face([iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i + 1, j + 1, k), iso(i + 1, j, k)], '#b9cfe4');
    face([iso(i, j, k + 1), iso(i + 1, j, k + 1), iso(i + 1, j + 1, k + 1), iso(i, j + 1, k + 1)], '#f4f8fc');
  }
  T('立体图形', ox - 30, 48, 12, C.ink2, 'left');
  const vx = W * 0.56, vy = 90;
  T({front: '从正面看', side: '从侧面看', top: '从上面看'}[S.view], vx, 54, 13, C.blueD, 'left', true);
  let cnt = 0, desc = '';
  if(S.view === 'front' || S.view === 'side'){
    const hs = S.view === 'front' ? [Math.max(HGT[0][0], HGT[1][0]), Math.max(HGT[0][1], HGT[1][1])] : [Math.max(...HGT[0]), Math.max(...HGT[1])];
    const maxH = Math.max(...hs);
    hs.forEach((h, c) => {
      for(let k = 0; k < h; k++){ box(vx + c * 36, vy + (maxH - 1 - k) * 36, 36, 36, C.blueL, C.blue, 2); }
      cnt += h;
    });
    desc = '两列高度分别为 ' + hs.join('、') + '，共 ' + hs.filter(x => x > 0).length + ' 列';
  } else {
    for(let i = 0; i < 2; i++) for(let j = 0; j < 2; j++){
      if(HGT[i][j] > 0){ box(vx + j * 36, vy + i * 36, 36, 36, C.tealL, C.teal, 2); cnt++; }
      else box(vx + j * 36, vy + i * 36, 36, 36, '#f6f4ef', C.border, 2);
    }
    desc = '底面占 ' + cnt + ' 个位置（共 2×2 格）';
  }
  setStat('a', {front: '正面', side: '侧面', top: '上面'}[S.view], C.blue);
  setStat('b', desc); setStat('c', cnt + ' 个'); setStat('d', '从不同位置观察，看到的图形可能不同');
  T('从不同位置观察同一个物体，看到的形状可能不同。', 28, H - 24, 12, C.ink2);
  $('fb').textContent = '从' + {front: '正面', side: '侧面', top: '上面'}[S.view] + '看：' + desc + '，一共看到 ' + cnt + ' 个小正方形。';
}
''',
    explain=dict(
        principle='从不同的位置观察同一个物体，看到的形状可能是不同的。正面、侧面、上面分别是从前、从侧、从上正对着物体看得到的平面图形。',
        howto='点选「正面 / 侧面 / 上面」，再拖动最高层数滑杆改变立体图形，看右侧对应视图里小正方形的排列与个数。',
        conclusion='同一个由小正方体搭成的物体，从正面、侧面、上面看到的图形不一定相同；观察时要正对着物体的那个面。',
        pitfall='观察物体时视线要正对观察的面，不能斜着看；被挡住的部分看不到，不要凭想象多画；从上面看到的图形反映底面的位置，不是立体图本身。',
    ),
))

# ───────── 二上 第六单元 表内乘法（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/表内乘法二实验室.html',
    title='表内乘法二实验室', topic='表内乘法（二）', difficulty='易', priority='A', cognitive='归纳',
    desc='点选 7、8、9 的乘法口诀，拖动乘数看点子图与口诀，发现积的变化规律',
    sub='9 的乘法口诀有什么好记的规律？',
    stats=[('a', '算式', '7 × 6 = 42'), ('b', '乘法口诀', '六七四十二'), ('c', '结果', '42'), ('d', '规律', '—')],
    controls=[('buttons', 'table', '口诀表', [('7', '7 的乘法口诀'), ('8', '8 的乘法口诀'), ('9', '9 的乘法口诀')], '7', 'grid-column:1/-1'),
              ('range', 'n', '乘数 n', 1, 9, 1, 6)],
    script=r'''
const CN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
const BIG = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九', '二十', '二十一', '二十二', '二十三', '二十四', '二十五', '二十六', '二十七', '二十八', '二十九', '三十', '三十一', '三十二', '三十三', '三十四', '三十五', '三十六', '三十七', '三十八', '三十九', '四十', '四十一', '四十二', '四十三', '四十四', '四十五', '四十六', '四十七', '四十八', '四十九', '五十', '五十一', '五十二', '五十三', '五十四', '五十五', '五十六', '五十七', '五十八', '五十九', '六十', '六十一', '六十二', '六十三', '六十四', '六十五', '六十六', '六十七', '六十八', '六十九', '七十', '七十一', '七十二', '七十三', '七十四', '七十五', '七十六', '七十七', '七十八', '七十九', '八十', '八十一'];
function chant(t, n){
  const p = t * n;
  if(p < 10) return CN[n] + CN[t] + '得' + CN[p];
  return CN[n] + CN[t] + BIG[p];
}
function draw(){
  const W = clearBg();
  const t = +S.table, n = S.n, p = t * n;
  setStat('a', t + ' × ' + n + ' = ' + p, C.blue); setStat('b', chant(t, n), C.teal); setStat('c', p + '', C.blueD);
  setStat('d', n === 1 ? '1 个 ' + t + ' 是 ' + t : '每多 1 个 ' + t + '，积就增加 ' + t, C.ink2);
  T(chant(t, n), 28, 34, 18, C.blueD, 'left', true);
  T(t + ' × ' + n + ' = ' + p, 28, 66, 14, C.teal, 'left', true);
  // 点子图：n 行，每行 t 个
  const x0 = 70, y0 = 100, gap = Math.min(30, (W - 160) / t);
  for(let r = 0; r < n; r++) for(let c = 0; c < t; c++){
    dot(x0 + c * gap, y0 + r * gap, Math.min(9, gap * 0.32), r % 2 ? C.amber : C.blue);
  }
  T(n + ' 个 ' + t, x0 + (t - 1) * gap / 2, y0 - 16, 12, C.ink2, 'center');
  // 右侧：口诀表
  const rx = Math.max(W * 0.56, 400);
  if(W - rx > 130){
    T(t + ' 的乘法口诀', rx, 90, 13, C.ink, 'left', true);
    for(let i = 1; i <= 9; i++){
      const on = i === n;
      T(chant(t, i), rx, 118 + (i - 1) * 22, on ? 13 : 11.5, on ? C.blue : C.ink2, 'left', on);
    }
  }
  $('fb').textContent = t + ' × ' + n + ' = ' + p + '，口诀：' + chant(t, n) + '。';
}
''',
    explain=dict(
        principle='7、8、9 的乘法口诀各有 9 句（从“一七得七”到“七九六十三”等），每句口诀可以写出两道乘法算式和两道除法算式（乘数相同的除外）。相邻两句口诀的积相差对应的乘数。',
        howto='点选 7、8、9 的乘法口诀表，拖动乘数 n 滑杆，看点子图（n 行、每行 7/8/9 个）与口诀、积的读数。',
        conclusion='求几个相同加数的和用乘法；积随乘数增大而增大，每增加 1 个乘数，积增加 7（或 8、9）；9 的乘法口诀积的十位比乘数少 1，十位与个位数字之和是 9。',
        pitfall='“七八五十六”不要与“七九六十三”记混；乘数相同的口诀（如七七四十九）只能写出一道乘法算式；求“几个几”时不要与加法混淆，乘法是求相同加数和的简便运算。',
    ),
))

# ───────── 二上 第七单元 认识时间 ─────────
TOOLS.append(ptool(
    path='数学/小学/认识时间实验室.html',
    title='认识时间实验室', topic='认识时间', difficulty='易', priority='B', cognitive='表征',
    desc='拖动时针和分针，在钟面上读出时间，认识 1 时 = 60 分',
    sub='时针走过 3，分针指着 5，是几时几分？',
    stats=[('a', '读作', '3时25分'), ('b', '时针位置', '3 和 4 之间'), ('c', '分针位置', '指向 5（25 分）'), ('d', '换算', '1 时 = 60 分')],
    controls=[('range', 'h', '时针（1~12）', 1, 12, 1, 3),
              ('range', 'm', '分针（5 分为一格）', 0, 55, 5, 25)],
    script=r'''
function draw(){
  const W = clearBg();
  const h = S.h, m = S.m, cx = Math.min(W * 0.32, 240), cy = 176, r = 112;
  setStat('a', h + '时' + (m ? m + '分' : ''), C.blue);
  setStat('b', m === 0 ? '指向 ' + h : h + ' 和 ' + (h % 12 + 1) + ' 之间');
  setStat('c', m === 0 ? '指向 12（整时）' : '指向 ' + (m / 5) + '（' + m + ' 分）', C.teal);
  setStat('d', '1 时 = 60 分', C.ink2);
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  for(let i = 0; i < 60; i++){
    const a = i * Math.PI / 30, big = i % 5 === 0;
    seg(cx + Math.cos(a) * (r - (big ? 16 : 8)), cy + Math.sin(a) * (r - (big ? 16 : 8)), cx + Math.cos(a) * (r - 4), cy + Math.sin(a) * (r - 4), big ? C.ink2 : C.ink3, big ? 2 : 1);
  }
  for(let i = 1; i <= 12; i++){
    const a = i * Math.PI / 6 - Math.PI / 2;
    T(i + '', cx + Math.cos(a) * (r - 34), cy + Math.sin(a) * (r - 34), 15, C.ink, 'center', true);
  }
  // 分针、时针
  const ha = ((h % 12) + m / 60) * Math.PI / 6 - Math.PI / 2, ma = m * Math.PI / 30 - Math.PI / 2;
  seg(cx, cy, cx + Math.cos(ha) * 54, cy + Math.sin(ha) * 54, C.blue, 5);
  seg(cx, cy, cx + Math.cos(ma) * 86, cy + Math.sin(ma) * 86, C.teal, 3);
  dot(cx, cy, 5, C.ink);
  T('时针', cx - Math.cos(ha) * 62, cy - Math.sin(ha) * 62, 11, C.blue, 'center', true);
  T('分针', cx + Math.cos(ma) * 98, cy + Math.sin(ma) * 98, 11, C.teal, 'center', true);
  // 电子表
  const rx = Math.max(W * 0.58, 380);
  if(W - rx > 140){
    box(rx, 96, 170, 60, '#f6f4ef', C.ink2, 10);
    T((h < 10 ? '0' + h : h) + ':' + (m < 10 ? '0' + m : m), rx + 85, 126, 26, C.blueD, 'center', true);
    T(h + '时' + (m ? m + '分' : '整'), rx + 85, 180, 15, C.teal, 'center', true);
    T('分针走 1 小格是 1 分，', rx, 220, 11.5, C.ink3);
    T('走 1 大格是 5 分，走 1 圈是 60 分。', rx, 240, 11.5, C.ink3);
  }
  $('fb').textContent = '钟面时间 ' + h + '时' + (m ? m + '分' : '') + '：时针在' + (m === 0 ? '指向 ' + h : h + ' 和 ' + (h % 12 + 1) + ' 之间') + '，分针指向 ' + (m === 0 ? 12 : m / 5) + '。';
}
''',
    explain=dict(
        principle='钟面上有 12 个大格、60 个小格，每个大格里有 5 个小格。时针走 1 大格是 1 时，分针走 1 小格是 1 分、走 1 大格是 5 分、走 1 圈是 60 分。1 时 = 60 分。读时间时先看时针在哪两个数之间（取较小的数），再看分针指向几（乘 5）。',
        howto='拖动时针和分针滑杆，看钟面上指针的位置与电子表显示，读上方“读作”和时间。',
        conclusion='整时分针指向 12；几时几分，时针在几和几之间，分针从 12 起走过多少小格就是多少分；1 时 = 60 分。',
        pitfall='时针不是正好指向某个数，而是在两个数之间，要读小的那个数；分针指向 5 表示 25 分，不是 5 分；接近整时（如 3:55）时针很靠近 4，仍读 3 时 55 分；1 时 = 60 分，不是 100 分。',
    ),
))

# ───────── 二上 第八单元 数学广角——搭配（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/简单排列搭配实验室.html',
    title='简单排列搭配实验室', topic='数学广角——搭配（一）', difficulty='易', priority='B', cognitive='归纳',
    desc='用 1、2、3 中的两个数字组成两位数，按顺序列出所有结果，发现排列的规律',
    sub='用 1、2、3 能组成多少个没有重复数字的两位数？怎样不重不漏？',
    stats=[('a', '可选数字', '1、2、3'), ('b', '组成的两位数', '12、13、21、23、31、32'), ('c', '个数', '6 个'), ('d', '规律', '十位有 3 种选法，个位有 2 种：3×2 = 6')],
    controls=[('range', 'n', '可选数字个数（从 1、2、3 中取）', 2, 3, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const n = S.n, D = [1, 2, 3].slice(0, n), nums = [];
  D.forEach(a => D.forEach(b => { if(a !== b) nums.push('' + a + b); }));
  setStat('a', D.join('、'), C.blue); setStat('b', nums.join('、'), C.teal);
  setStat('c', nums.length + ' 个', C.blueD); setStat('d', n + ' × ' + (n - 1) + ' = ' + nums.length + '（十位 n 种，个位 n−1 种）');
  T('十位', 60, 46, 13, C.ink2, 'center', true); T('个位', 190, 46, 13, C.ink2, 'center', true);
  const y0 = 84, dy = 52;
  D.forEach((a, i) => {
    box(30, y0 + i * dy, 60, 38, C.blueL, C.blue, 8); T(a + '', 60, y0 + i * dy + 19, 16, C.blueD, 'center', true);
    let k = 0;
    D.forEach(b => {
      if(b === a) return;
      const yy = y0 + (i * (n - 1) + k) * dy * 0.98;
      seg(90, y0 + i * dy + 19, 160, yy + 19, C.ink3, 1.4);
      box(160, yy, 60, 38, C.tealL, C.teal, 8); T(b + '', 190, yy + 19, 16, C.teal, 'center', true);
      T('→ ' + a + b, 236, yy + 19, 13, C.blueD, 'left', true);
      k++;
    });
  });
  T('按十位上的数字分类，有顺序地写，就能不重复、不遗漏。', 28, H - 24, 12, C.ink2);
  $('fb').textContent = '用 ' + D.join('、') + ' 组成没有重复数字的两位数：' + nums.join('、') + '，共 ' + nums.length + ' 个。';
}
''',
    explain=dict(
        principle='排列：从 n 个不同数字中任取 2 个组成没有重复数字的两位数，十位有 n 种选法，个位有 (n−1) 种选法，一共有 n×(n−1) 个。按一定顺序（如先固定十位，再依次换个位）列举，可以做到不重复、不遗漏。',
        howto='拖动滑杆选择 2 个或 3 个数字，看画布上的树形图：每个十位数字对应哪几个个位数字，以及右侧列出的两位数。',
        conclusion='3 个数字可组成 6 个不同的两位数；有序思考、分类列举是解决排列问题的关键。',
        pitfall='两位数的十位不能是 0（本题数字 1、2、3 无此问题，但遇到 0 要排除）；“12 和 21”是两个不同的两位数；列举时要有顺序，想到一个写一个容易重复或遗漏。',
    ),
))

# ───────── 二下 第一单元 数据收集整理 ─────────
TOOLS.append(ptool(
    path='数学/小学/数据收集整理实验室.html',
    title='数据收集整理实验室', topic='数据收集整理', difficulty='易', priority='B', cognitive='归纳',
    desc='用画“正”字和条形图整理同学最喜欢的水果，比较多少并说出结论',
    sub='“正”字的一笔表示几票？哪种水果最受欢迎？',
    stats=[('a', '总票数', '20 票'), ('b', '当前水果', '香蕉'), ('c', '票数', '6 票'), ('d', '最多 / 最少', '苹果 / 梨')],
    controls=[('buttons', 'item', '选择水果', [('apple', '苹果'), ('banana', '香蕉'), ('orange', '橘子'), ('pear', '梨')], 'apple', 'grid-column:1/-1')],
    script=r'''
const NAMES = ['苹果', '香蕉', '橘子', '梨'], VOTES = [8, 6, 4, 2], KEYS = ['apple', 'banana', 'orange', 'pear'];
function draw(){
  const W = clearBg();
  const g = KEYS.indexOf(S.item), total = 20;
  setStat('a', total + ' 票', C.blue); setStat('b', NAMES[g], C.blue); setStat('c', VOTES[g] + ' 票', C.teal);
  setStat('d', '苹果（8 票）/ 梨（2 票）');
  T('二（1）班同学最喜欢的水果（每人选一种，共 20 人）', 28, 26, 12.5, C.ink2);
  const maxV = 8, x0 = 50, bw = W - 100, rowH = 50;
  NAMES.forEach((nm, i) => {
    const y = 62 + i * rowH, on = i === g;
    T(nm, x0, y + 18, 13, on ? C.blueD : C.ink2, 'left', on);
    // 正字（每 5 票一个“正”）
    let full = Math.floor(VOTES[i] / 5), rest = VOTES[i] % 5;
    for(let k = 0; k < full; k++) T('正', x0 + 62 + k * 34, y + 18, 19, on ? C.blue : C.ink2, 'left', on);
    for(let k = 0; k < rest; k++) seg(x0 + 68 + full * 34 + k * 6, y + 8, x0 + 68 + full * 34 + k * 6, y + 28, on ? C.blue : C.ink2, 2);
    // 条形
    const bx = x0 + 200, w = (bw - 200) * VOTES[i] / maxV;
    box(bx, y + 6, w, 24, on ? C.blue : '#d8d5cc', null, 4);
    T(VOTES[i] + ' 票', bx + w + 8, y + 18, 12, on ? C.blueD : C.ink2, 'left', true);
  });
  T('画“正”字：一画表示 1 票，一个“正”字 5 画表示 5 票。', 28, H - 24, 12, C.ink2);
  $('fb').textContent = NAMES[g] + '得 ' + VOTES[g] + ' 票，占总票数的 ' + (VOTES[g] / total * 100).toFixed(0) + '%；苹果最多（8 票），梨最少（2 票）。';
}
''',
    explain=dict(
        principle='收集数据可以用举手、投票、调查等方法；整理数据可以用画“正”字（一画 1 票，一个“正”字 5 画）、打勾或画表格；描述数据可以用条形图。数据整理后要数出总数、比较多少，并回答问题。',
        howto='点选苹果、香蕉、橘子、梨，看对应一行的“正”字、条形长度与票数；也可以自己数一数每行“正”字的笔画。',
        conclusion='画“正”字便于记录和统计；条形越长表示票数越多；从数据中可以看出最多（苹果 8 票）、最少（梨 2 票）以及相差多少。',
        pitfall='一个“正”字是 5 画不是 4 画；半成品“正”字要按实际笔画数数，不能直接算 5 票；画条形图时每一格表示的数量要相同；比较“多多少”用减法，不是看倍数。',
    ),
))

# ───────── 二下 第三单元 图形的运动（一） ─────────
TOOLS.append(ptool(
    path='数学/小学/图形的运动一实验室.html',
    title='图形的运动一实验室', topic='图形的运动（一）', difficulty='易', priority='B', cognitive='表征',
    desc='观察轴对称、平移和旋转三种运动，看图形运动时形状和大小是否改变',
    sub='推拉窗、风车、蝴蝶各属于哪种运动？',
    stats=[('a', '运动方式', '轴对称'), ('b', '形状和大小', '不变'), ('c', '关键特征', '—'), ('d', '生活实例', '—')],
    controls=[('buttons', 'mode', '运动方式', [('sym', '轴对称'), ('trans', '平移'), ('rot', '旋转')], 'sym', 'grid-column:1/-1'),
              ('range', 'p', '运动程度（对折 / 移动 / 转动）', 0, 100, 1, 50)],
    script=r'''
function house(cx, cy, s, fill, stroke){
  ctx.fillStyle = fill; ctx.strokeStyle = stroke; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx - 30 * s, cy); ctx.lineTo(cx + 30 * s, cy); ctx.lineTo(cx + 30 * s, cy + 40 * s); ctx.lineTo(cx - 30 * s, cy + 40 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx - 40 * s, cy); ctx.lineTo(cx, cy - 34 * s); ctx.lineTo(cx + 40 * s, cy); ctx.closePath(); ctx.fill(); ctx.stroke();
}
function draw(){
  const W = clearBg();
  const m = S.mode, p = S.p / 100;
  if(m === 'sym'){
    setStat('a', '轴对称', C.blue); setStat('b', '形状、大小不变', C.teal);
    setStat('c', '沿对称轴对折，两边完全重合'); setStat('d', '蝴蝶、窗花、剪刀');
    const ax = W / 2, cy = 150;
    seg(ax, 50, ax, 270, C.ink3, 1.6);
    for(let y = 60; y < 270; y += 14) seg(ax - 4, y, ax + 4, y, C.ink3, 1);
    // 左半边（完整）与右半边（镜像，按 p 淡入）
    house(ax - 60, cy, 1.5, C.blueL, C.blue);
    ctx.save(); ctx.translate(ax, 0); ctx.scale(1, 1); ctx.translate(-ax, 0);
    ctx.globalAlpha = 0.35 + p * 0.65;
    // 镜像绘制右半边：用 scale(-1,1) 围绕对称轴
    ctx.save(); ctx.translate(ax, 0); ctx.scale(-1, 1); ctx.translate(-ax, 0);
    house(ax - 60, cy, 1.5, C.tealL, C.teal);
    ctx.restore(); ctx.restore();
    T('沿虚线（对称轴）对折', 28, 40, 13, C.blueD, 'left', true);
    T('对称轴', ax + 10, 62, 11, C.ink2, 'left');
    T('左右两边形状、大小完全相同，只是方向相反。', 28, H - 24, 12, C.ink2);
    $('fb').textContent = '轴对称图形：沿对称轴对折后，两边能够完全重合；形状和大小不变，只是位置和方向改变。';
  } else if(m === 'trans'){
    setStat('a', '平移', C.blue); setStat('b', '形状、大小、方向都不变', C.teal);
    setStat('c', '沿直线移动，方向和形状不变'); setStat('d', '推拉窗、电梯、传送带');
    const y = 160, x0 = 80, x1 = 80 + p * (W - 240);
    ctx.globalAlpha = 0.3; house(x0, y, 1.4, C.blueL, C.blue); ctx.globalAlpha = 1;
    house(x1, y, 1.4, C.tealL, C.teal);
    arrow(ctx, x0 + 50, y + 70, x1 + 50, y + 70, C.amber, 2, 8);
    T('平移 ' + Math.round((x1 - x0) / 10) + ' 格', (x0 + x1) / 2 + 50, y + 92, 12, C.amber, 'center', true);
    T('平移', 28, 40, 13, C.blueD, 'left', true);
    T('图形沿直线移动，形状、大小和方向都不改变。', 28, H - 24, 12, C.ink2);
    $('fb').textContent = '平移：图形沿直线移动，方向、形状和大小都不变，只是位置变了。';
  } else {
    const deg = Math.round(p * 360);
    setStat('a', '旋转', C.blue); setStat('b', '形状、大小不变，方向改变', C.teal);
    setStat('c', '绕一个点（中心）转动一定角度'); setStat('d', '风车、钟表指针、旋转木马');
    const cx = Math.min(W * 0.36, 260), cy = 170;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(deg * Math.PI / 180);
    for(let k = 0; k < 4; k++){
      ctx.rotate(Math.PI / 2);
      ctx.fillStyle = k % 2 ? C.tealL : C.blueL; ctx.strokeStyle = k % 2 ? C.teal : C.blue; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(86, -16); ctx.lineTo(86, 16); ctx.closePath(); ctx.fill(); ctx.stroke();
    }
    ctx.restore();
    dot(cx, cy, 6, C.ink);
    T('旋转中心', cx, cy + 22, 11, C.ink2, 'center');
    // 角度弧
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, 110, -Math.PI / 2, -Math.PI / 2 + deg * Math.PI / 180); ctx.stroke();
    T(deg + '°', cx + 130, cy - 60, 13, C.amber, 'left', true);
    T('旋转', 28, 40, 13, C.blueD, 'left', true);
    T('图形绕一个点转动一定角度，形状和大小不变，方向改变。', 28, H - 24, 12, C.ink2);
    $('fb').textContent = '旋转：绕旋转中心转动 ' + deg + '°，形状和大小不变，方向改变。';
  }
}
''',
    explain=dict(
        principle='轴对称：如果一个图形沿一条直线对折，直线两旁的部分能够完全重合，这个图形就是轴对称图形，这条直线叫对称轴。平移：图形沿直线方向移动一定的距离，形状、大小、方向都不变。旋转：图形绕一个点转动一定的角度，形状和大小不变，方向改变。',
        howto='切换「轴对称 / 平移 / 旋转」，拖动滑杆：看房子沿对称轴对折重合、平移的格数、风车转过的角度。',
        conclusion='三种运动中图形的形状和大小都不改变；轴对称改变位置和方向（对折重合），平移只改变位置，旋转改变方向。',
        pitfall='平移时图形的方向不能改变，不能把“旋转后的图形”当成平移；轴对称是沿直线对折重合，不是旋转 180°（虽然中心对称看起来像，但概念不同）；生活中的“转动的风扇”是旋转，不是平移。',
    ),
))

# ───────── 二下 第四单元 表内除法（二） ─────────
TOOLS.append(ptool(
    path='数学/小学/表内除法二实验室.html', title='表内除法二实验室', topic='表内除法（二）',
    difficulty='易', priority='A', cognitive='归纳',
    desc='拖动除数和商，看点子图与除法算式，用 7、8、9 的乘法口诀求商',
    sub='56 ÷ 8 应该想哪一句乘法口诀？',
    stats=[('a', '除法算式', '48 ÷ 8 = 6'), ('b', '想乘法口诀', '六八四十八'), ('c', '商', '6'), ('d', '验算', '8 × 6 = 48')],
    controls=[('range', 'b', '除数 b', 2, 9, 1, 8),
              ('range', 'q', '商 q', 1, 9, 1, 6)],
    script=r'''
const CN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
const BIG = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九', '二十', '二十一', '二十二', '二十三', '二十四', '二十五', '二十六', '二十七', '二十八', '二十九', '三十', '三十一', '三十二', '三十三', '三十四', '三十五', '三十六', '三十七', '三十八', '三十九', '四十', '四十一', '四十二', '四十三', '四十四', '四十五', '四十六', '四十七', '四十八', '四十九', '五十', '五十一', '五十二', '五十三', '五十四', '五十五', '五十六', '五十七', '五十八', '五十九', '六十', '六十一', '六十二', '六十三', '六十四', '六十五', '六十六', '六十七', '六十八', '六十九', '七十', '七十一', '七十二', '七十三', '七十四', '七十五', '七十六', '七十七', '七十八', '七十九', '八十', '八十一'];
function chant(t, n){ const p = t * n; return p < 10 ? CN[n] + CN[t] + '得' + CN[p] : CN[n] + CN[t] + BIG[p]; }
function draw(){
  const W = clearBg();
  const b = S.b, q = S.q, a = b * q;
  setStat('a', a + ' ÷ ' + b + ' = ' + q, C.blue); setStat('b', chant(b, q), C.teal); setStat('c', q + '', C.blueD);
  setStat('d', b + ' × ' + q + ' = ' + a + ' ✓', C.amber);
  T(a + ' ÷ ' + b + ' = ' + q, 28, 34, 18, C.blueD, 'left', true);
  T('想：' + b + ' 乘几得 ' + a + '？' + chant(b, q), 28, 64, 13, C.teal, 'left', true);
  // 点子图：b 行，每行 q 个
  const x0 = 70, y0 = 104, gap = Math.min(34, (W - 160) / Math.max(q, 1));
  for(let r = 0; r < b; r++) for(let c = 0; c < q; c++) dot(x0 + c * gap, y0 + r * gap, Math.min(10, gap * 0.32), r % 2 ? C.amber : C.blue);
  T('把 ' + a + ' 个点子平均分成 ' + b + ' 份，每份 ' + q + ' 个', x0, y0 + b * gap + 22, 12, C.ink2);
  const rx = Math.max(W * 0.58, 380);
  if(W - rx > 140){
    T('用乘法口诀求商', rx, 100, 13, C.ink, 'left', true);
    T('想：' + b + ' × ( ) = ' + a, rx, 134, 12.5, C.ink2);
    T('口诀：' + chant(b, q), rx, 162, 12.5, C.teal, 'left', true);
    T('所以 ' + a + ' ÷ ' + b + ' = ' + q, rx, 190, 12.5, C.blueD, 'left', true);
    T('一句口诀可以写出两道除法算式：', rx, 226, 11.5, C.ink3);
    T(a + ' ÷ ' + b + ' = ' + q + '，' + a + ' ÷ ' + q + ' = ' + b, rx, 248, 11.5, C.ink3);
  }
  $('fb').textContent = a + ' ÷ ' + b + ' = ' + q + '，想口诀“' + chant(b, q) + '”，验算：' + b + ' × ' + q + ' = ' + a + '。';
}
''',
    explain=dict(
        principle='用 7、8、9 的乘法口诀求商：想“除数 × 几 = 被除数”，再根据口诀得出商。一句乘法口诀（两个乘数不同时）可以写出两道除法算式。',
        howto='拖动除数 b 和商 q 滑杆，看点子图（b 行、每行 q 个）与除法算式、想的口诀和验算。',
        conclusion='除法是乘法的逆运算；求商时想对应的乘法口诀；可以用“商 × 除数 = 被除数”来验算。',
        pitfall='想口诀时不要把被除数和除数弄反；求商要选对被除数对应的口诀（如 48 ÷ 8 想“六八四十八”，不是“八八六十四”）；平均分用除法，求几个几用乘法。',
    ),
))

# ───────── 二下 第五单元 混合运算 ─────────
TOOLS.append(ptool(
    path='数学/小学/混合运算实验室.html', title='混合运算实验室', topic='混合运算',
    difficulty='易', priority='A', cognitive='分析',
    desc='切换同级运算、两级运算和含小括号的算式，看先算什么、再算什么',
    sub='6 + 2 × 3 为什么先算乘法？有小括号时又该怎么算？',
    stats=[('a', '算式', '6 + 2 − 3'), ('b', '运算顺序', '从左往右'), ('c', '结果', '5'), ('d', '规则', '—')],
    controls=[('buttons', 'mode', '算式类型', [('same', '同级运算'), ('mix', '两级运算'), ('bracket', '含小括号')], 'same', 'grid-column:1/-1'),
              ('range', 'a', '数 a', 1, 9, 1, 6),
              ('range', 'b', '数 b', 1, 9, 1, 2),
              ('range', 'c', '数 c', 1, 9, 1, 3)],
    script=r'''
function draw(){
  const W = clearBg();
  const a = S.a, b = S.b, c = S.c, m = S.mode;
  let expr, order, res, rule, steps;
  if(m === 'same'){
    expr = a + ' + ' + b + ' − ' + c; order = '从左往右依次计算'; res = a + b - c;
    rule = '只有加减法或只有乘除法，从左往右依次算';
    steps = [a + ' + ' + b + ' = ' + (a + b), (a + b) + ' − ' + c + ' = ' + res];
  } else if(m === 'mix'){
    expr = a + ' + ' + b + ' × ' + c; order = '先算乘法，再算加法'; res = a + b * c;
    rule = '既有加减法又有乘除法，先乘除后加减';
    steps = [b + ' × ' + c + ' = ' + (b * c), a + ' + ' + (b * c) + ' = ' + res];
  } else {
    expr = '(' + a + ' + ' + b + ') × ' + c; order = '先算小括号里面的'; res = (a + b) * c;
    rule = '有小括号的，先算小括号里面的';
    steps = [a + ' + ' + b + ' = ' + (a + b), (a + b) + ' × ' + c + ' = ' + res];
  }
  setStat('a', expr, C.blue); setStat('b', order, C.teal); setStat('c', res + '', C.blueD); setStat('d', rule, C.ink2);
  T(expr + ' = ?', 28, 44, 22, C.blueD, 'left', true);
  // 步骤框
  const x0 = 48, y0 = 96;
  steps.forEach((s, i) => {
    box(x0, y0 + i * 58, Math.min(W - 120, 360), 42, i === steps.length - 1 ? C.tealL : C.blueL, i === steps.length - 1 ? C.teal : C.blue, 8);
    T((i + 1) + '. ' + s, x0 + 16, y0 + i * 58 + 21, 14, i === steps.length - 1 ? C.teal : C.blueD, 'left', true);
  });
  // 标注先算的部分
  T(m === 'same' ? '先算 ' + a + ' + ' + b : m === 'mix' ? '先算 ' + b + ' × ' + c : '先算 (' + a + ' + ' + b + ')', 28, 240, 13, C.amber, 'left', true);
  T('脱式计算：每一步都要把没参与运算的部分照抄下来，等号对齐。', 28, H - 24, 12, C.ink2);
  $('fb').textContent = expr + '：' + order + '，' + steps.join('；') + '，结果是 ' + res + '。';
}
''',
    explain=dict(
        principle='混合运算的顺序：只有加减法或只有乘除法，从左往右依次计算；既有加减法又有乘除法，先算乘除、后算加减；有小括号的，先算小括号里面的。脱式计算时每步写一个等号，没参与运算的部分照抄。',
        howto='切换「同级运算 / 两级运算 / 含小括号」，拖动 a、b、c 滑杆，看算式变化与两步计算过程。',
        conclusion='同级运算从左往右；两级运算先乘除后加减；小括号能改变运算顺序，要先算括号里的。',
        pitfall='不能为了“凑整”随意改变运算顺序；两级运算中加减在前也要先算乘除；小括号里的算式要全部算完再去括号；脱式时等号要上下对齐，不要漏抄没算的部分。',
    ),
))

# ───────── 二下 第八单元 克和千克 ─────────
TOOLS.append(ptool(
    path='数学/小学/克和千克实验室.html', title='克和千克实验室', topic='克和千克',
    difficulty='易', priority='B', cognitive='表征',
    desc='选择物品和数量，看秤上的读数，感受 1 克和 1 千克有多重',
    sub='1 千克有多重？多少个鸡蛋大约 1 千克？',
    stats=[('a', '物品', '鸡蛋'), ('b', '单个质量', '55 克'), ('c', '数量', '3 个'), ('d', '总质量', '165 克')],
    controls=[('buttons', 'obj', '选择物品', [('coin', '1 枚硬币'), ('egg', '1 个鸡蛋'), ('apple', '1 个苹果'), ('book', '1 本数学书'), ('rice', '1 袋大米'), ('stu', '1 名小学生')], 'egg', 'grid-column:1/-1'),
              ('range', 'k', '数量', 1, 10, 1, 3)],
    script=r'''
const OBJ = {
  coin:{n:'1 元硬币', w:6, u:'g'}, egg:{n:'鸡蛋', w:55, u:'g'}, apple:{n:'苹果', w:200, u:'g'},
  book:{n:'数学书', w:300, u:'g'}, rice:{n:'大米（1 袋）', w:10, u:'kg'}, stu:{n:'小学生', w:30, u:'kg'}
};
function fmt(g){
  if(g >= 1000) return (g / 1000) + ' 千克（' + g + ' 克）';
  return g + ' 克';
}
function draw(){
  const W = clearBg();
  const o = OBJ[S.obj], k = S.k;
  const singleG = o.u === 'kg' ? o.w * 1000 : o.w, totalG = singleG * k;
  setStat('a', o.n, C.blue); setStat('b', singleG >= 1000 ? (singleG / 1000) + ' 千克' : singleG + ' 克', C.ink2);
  setStat('c', k + ' 个/袋', C.blue); setStat('d', fmt(totalG), C.teal);
  T(o.n + '：每个（袋）' + (singleG >= 1000 ? (singleG / 1000) + ' 千克' : singleG + ' 克'), 28, 30, 13.5, C.blueD, 'left', true);
  // 台秤
  const cx = Math.min(W * 0.3, 230), cy = 200;
  box(cx - 90, cy - 40, 180, 80, '#f6f4ef', C.ink2, 14);
  box(cx - 70, cy - 62, 140, 26, '#e8e6df', C.ink2, 6);
  // 刻度盘
  ctx.fillStyle = '#fff'; ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, 44, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const frac = Math.min(1, totalG / 2000), ang = Math.PI + frac * Math.PI;
  seg(cx, cy, cx + Math.cos(ang) * 34, cy + Math.sin(ang) * 34, C.red, 2.5); dot(cx, cy, 4, C.ink);
  T(fmt(totalG), cx, cy + 60, 13, C.teal, 'center', true);
  // 物品
  for(let i = 0; i < k; i++){
    const x = 50 + i * 26, y = 84 + (i % 2) * 8;
    dot(x, y, 9, o.u === 'kg' ? C.amber : C.blue);
  }
  T(k + ' 个（袋）', 50, 116, 11.5, C.ink2, 'left');
  // 右侧换算
  const rx = Math.max(W * 0.56, 380);
  if(W - rx > 140){
    T('质量单位', rx, 80, 13, C.ink, 'left', true);
    T('1 千克 = 1000 克', rx, 112, 14, C.teal, 'left', true);
    T('较轻的物体用“克”作单位：', rx, 146, 11.5, C.ink2);
    T('硬币约 6 克，鸡蛋约 55 克', rx, 168, 11.5, C.ink2);
    T('较重的物体用“千克”作单位：', rx, 196, 11.5, C.ink2);
    T('大米 10 千克，小学生约 30 千克', rx, 218, 11.5, C.ink2);
    T('1 千克大约相当于 ' + Math.round(1000 / 55) + ' 个鸡蛋', rx, 250, 11.5, C.amber);
  }
  $('fb').textContent = k + ' 个（袋）' + o.n + '，每个（袋）' + (singleG >= 1000 ? (singleG / 1000) + ' 千克' : singleG + ' 克') + '，一共 ' + fmt(totalG) + '。';
}
''',
    explain=dict(
        principle='常用的质量单位有克（g）和千克（kg），1 千克 = 1000 克。称较轻的物体用克作单位（如硬币、鸡蛋、苹果），称较重的物体用千克作单位（如大米、人的体重）。',
        howto='选择一种物品，拖动数量滑杆，看秤盘上的物品、台秤指针与总质量读数；右侧列出常见物品的质量作为参照。',
        conclusion='1 千克 = 1000 克；1 元硬币约 6 克、1 个鸡蛋约 55 克、1 个苹果约 200 克；求几个相同物品的总质量用乘法（单个质量 × 数量）。',
        pitfall='“克”和“千克”不能写反：一个鸡蛋约 55 克，不是 55 千克；1 千克 = 1000 克，不是 100 克；计算总质量时如果单个质量用克、结果超过 1000 克，要会换算成千克；带单位的数比较大小时要先统一单位。',
    ),
))

# ───────── 二下 第九单元 数学广角——推理 ─────────
TOOLS.append(ptool(
    path='数学/小学/简单逻辑推理实验室.html', title='简单逻辑推理实验室', topic='数学广角——推理',
    difficulty='中', priority='B', cognitive='推理',
    desc='用“不是……就是……”的排除法，根据三句话推出甲、乙、丙各拿什么书',
    sub='乙拿数学书，丙不是英语书，那甲拿什么书？',
    stats=[('a', '已用条件', '条件 1、2、3'), ('b', '确定结果', '甲：英语　乙：数学　丙：语文'), ('c', '推理方法', '排除法（列表打勾打叉）'), ('d', '结论', '先确定乙，再确定丙，最后确定甲')],
    controls=[('range', 'step', '推理到第几步（0~3）', 0, 3, 1, 3)],
    script=r'''
const P = ['甲', '乙', '丙'], B = ['语文', '数学', '英语'];
function draw(){
  const W = clearBg();
  const st = S.step;
  // marks[person][book]: 1 = ✓, -1 = ×, 0 = 空
  const M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
  if(st >= 1){ M[1][1] = 1; M[1][0] = -1; M[1][2] = -1; M[0][1] = -1; M[2][1] = -1; M[0][0] = -1; }
  if(st >= 2){ M[2][2] = -1; M[2][0] = 1; M[0][0] = -1; M[1][0] = -1; }
  if(st >= 3){ M[0][2] = 1; }
  setStat('a', st === 0 ? '还没用条件' : '条件 1、2、3（第 ' + st + ' 步）', C.blue);
  if(st >= 1) setStat('b', '乙：数学', C.teal); else setStat('b', '—');
  if(st >= 2) setStat('c', '丙：语文', C.teal); else setStat('c', '—');
  if(st >= 3) setStat('d', '甲：英语（全部确定）', C.teal); else setStat('d', '继续推一步看看', C.ink2);
  T('条件：① 甲说“我拿的不是语文”；② 乙说“我拿的是数学”；③ 丙说“我拿的不是英语”。', 24, 28, 12, C.ink2);
  // 表格
  const tx = 90, ty = 72, cw = 120, ch = 56;
  B.forEach((b, j) => T(b, tx + cw + j * cw + cw / 2, ty - 20, 13, C.ink2, 'center', true));
  P.forEach((p, i) => {
    T(p, tx + cw / 2, ty + i * ch + ch / 2, 15, C.ink, 'center', true);
    B.forEach((b, j) => {
      const x = tx + cw + j * cw, y = ty + i * ch, v = M[i][j];
      box(x + 3, y + 3, cw - 6, ch - 6, v === 1 ? C.tealL : v === -1 ? '#f6f4ef' : '#fff', v === 1 ? C.teal : C.border, 6);
      if(v === 1) T('✓', x + cw / 2, y + ch / 2, 22, C.teal, 'center', true);
      if(v === -1) T('×', x + cw / 2, y + ch / 2, 20, C.red, 'center', true);
    });
  });
  // 步骤说明
  const sy = ty + 3 * ch + 28;
  const lines = st === 0 ? ['拖动滑杆开始推理：先看条件②（乙拿数学书）。'] :
    st === 1 ? ['第 1 步：由②知乙拿数学书 ✓，', '则甲、丙都不拿数学书 ×；由①知甲不拿语文 ×。'] :
    st === 2 ? ['第 2 步：由③知丙不拿英语 ×，', '丙又不拿数学 ×，所以丙拿语文 ✓。'] :
    ['第 3 步：剩下英语书只能给甲，', '甲拿英语 ✓；结论：甲英语、乙数学、丙语文。'];
  lines.forEach((s, i) => T(s, 24, sy + i * 22, 12, C.ink2));
  $('fb').textContent = '推理：乙拿数学 → 丙不拿英语也不拿数学，所以丙拿语文 → 甲拿英语。';
}
''',
    explain=dict(
        principle='推理时常用排除法：把人物和物品列成表格，根据条件在相应格子里打“✓”或“×”。先找最确定的条件（如“乙拿数学书”），确定一个后把同行同列的其他可能都排除，再逐步推出其余结果。',
        howto='拖动滑杆从第 0 步到第 3 步，看表格里 ✓、× 的出现顺序，并读每一步的说明；也可以先自己想一想再对答案。',
        conclusion='甲拿英语书，乙拿数学书，丙拿语文书；推理要有顺序，先确定能直接确定的，再用排除法推出剩下的。',
        pitfall='打“×”时同一行、同一列都要排除（每人只拿一本书，每本书只给一个人）；不要把“丙不拿英语”直接当成“丙拿语文”，还要结合“丙不拿数学”才能确定；推理的每一步都要有依据。',
    ),
))
