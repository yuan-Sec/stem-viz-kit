# -*- coding: utf-8 -*-
"""化学 · 补齐：选必2 晶体结构 + 选必3 有机化学基础五章。"""
import mini

TOOLS = []

WRAP = r'''
function wrapText(text, x, y, maxW, lh){
  let line = '';
  for(const ch of text){
    if(ctx.measureText(line + ch).width > maxW){ ctx.fillText(line, x, y); line = ch; y += lh; }
    else line += ch;
  }
  if(line) ctx.fillText(line, x, y);
}
'''

# ───────────────────────── 1. 晶体结构与性质实验室（选必2 第三章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/晶体结构与性质实验室.html',
    title='晶体结构与性质实验室', subject='化学', grade='高中', topic='晶体结构',
    difficulty='中', priority='A', cognitive='比较',
    desc='对比四类晶体的微粒与作用力，再用均摊法算一算简单立方、体心、面心与 NaCl 晶胞中的粒子数',
    sub='金刚石为什么那么硬、干冰却一碰就碎？晶胞里到底有几个原子？',
    stats=[('a', '当前内容', '离子晶体', 'var(--blue)'), ('b', '构成微粒', '—'), ('c', '微粒间作用力', '—'), ('d', '关键数据 / 结论', '—')],
    controls=[('buttons', 'mode', '模块', [('type', '四类晶体对比'), ('cell', '均摊法算晶胞')], 'type', 'grid-column:1/-1'),
              ('buttons', 'pick', '选择晶体 / 晶胞', [('t0', '离子晶体'), ('t1', '共价晶体'), ('t2', '分子晶体'), ('t3', '金属晶体'),
                ('c0', '简单立方'), ('c1', '体心立方'), ('c2', '面心立方'), ('c3', 'NaCl 型')], 't0', 'grid-column:1/-1')],
    script=r'''
const TYPES = [
  {n:'离子晶体', p:'阴、阳离子', f:'离子键', mp:'较高（数百~上千℃）', hard:'硬而脆', cond:'固态不导电，熔融或水溶液导电', ex:'NaCl、CaO、NaOH、Na₂O₂', note:'离子半径越小、电荷越多，晶格能越大，熔点越高（MgO 高于 NaCl）'},
  {n:'共价晶体（原子晶体）', p:'原子', f:'共价键', mp:'很高（上千℃）', hard:'硬度很大', cond:'一般不导电（Si 为半导体）', ex:'金刚石、晶体硅、SiO₂、SiC', note:'共价键键能越大熔点越高：金刚石 > SiC > 晶体硅'},
  {n:'分子晶体', p:'分子', f:'分子间作用力（范德华力、氢键）', mp:'较低', hard:'硬度小', cond:'固、液态不导电，部分溶于水导电', ex:'干冰、冰、I₂、S₈、多数有机物', note:'分子间作用力弱，熔沸点低；含氢键的 H₂O、NH₃、HF 沸点反常高'},
  {n:'金属晶体', p:'金属阳离子和自由电子', f:'金属键', mp:'差别很大（Hg 低，W 高）', hard:'差别大', cond:'良导体（固、液态都导电）', ex:'Na、Mg、Al、Fe、Cu、W', note:'价电子越多、原子半径越小，金属键越强，熔沸点越高：Na < Mg < Al'}
];
const CELLS = [
  {n:'简单立方', pts:['v'], cnt:'8 × 1/8 = 1', formula:'每个晶胞含 1 个原子（如 Po）', calc:'8 个顶点，每个顶点被 8 个晶胞共用 → 8×1/8 = 1'},
  {n:'体心立方', pts:['v', 'b'], cnt:'8 × 1/8 + 1 = 2', formula:'每个晶胞含 2 个原子（如 Na、K、Fe）', calc:'8 个顶点 × 1/8 + 1 个体心 = 2'},
  {n:'面心立方', pts:['v', 'f'], cnt:'8 × 1/8 + 6 × 1/2 = 4', formula:'每个晶胞含 4 个原子（如 Cu、Ag、Al）', calc:'8 个顶点 × 1/8 + 6 个面心 × 1/2 = 1 + 3 = 4'},
  {n:'NaCl 型', pts:['v', 'f', 'e', 'b'], cnt:'Cl⁻：8×1/8+6×1/2 = 4；Na⁺：12×1/4+1 = 4', formula:'每个晶胞含 4 个 NaCl（配位数 6:6）', calc:'Cl⁻ 在顶点+面心：8×1/8+6×1/2=4；Na⁺ 在棱心+体心：12×1/4+1=4'}
];
function cubePts(){
  const L = 190, R = L * 0.866, o = {x: 150, y: 86};
  const P = (x, y, z) => [o.x + x * L + z * R * 0.5, o.y + (1 - y) * L * 0.82 - z * R * 0.42 + 40];
  return {P};
}
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  const isCell = S.mode === 'cell';
  if(!isCell){
    const idx = Math.min(3, +S.pick.slice(1)), t = TYPES[idx];
    // 四类晶体条形对比
    const labels = ['熔点', '硬度', '导电性', '水溶性'], keys = ['mpS', 'hardS', 'condS', 'solS'];
    const score = [[4, 3, 2, 4], [5, 5, 1, 1], [1, 1, 1, 2], [3, 2, 5, 1]][idx];
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillStyle = C.ink; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.fillText(t.n, 26, 30);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('构成微粒：' + t.p + '    作用力：' + t.f, 26, 56);
    labels.forEach((lb, i) => {
      const y = 100 + i * 44, x0 = 110, maxW = W - 160;
      ctx.fillStyle = C.ink2; ctx.font = "13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right'; ctx.fillText(lb, x0 - 12, y);
      ctx.fillStyle = '#eee'; rr(ctx, x0, y - 9, maxW, 18, 9); ctx.fill();
      ctx.fillStyle = [C.blue, C.amber, C.teal, C.ink3][i]; rr(ctx, x0, y - 9, maxW * score[i] / 5, 18, 9); ctx.fill();
      ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
      const words = [t.mp, t.hard, t.cond, '溶于水情况：' + (idx === 1 ? '一般不溶' : (idx === 3 ? '不溶（与水反应）' : '多数可溶/微溶'))];
      ctx.fillText(words[i], x0 + 8, y + 26);
    });
    setStat('a', t.n); setStat('b', t.p); setStat('c', t.f); setStat('d', '典型：' + t.ex);
    $('fb').innerHTML = '<b>' + t.n + '</b>：构成微粒是' + t.p + '，靠' + t.f + '结合。熔点' + t.mp + '，' + t.hard + '；' + t.cond + '。典型物质：' + t.ex + '。' + t.note + '。';
  } else {
    const idx = Math.min(3, +S.pick.slice(1)), c = CELLS[idx];
    const {P} = cubePts();
    // 立方体棱
    const V = []; for(let x = 0; x < 2; x++) for(let y = 0; y < 2; y++) for(let z = 0; z < 2; z++) V.push(P(x, y, z));
    const idxOf = (x, y, z) => x + y * 2 + z * 4;
    const edges = [[0,1],[0,2],[0,4],[1,3],[1,5],[2,3],[2,6],[3,7],[4,5],[4,6],[5,7],[6,7]];
    ctx.strokeStyle = C.border; ctx.lineWidth = 1.6;
    edges.forEach(e => { ctx.beginPath(); ctx.moveTo(V[e[0]][0], V[e[0]][1]); ctx.lineTo(V[e[1]][0], V[e[1]][1]); ctx.stroke(); });
    const has = k => c.pts.indexOf(k) >= 0;
    // 棱心（NaCl 的 Na⁺）
    if(has('e')){
      edges.forEach(e => {
        const p1 = V[e[0]], p2 = V[e[1]]; const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2;
        ctx.beginPath(); ctx.arc(mx, my, 7, 0, Math.PI * 2); ctx.fillStyle = C.teal; ctx.fill();
      });
    }
    // 面心
    if(has('f')){
      const faces = [[0,1,2,3].map(i => V[i]), [4,5,6,7].map(i => V[i])];
      // 六个面：用坐标构造
      const F = [[0,0,.5],[1,0,.5],[0,1,.5],[1,1,.5],[.5,0,0],[.5,0,1],[.5,1,0],[.5,1,1],[0,.5,0],[0,.5,1],[1,.5,0],[1,.5,1]];
      const fc = [[.5,.5,0],[.5,.5,1],[.5,0,.5],[.5,1,.5],[0,.5,.5],[1,.5,.5]];
      fc.forEach(q => {
        const p = P(q[0], q[1], q[2]);
        ctx.beginPath(); ctx.arc(p[0], p[1], idx === 3 ? 10 : 8, 0, Math.PI * 2);
        ctx.fillStyle = idx === 3 ? C.blue : C.blue; ctx.fill();
        if(idx === 3){ ctx.fillStyle = '#fff'; ctx.font = "bold 10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('Cl', p[0], p[1]); }
      });
    }
    // 顶点
    if(has('v')){
      V.forEach(p => {
        ctx.beginPath(); ctx.arc(p[0], p[1], idx === 3 ? 10 : 8, 0, Math.PI * 2);
        ctx.fillStyle = idx === 3 ? C.blue : C.blue; ctx.fill();
        if(idx === 3){ ctx.fillStyle = '#fff'; ctx.font = "bold 10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('Cl', p[0], p[1]); }
      });
    }
    // 体心
    if(has('b')){
      const p = P(.5, .5, .5);
      ctx.beginPath(); ctx.arc(p[0], p[1], 9, 0, Math.PI * 2); ctx.fillStyle = idx === 3 ? C.teal : C.amber; ctx.fill();
      if(idx === 3){ ctx.fillStyle = '#fff'; ctx.font = "bold 10px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('Na', p[0], p[1]); }
    }
    // 右侧说明
    const tx = 340, tw = W - tx - 20;
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillStyle = C.blueD; ctx.font = "bold 16px 'Noto Sans SC',sans-serif"; ctx.fillText(c.n + ' 晶胞', tx, 46);
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.fillText('均摊法：' + c.cnt, tx, 86);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText(c.calc, tx, 116, tw, 22);
    ctx.fillStyle = C.teal; ctx.font = "13px 'Noto Sans SC',sans-serif";
    wrapText(c.formula, tx, 186, tw, 22);
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
    wrapText('顶点占 1/8，棱心占 1/4，面心占 1/2，体心占 1；蓝=阴离子/顶点粒子，青绿=棱心/体心粒子。', tx, 246, tw, 20);
    setStat('a', c.n); setStat('b', idx === 3 ? 'Cl⁻ 与 Na⁺' : '原子'); setStat('c', '均摊法'); setStat('d', c.cnt);
    $('fb').innerHTML = '<b>' + c.n + '</b>：' + c.calc + '。' + c.formula + '。';
  }
}
''' + WRAP,
    explain=dict(
        principle='晶体按构成微粒和微粒间作用力分为四类：离子晶体（阴、阳离子 + 离子键）、共价晶体（原子 + 共价键）、分子晶体（分子 + 分子间作用力，可能有氢键）、金属晶体（金属阳离子与自由电子 + 金属键）。晶胞中粒子数的计算用均摊法：顶点占 1/8、棱心占 1/4、面心占 1/2、体心占 1。',
        howto='先选“四类晶体对比”，点离子/共价/分子/金属晶体看四条性质条和典型物质；再切到“均摊法算晶胞”，点简单立方、体心立方、面心立方、NaCl 型，看晶胞中蓝、青绿粒子的位置与计数算式。',
        conclusion='离子晶体熔点较高、熔融导电；共价晶体熔点很高、硬度大；分子晶体熔点低、硬度小；金属晶体良导电。简单立方含 1 个原子，体心立方含 2 个，面心立方含 4 个，NaCl 晶胞含 4 个 Na⁺ 和 4 个 Cl⁻（配位数 6:6）。',
        pitfall='共价晶体（原子晶体）熔化时破坏共价键，分子晶体熔化时只破坏分子间作用力，所以干冰、冰熔点低而金刚石、SiO₂ 熔点极高；离子晶体固态不导电但熔融或溶于水能导电；NaCl 晶胞中 Na⁺ 在棱心和体心、Cl⁻ 在顶点和面心，不要数成 14 个 Cl⁻ 和 13 个 Na⁺；顶点粒子被 8 个晶胞共用，面心被 2 个共用，棱心被 4 个共用。',
    ),
))

# ───────────────────────── 2. 有机结构特点与同分异构实验室（选必3 第一章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/有机结构特点与同分异构实验室.html',
    title='有机结构特点与同分异构实验室', subject='化学', grade='高中', topic='有机化合物结构',
    difficulty='中', priority='A', cognitive='分解',
    desc='看同分异构体的书写、分离提纯三方法和三种波谱，理解“结构决定性质、波谱测结构”',
    sub='C₅H₁₂ 为什么有三种结构？蒸馏、萃取、重结晶分别利用什么性质差异？质谱、红外、核磁各告诉你什么？',
    stats=[('a', '当前模块', '同分异构', 'var(--blue)'), ('b', '对象', '—'), ('c', '关键点', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'mode', '模块', [('iso', '同分异构'), ('sep', '分离提纯'), ('spec', '波谱识别')], 'iso', 'grid-column:1/-1'),
              ('range', 'k', '选择对象', 0, 3, 1, 0, '', 'grid-column:1/-1')],
    script=r'''
const ISO = [
  {f:'C₄H₁₀', n:2, list:['CH₃—CH₂—CH₂—CH₃（正丁烷）', 'CH₃—CH(CH₃)—CH₃（异丁烷）'], tip:'先排直链，再把支链依次左移：1 个碳作支链只有 1 种位置'},
  {f:'C₅H₁₂', n:3, list:['CH₃—CH₂—CH₂—CH₂—CH₃（正戊烷）', 'CH₃—CH(CH₃)—CH₂—CH₃（异戊烷）', 'C(CH₃)₄（新戊烷）'], tip:'直链 1 种 + 1 个支链 2 种 + 2 个支链 1 种 = 3 种'},
  {f:'C₆H₁₄', n:5, list:['正己烷', '2-甲基戊烷', '3-甲基戊烷', '2,2-二甲基丁烷', '2,3-二甲基丁烷'], tip:'直链 1 + 1 支链 2 + 2 支链 3 = 5 种；支链不能挂在端位碳上'},
  {f:'C₂H₆O', n:2, list:['CH₃—CH₂—OH（乙醇）', 'CH₃—O—CH₃（甲醚）'], tip:'碳骨架相同、官能团位置不同 → 位置异构；官能团种类不同 → 官能团异构'}
];
const SEP = [
  {n:'蒸馏', use:'分离沸点相差较大且互溶的液体（如乙醇与水）', key:'沸点差异', app:'蒸馏烧瓶、冷凝管、温度计（水银球在支管口）、牛角管、锥形瓶', tip:'加碎瓷片防暴沸；温度计测的是馏分蒸气的温度'},
  {n:'萃取与分液', use:'把溶质从溶解度小的溶剂转移到溶解度大的溶剂（如用 CCl₄ 萃取溴水中的溴）', key:'溶解度差异（溶质在两种互不相溶溶剂中）', app:'分液漏斗', tip:'萃取剂与原溶剂互不相溶、溶质在其中溶解度大且不反应；CCl₄ 密度比水大，下层为紫红色/橙红色'},
  {n:'重结晶', use:'提纯溶解度随温度变化差别较大的固体（如苯甲酸中混有 NaCl）', key:'溶解度随温度变化差异', app:'烧杯、酒精灯、玻璃棒、漏斗', tip:'杂质溶解度很小（如 NaCl）留在母液中，目标物冷却后析出晶体；趁热过滤除去不溶性杂质'},
  {n:'色谱法 / 其他', use:'微量或复杂混合物的分离（如色素分离、氨基酸分离）', key:'各组分在固定相与流动相中分配不同', app:'层析柱、薄层板（纸层析）', tip:'高中主要了解原理：不同物质随流动相移动速度不同'}
];
const SPEC = [
  {n:'质谱', tells:'相对分子质量', how:'最大质荷比（m/z）的数值就是该有机物的相对分子质量', demo:'乙醇 C₂H₆O：最大 m/z = 46', peaks:[[15,20,'CH₃⁺'],[29,45,'CHO⁺/C₂H₅⁺'],[31,60,'CH₂OH⁺'],[45,18,'C₂H₅O⁺'],[46,100,'M⁺ 分子离子']]},
  {n:'红外光谱', tells:'化学键与官能团', how:'不同官能团吸收特定波数的红外光，出现特征吸收峰', demo:'乙醇：O—H（约 3300 cm⁻¹，宽峰）、C—H（约 2900）、C—O（约 1050）', peaks:[[1050,70,'C—O'],[2900,55,'C—H'],[3300,90,'O—H']]},
  {n:'核磁共振氢谱', tells:'氢原子的种类与数目比', how:'有几组峰就有几种不同化学环境的氢，峰面积之比等于氢原子个数比', demo:'乙醇：3 组峰，面积比 3 : 2 : 1（CH₃ : CH₂ : OH）', peaks:[[1.2,100,'CH₃ (3H)'],[3.6,66,'CH₂ (2H)'],[5.2,33,'OH (1H)']]}
];
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  if(S.mode === 'iso'){
    const it = ISO[Math.min(3, S.k)];
    ctx.fillStyle = C.blueD; ctx.font = "bold 18px 'Noto Sans SC',sans-serif"; ctx.fillText(it.f + ' 的同分异构体：共 ' + it.n + ' 种', 26, 36);
    ctx.font = "bold 14px 'JetBrains Mono','Noto Sans SC',sans-serif";
    it.list.forEach((s, i) => {
      const y = 86 + i * 40;
      ctx.fillStyle = C.blue; ctx.beginPath(); ctx.arc(36, y, 12, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'JetBrains Mono',monospace"; ctx.textAlign = 'center'; ctx.fillText(String(i + 1), 36, y);
      ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 14px 'JetBrains Mono','Noto Sans SC',sans-serif"; ctx.fillText(s, 60, y);
    });
    ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText('书写方法（减碳法）：① 先写最长碳链；② 依次减少 1 个碳作支链，从第 2 个碳开始挂；③ 支链不能挂在端位碳上，注意对称重复。', 26, 100 + it.list.length * 40, W - 52, 22);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText(it.tip, 26, 100 + it.list.length * 40 + 60, W - 52, 22);
    setStat('a', '同分异构'); setStat('b', it.f); setStat('c', '共 ' + it.n + ' 种'); setStat('d', it.tip);
    $('fb').innerHTML = '<b>' + it.f + '</b> 有 ' + it.n + ' 种同分异构体：' + it.list.join('、') + '。' + it.tip + '。';
  } else if(S.mode === 'sep'){
    const it = SEP[Math.min(3, S.k)];
    const boxes = [['混合物', C.ink2], [it.n + '（' + it.key + '）', C.blue], ['分离后的组分', C.teal]];
    const bw = (W - 52 - 80) / 3, by = 70, bh = 54;
    boxes.forEach((b, i) => {
      const x = 26 + i * (bw + 40);
      ctx.fillStyle = i === 1 ? C.blueL : '#f2f0ea'; ctx.strokeStyle = i === 1 ? C.blue : C.border; ctx.lineWidth = 1.5;
      rr(ctx, x, by, bw, bh, 10); ctx.fill(); ctx.stroke();
      ctx.fillStyle = i === 1 ? C.blueD : C.ink2; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      wrapTextCenter(b[0], x + bw / 2, by + bh / 2, bw - 16, 18);
      if(i < 2) arrow(ctx, x + bw + 6, by + bh / 2, x + bw + 34, by + bh / 2, C.ink3, 2, 7);
    });
    ctx.textAlign = 'left';
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.fillText('适用场景', 26, 160);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText(it.use, 26, 186, W - 52, 22);
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.fillText('主要仪器 / 装置', 26, 232);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText(it.app, 26, 258, W - 52, 22);
    ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText('要点：' + it.tip, 26, 304, W - 52, 22);
    setStat('a', '分离提纯'); setStat('b', it.n); setStat('c', '依据：' + it.key); setStat('d', it.tip);
    $('fb').innerHTML = '<b>' + it.n + '</b>：' + it.use + '。依据：' + it.key + '。装置：' + it.app + '。要点：' + it.tip + '。';
  } else {
    const it = SPEC[Math.min(2, S.k)];
    ctx.fillStyle = C.blueD; ctx.font = "bold 16px 'Noto Sans SC',sans-serif"; ctx.fillText(it.n + ' → 测什么：' + it.tells, 26, 30);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText(it.how, 26, 58, W - 52, 20);
    // 谱图区域
    const x0 = 70, y0 = 96, x1 = W - 30, y1 = H - 64;
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0, y1); ctx.lineTo(x1, y1); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText(S.mode === 'spec' && S.k === 2 ? '化学位移 δ' : (S.k === 1 ? '波数 cm⁻¹' : '质荷比 m/z'), (x0 + x1) / 2, y1 + 18);
    const pk = it.peaks;
    const mn = Math.min(...pk.map(p => p[0])), mx = Math.max(...pk.map(p => p[0]));
    pk.forEach(p => {
      const x = x0 + 30 + (p[0] - mn) / (mx - mn || 1) * (x1 - x0 - 60);
      const h = (p[1] / 100) * (y1 - y0 - 40);
      ctx.strokeStyle = C.blue; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x, y1 - h); ctx.stroke();
      ctx.fillStyle = C.blueD; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(p[2], x, y1 - h - 12);
    });
    ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    wrapText(it.demo, 26, H - 28, W - 52, 20);
    setStat('a', '波谱识别'); setStat('b', it.n); setStat('c', '测：' + it.tells); setStat('d', it.demo);
    $('fb').innerHTML = '<b>' + it.n + '</b> 告诉你' + it.tells + '：' + it.how + '。' + it.demo + '。';
  }
}
function wrapTextCenter(text, cx, cy, maxW, lh){
  const lines = []; let line = '';
  for(const ch of text){ if(ctx.measureText(line + ch).width > maxW){ lines.push(line); line = ch; } else line += ch; }
  if(line) lines.push(line);
  lines.forEach((l, i) => ctx.fillText(l, cx, cy + (i - (lines.length - 1) / 2) * lh));
}
''' + WRAP,
    explain=dict(
        principle='碳原子能形成 4 个共价键，可连成直链、支链或环，还能形成双键、三键，所以同分子式的有机物可能有多种结构（同分异构体）。分离提纯利用物理性质差异：蒸馏用沸点差异、萃取用溶解度差异、重结晶用溶解度随温度变化的差异。波谱分析用来测结构：质谱测相对分子质量，红外光谱测化学键和官能团，核磁共振氢谱测氢的种类和数目比。',
        howto='点“同分异构”并拖滑杆切换 C₄H₁₀、C₅H₁₂、C₆H₁₄、C₂H₆O，看异构体列表与减碳法步骤；切到“分离提纯”看蒸馏、萃取分液、重结晶、色谱法；切到“波谱识别”看质谱、红外、核磁的示意谱图与乙醇的例子。',
        conclusion='同分异构体书写用“减碳法”：先直链，再依次减 1 个碳作支链，注意对称重复；C₄H₁₀ 有 2 种、C₅H₁₂ 有 3 种、C₆H₁₄ 有 5 种。蒸馏看沸点、萃取看溶解度、重结晶看溶解度随温度的变化。质谱最大质荷比 = 相对分子质量，红外看官能团，核磁看氢的种类与数目比。',
        pitfall='同分异构体要求分子式相同而结构不同，不是分子量相同（如乙醇与甲醚都是 C₂H₆O）；核磁共振氢谱中峰的面积比是氢原子个数比，不是峰数；质谱最大峰通常是分子离子峰，但要注意同位素峰；萃取剂不能与原溶剂互溶，且溶质在其中溶解度要大、不能发生反应；重结晶时“趁热过滤”是为了除去不溶性杂质，不是除去可溶性的目标物。',
    ),
))

# ───────────────────────── 3. 烃的结构与性质实验室（选必3 第二章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/烃的结构与性质实验室.html',
    title='烃的结构与性质实验室', subject='化学', grade='高中', topic='烃',
    difficulty='中', priority='A', cognitive='比较',
    desc='点选烷烃、烯烃、炔烃、苯、甲苯，对照结构、通式、特征反应与鉴别方法',
    sub='都是“只含碳和氢”，为什么乙烯能让溴水褪色、苯不能？',
    stats=[('a', '当前烃', '甲烷', 'var(--blue)'), ('b', '通式 / 结构', 'CₙH₂ₙ₊₂'), ('c', '特征反应', '—'), ('d', '鉴别 / 注意点', '—')],
    controls=[('buttons', 'cls', '选择烃', [('a0', '甲烷（烷烃）'), ('a1', '乙烯（烯烃）'), ('a2', '乙炔（炔烃）'), ('a3', '苯（芳香烃）'), ('a4', '甲苯')], 'a0', 'grid-column:1/-1')],
    script=r'''
const HYD = [
  {n:'甲烷（烷烃代表）', f:'CH₄', g:'CₙH₂ₙ₊₂（n≥1）', st:'饱和碳碳单键，正四面体', rx:'取代（光照与 Cl₂，产物为混合物）、燃烧（淡蓝色火焰）', dis:'不能使溴水、酸性 KMnO₄ 褪色', note:'烷烃性质稳定，是优良燃料；天然气主要成分是甲烷',
   atoms:[{x:.5,y:.5,s:'C'},{x:.5,y:.12,s:'H'},{x:.86,y:.68,s:'H'},{x:.14,y:.68,s:'H'},{x:.5,y:.88,s:'H'}], bonds:[[0,1],[0,2],[0,3],[0,4]]},
  {n:'乙烯（烯烃代表）', f:'CH₂=CH₂', g:'CₙH₂ₙ（n≥2，单烯烃）', st:'含碳碳双键 C=C，平面形分子', rx:'加成（Br₂、H₂、H₂O）、氧化（使酸性 KMnO₄ 褪色、燃烧）、加聚', dis:'能使溴的四氯化碳溶液和酸性 KMnO₄ 溶液褪色', note:'乙烯是基本化工原料，可催熟果实；产量是衡量石油化工水平的标志',
   atoms:[{x:.32,y:.5,s:'C'},{x:.68,y:.5,s:'C'},{x:.14,y:.24,s:'H'},{x:.14,y:.76,s:'H'},{x:.86,y:.24,s:'H'},{x:.86,y:.76,s:'H'}], bonds:[[0,1,2],[0,2],[0,3],[1,4],[1,5]], hl:[[0,1]]},
  {n:'乙炔（炔烃代表）', f:'CH≡CH', g:'CₙH₂ₙ₋₂（n≥2）', st:'含碳碳三键 C≡C，直线形分子', rx:'加成（与 Br₂ 1:2、H₂、HCl）、氧化（燃烧火焰明亮带浓烟）、加聚', dis:'能使溴水、酸性 KMnO₄ 褪色；氧炔焰温度很高', note:'电石与水反应制乙炔：CaC₂+2H₂O → Ca(OH)₂+C₂H₂↑',
   atoms:[{x:.28,y:.5,s:'C'},{x:.72,y:.5,s:'C'},{x:.10,y:.5,s:'H'},{x:.90,y:.5,s:'H'}], bonds:[[0,1,3],[0,2],[1,3]], hl:[[0,1]]},
  {n:'苯（芳香烃代表）', f:'C₆H₆', g:'苯环，不饱和度大但性质稳定', st:'平面正六边形，碳碳键完全相同（大 π 键）', rx:'取代（FeBr₃ 催化溴代、浓硫酸催化硝化）、加成（与 H₂ 得环己烷，Ni 催化）', dis:'不能使溴水、酸性 KMnO₄ 褪色（但能萃取溴水中的溴，上层橙红）', note:'苯有毒，不溶于水，密度比水小',
   atoms:[{x:.5,y:.22,s:'C'},{x:.76,y:.37,s:'C'},{x:.76,y:.63,s:'C'},{x:.5,y:.78,s:'C'},{x:.24,y:.63,s:'C'},{x:.24,y:.37,s:'C'},{x:.5,y:.05,s:'H'},{x:.94,y:.33,s:'H'},{x:.94,y:.67,s:'H'},{x:.5,y:.95,s:'H'},{x:.06,y:.67,s:'H'},{x:.06,y:.33,s:'H'}],
   bonds:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[0,6],[1,7],[2,8],[3,9],[4,10],[5,11]], ring:true},
  {n:'甲苯', f:'C₇H₈', g:'苯的同系物（CₙH₂ₙ₋₆）', st:'苯环 + 甲基，甲基与苯环相互影响', rx:'取代（邻/对位硝化：2,4,6-三硝基甲苯）、氧化（使酸性 KMnO₄ 褪色成苯甲酸）、加成', dis:'能使酸性 KMnO₄ 褪色（苯环上的侧链被氧化）', note:'苯的同系物：苯环上连烷基，侧链使苯环活化、苯环使侧链可被氧化',
   atoms:[{x:.46,y:.22,s:'C'},{x:.72,y:.37,s:'C'},{x:.72,y:.63,s:'C'},{x:.46,y:.78,s:'C'},{x:.20,y:.63,s:'C'},{x:.20,y:.37,s:'C'},{x:.46,y:.05,s:'H'},{x:.90,y:.33,s:'H'},{x:.90,y:.67,s:'H'},{x:.46,y:.95,s:'H'},{x:.12,y:.86,s:'C'},{x:.94,y:.86,s:'H'},{x:.94,y:.74,s:'H'},{x:.94,y:.98,s:'H'}],
   bonds:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[0,6],[1,7],[2,8],[3,9],[4,10],[4,11],[11,12],[11,13]], ring:true, hl:[[4,11]]}
];
function draw(){
  const W = cvs.getBoundingClientRect().width, m = HYD[+S.cls.slice(1)];
  ctx.clearRect(0, 0, W, H);
  setStat('a', m.n); setStat('b', m.f + ' · ' + m.g); setStat('c', m.rx); setStat('d', m.dis);
  const ox = 24, oy = 24, ow = W * 0.38, oh = H - 48;
  ctx.fillStyle = '#faf9f6'; ctx.strokeStyle = C.border; ctx.lineWidth = 1; rr(ctx, ox, oy, ow, oh, 12); ctx.fill(); ctx.stroke();
  const P = a => [ox + 20 + a.x * (ow - 40), oy + 18 + a.y * (oh - 36)];
  if(m.ring){
    const c = m.atoms.slice(0, 6).map(P); const cx = c.reduce((s, p) => s + p[0], 0) / 6, cy = c.reduce((s, p) => s + p[1], 0) / 6;
    const r = Math.hypot(c[0][0] - cx, c[0][1] - cy);
    ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(cx, cy, r * 0.55, 0, Math.PI * 2); ctx.stroke();
  }
  m.bonds.forEach(b => {
    const p1 = P(m.atoms[b[0]]), p2 = P(m.atoms[b[1]]), order = b[2] || 1;
    const isHl = m.hl && m.hl.some(h => h[0] === b[0] && h[1] === b[1]);
    ctx.strokeStyle = isHl ? C.amber : C.ink2; ctx.lineWidth = isHl ? 3 : 2;
    ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
    if(order === 2){
      const dx = p2[0] - p1[0], dy = p2[1] - p1[1], len = Math.hypot(dx, dy) || 1, nx = -dy / len * 5, ny = dx / len * 5;
      ctx.beginPath(); ctx.moveTo(p1[0] + nx, p1[1] + ny); ctx.lineTo(p2[0] + nx, p2[1] + ny); ctx.stroke();
    } else if(order === 3){
      const dx = p2[0] - p1[0], dy = p2[1] - p1[1], len = Math.hypot(dx, dy) || 1, nx = -dy / len * 5, ny = dx / len * 5;
      ctx.beginPath(); ctx.moveTo(p1[0] + nx, p1[1] + ny); ctx.lineTo(p2[0] + nx, p2[1] + ny); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(p1[0] - nx, p1[1] - ny); ctx.lineTo(p2[0] - nx, p2[1] - ny); ctx.stroke();
    }
  });
  m.atoms.forEach(a => {
    const p = P(a); ctx.fillStyle = a.s === 'C' ? C.blue : C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif";
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(a.s, p[0], p[1]);
  });
  const tx = ox + ow + 20, tw = W - tx - 16;
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blueD; ctx.font = "bold 15px 'Noto Sans SC',sans-serif"; ctx.fillText(m.n + '  ' + m.f, tx, 34);
  ctx.fillStyle = C.amber; ctx.font = "bold 12.5px 'Noto Sans SC',sans-serif"; ctx.fillText('结构：' + m.st, tx, 62);
  ctx.fillStyle = C.ink; ctx.font = "bold 12.5px 'Noto Sans SC',sans-serif"; ctx.fillText('特征反应：', tx, 92);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText(m.rx, tx, 114, tw, 20);
  ctx.fillStyle = C.teal; ctx.font = "bold 12.5px 'Noto Sans SC',sans-serif"; ctx.fillText('鉴别：', tx, 186);
  ctx.fillStyle = C.ink2; wrapText(m.dis, tx, 208, tw, 20);
  ctx.fillStyle = C.ink3; wrapText(m.note, tx, 270, tw, 20);
  $('fb').innerHTML = '<b>' + m.n + '</b>（' + m.f + '，' + m.g + '）：' + m.st + '。特征反应：' + m.rx + '。鉴别：' + m.dis + '。' + m.note + '。';
}
''' + WRAP,
    explain=dict(
        principle='烃只含碳和氢：烷烃是饱和链烃（C—C 单键，通式 CₙH₂ₙ₊₂），主要发生取代和燃烧；烯烃含碳碳双键（CₙH₂ₙ），炔烃含碳碳三键（CₙH₂ₙ₋₂），都能发生加成、氧化、加聚；苯及其同系物含苯环，易取代、难加成，苯环上的侧链（如甲基）能被酸性 KMnO₄ 氧化。',
        howto='点上方按钮在甲烷、乙烯、乙炔、苯、甲苯之间切换，看左侧结构式（琥珀色高亮的是双键、三键或侧链）和右侧通式、结构、特征反应、鉴别方法。',
        conclusion='甲烷：取代 + 燃烧，不能使溴水和酸性 KMnO₄ 褪色；乙烯：加成 + 氧化 + 加聚，能使溴水和酸性 KMnO₄ 褪色；乙炔：加成 + 氧化，燃烧火焰明亮带浓烟；苯：取代 + 加成，不能使酸性 KMnO₄ 褪色；甲苯：侧链使酸性 KMnO₄ 褪色、硝化生成 TNT。',
        pitfall='苯不能使溴水褪色，但能把溴从水中萃取出来（上层橙红，属于物理变化）；苯不能使酸性 KMnO₄ 褪色而甲苯能，原因是甲基被氧化；甲烷与 Cl₂ 的取代反应产物是 CH₃Cl、CH₂Cl₂、CHCl₃、CCl₄ 和 HCl 的混合物；乙烯使溴水褪色是加成反应，使酸性 KMnO₄ 褪色是氧化反应，两者要区分；乙炔与 Br₂ 可以 1:1 或 1:2 加成。',
    ),
))

# ───────────────────────── 4. 烃的衍生物官能团实验室（选必3 第三章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/烃的衍生物官能团实验室.html',
    title='烃的衍生物官能团实验室', subject='化学', grade='高中', topic='烃的衍生物',
    difficulty='中', priority='A', cognitive='归纳',
    desc='沿“卤代烃 → 醇 → 醛 → 羧酸 → 酯”的转化链点选物质，看官能团与特征反应如何决定性质',
    sub='乙醇、苯酚、乙酸都有 —OH，为什么一个显中性、一个显弱酸性、一个显强酸性？',
    stats=[('a', '当前物质', '溴乙烷', 'var(--blue)'), ('b', '官能团', '—'), ('c', '特征反应', '—'), ('d', '注意点', '—')],
    controls=[('buttons', 'sub', '选择衍生物', [('hal', '溴乙烷'), ('ol', '乙醇'), ('ph', '苯酚'), ('ald', '乙醛'), ('acid', '乙酸'), ('est', '乙酸乙酯')], 'hal', 'grid-column:1/-1')],
    script=r'''
const SUB = {
  hal:{n:'溴乙烷 C₂H₅Br', g:'碳溴键 —Br（卤素原子）', rx:'水解（NaOH 水溶液，加热）：C₂H₅Br+NaOH → C₂H₅OH+NaBr；消去（NaOH 乙醇溶液，加热）：CH₃CH₂Br+NaOH → CH₂=CH₂↑+NaBr+H₂O', note:'卤代烃是连接烃与烃的衍生物的桥梁；水解与消去条件不同（溶剂不同）', step:0},
  ol:{n:'乙醇 C₂H₅OH', g:'羟基 —OH（醇羟基）', rx:'与 Na 放 H₂；催化氧化为乙醛（Cu/Ag 加热）；与乙酸酯化；分子内脱水成乙烯（170℃）、分子间脱水成乙醚（140℃）', note:'醇羟基中的氢不如水活泼，乙醇显中性；与钠反应比水缓和', step:1},
  ph:{n:'苯酚 C₆H₅OH', g:'酚羟基 —OH（直接连在苯环上）', rx:'弱酸性（酸性弱于碳酸，能与 NaOH 反应但不与 NaHCO₃ 放 CO₂）；与浓溴水生成白色 2,4,6-三溴苯酚沉淀；显色反应（遇 FeCl₃ 显紫色）', note:'苯环使羟基的 O—H 更易电离，所以苯酚显弱酸性；苯酚有毒、易被氧化呈粉红色', step:1},
  ald:{n:'乙醛 CH₃CHO', g:'醛基 —CHO', rx:'氧化：银镜反应（银氨溶液、水浴加热）、与新制 Cu(OH)₂ 共热生成砖红色 Cu₂O；催化加氢还原为乙醇', note:'醛基既有氧化性又有还原性；银镜反应需碱性环境、水浴加热、不能振荡', step:2},
  acid:{n:'乙酸 CH₃COOH', g:'羧基 —COOH', rx:'显酸性（使石蕊变红、与 Na₂CO₃/NaHCO₃ 放 CO₂）；与乙醇酯化（浓硫酸、加热，可逆）；与 NaOH 中和', note:'羧基中羟基的氢易电离；酯化时“酸脱羟基、醇脱氢”', step:3},
  est:{n:'乙酸乙酯 CH₃COOC₂H₅', g:'酯基 —COO—', rx:'水解：酸性条件可逆（生成乙酸和乙醇），碱性条件（NaOH）不可逆（生成乙酸钠和乙醇）；酯化反应可逆', note:'酯化与水解互为逆反应；饱和 Na₂CO₃ 溶液用于吸收乙酸乙酯中的乙酸和乙醇', step:4}
};
const CHAIN = ['卤代烃', '醇（酚）', '醛', '羧酸', '酯'];
function draw(){
  const W = cvs.getBoundingClientRect().width, it = SUB[S.sub];
  ctx.clearRect(0, 0, W, H);
  // 转化链
  const n = CHAIN.length, bw = Math.min(140, (W - 60 - (n - 1) * 26) / n), by = 34, bh = 44;
  const x0 = (W - (n * bw + (n - 1) * 26)) / 2;
  CHAIN.forEach((c, i) => {
    const x = x0 + i * (bw + 26), on = i === it.step;
    ctx.fillStyle = on ? C.blue : '#f2f0ea'; ctx.strokeStyle = on ? C.blue : C.border; ctx.lineWidth = 1.5;
    rr(ctx, x, by, bw, bh, 10); ctx.fill(); ctx.stroke();
    ctx.fillStyle = on ? '#fff' : C.ink2; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(c, x + bw / 2, by + bh / 2);
    if(i < n - 1) arrow(ctx, x + bw + 3, by + bh / 2, x + bw + 23, by + bh / 2, C.ink3, 2, 6);
  });
  // 详情
  ctx.textAlign = 'left';
  ctx.fillStyle = C.blueD; ctx.font = "bold 17px 'Noto Sans SC',sans-serif"; ctx.fillText(it.n, 26, 120);
  ctx.fillStyle = C.amber; ctx.font = "bold 13.5px 'Noto Sans SC',sans-serif"; ctx.fillText('官能团：' + it.g, 26, 152);
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText('特征反应：', 26, 188);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText(it.rx, 26, 212, W - 52, 21);
  const yAfter = 212 + Math.ceil(ctx.measureText(it.rx).width / (W - 52)) * 21 + 14;
  ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText('注意：' + it.note, 26, Math.min(yAfter, H - 40), W - 52, 21);
  setStat('a', it.n.split(' ')[0]); setStat('b', it.g); setStat('c', it.rx.split('；')[0]); setStat('d', it.note);
  $('fb').innerHTML = '<b>' + it.n + '</b>：官能团是' + it.g + '。特征反应：' + it.rx + '。注意：' + it.note + '。';
}
''' + WRAP,
    explain=dict(
        principle='烃分子中的氢被其他原子或原子团取代，得到烃的衍生物；决定其化学性质的原子或原子团叫官能团。常见转化：卤代烃水解得醇、醇氧化得醛、醛氧化得羧酸、羧酸与醇酯化得酯；苯环上的氢被羟基取代得苯酚。官能团不同或连的基团不同，性质就不同。',
        howto='点上方按钮在溴乙烷、乙醇、苯酚、乙醛、乙酸、乙酸乙酯之间切换，看上方转化链高亮当前物质，下方读数与文字给出官能团、特征反应和注意点。',
        conclusion='卤代烃：水解（NaOH 水溶液）与消去（NaOH 乙醇溶液）；醇：与钠反应、催化氧化、酯化；苯酚：弱酸性、与浓溴水生成白色沉淀、遇 FeCl₃ 显紫色；乙醛：银镜反应、与新制 Cu(OH)₂ 生成砖红色沉淀；乙酸：显酸性、酯化；酯：酸性可逆水解、碱性不可逆水解。',
        pitfall='乙醇和苯酚都有 —OH，但乙醇显中性、苯酚显弱酸性（苯环影响羟基）；苯酚酸性弱于碳酸，所以苯酚钠溶液中通 CO₂ 只生成 NaHCO₃ 和苯酚，不会放出 CO₂；乙醛的银镜反应必须在碱性条件下水浴加热，且试管不能振荡；酯化反应中浓硫酸作催化剂和吸水剂，是可逆反应；乙酸乙酯在 NaOH 溶液中水解不可逆（生成乙酸钠，不能恢复乙酸乙酯）。',
    ),
))

# ───────────────────────── 5. 糖类油脂蛋白质实验室（选选3 第四章 生物大分子）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/糖类油脂蛋白质实验室.html',
    title='糖类油脂蛋白质实验室', subject='化学', grade='高中', topic='生物大分子',
    difficulty='中', priority='A', cognitive='比较',
    desc='点选葡萄糖、蔗糖、淀粉、纤维素、油脂、氨基酸、蛋白质，看水解产物与特征检验现象',
    sub='葡萄糖和淀粉都能发生银镜反应吗？怎么区分羊毛和棉线？',
    stats=[('a', '当前物质', '葡萄糖', 'var(--blue)'), ('b', '类别', '—'), ('c', '水解产物', '—'), ('d', '特征检验', '—')],
    controls=[('buttons', 'sub', '选择物质', [('glu', '葡萄糖'), ('suc', '蔗糖'), ('mal', '麦芽糖'), ('sta', '淀粉'), ('cel', '纤维素'), ('oil', '油脂'), ('aa', '氨基酸'), ('pro', '蛋白质')], 'glu', 'grid-column:1/-1')],
    script=r'''
const BIO = {
  glu:{n:'葡萄糖', f:'C₆H₁₂O₆', cls:'单糖（不能水解）', hyd:'不能水解（本身是单糖）', tests:[['银镜反应', '产生光亮银镜', 1, C.ink2], ['新制 Cu(OH)₂ 共热', '生成砖红色 Cu₂O 沉淀', 1, C.red], ['碘水', '不变蓝', 0, C.ink3]], note:'葡萄糖是多羟基醛，既有醛基又有羟基，属于还原性糖；是人体重要的供能物质'},
  suc:{n:'蔗糖', f:'C₁₂H₂₂O₁₁', cls:'二糖', hyd:'水解生成 1 分子葡萄糖 + 1 分子果糖', tests:[['银镜反应', '不产生银镜（非还原性糖）', 0, C.ink3], ['新制 Cu(OH)₂ 共热', '无砖红色沉淀（水解后才反应）', 0, C.ink3], ['碘水', '不变蓝', 0, C.ink3]], note:'蔗糖是非还原性糖，水解后产物有还原性；红糖、白糖、冰糖主要成分都是蔗糖'},
  mal:{n:'麦芽糖', f:'C₁₂H₂₂O₁₁', cls:'二糖（还原性糖）', hyd:'水解生成 2 分子葡萄糖', tests:[['银镜反应', '产生光亮银镜', 1, C.ink2], ['新制 Cu(OH)₂ 共热', '生成砖红色 Cu₂O 沉淀', 1, C.red], ['碘水', '不变蓝', 0, C.ink3]], note:'麦芽糖是还原性糖，与蔗糖互为同分异构体；由淀粉水解制得'},
  sta:{n:'淀粉', f:'(C₆H₁₀O₅)ₙ', cls:'多糖（天然高分子）', hyd:'水解最终生成葡萄糖', tests:[['银镜反应', '不反应（水解后能反应）', 0, C.ink3], ['新制 Cu(OH)₂ 共热', '不反应（水解后能反应）', 0, C.ink3], ['碘水', '变蓝（特征反应）', 1, C.blue]], note:'淀粉遇碘变蓝；水解先生成糊精、麦芽糖，最终成葡萄糖；是绿色植物光合作用的产物'},
  cel:{n:'纤维素', f:'(C₆H₁₀O₅)ₙ', cls:'多糖（天然高分子）', hyd:'水解最终生成葡萄糖（需较浓硫酸、加热）', tests:[['银镜反应', '不反应（水解后能反应）', 0, C.ink3], ['新制 Cu(OH)₂ 共热', '不反应（水解后能反应）', 0, C.ink3], ['碘水', '不变蓝', 0, C.ink3]], note:'纤维素与淀粉都是 (C₆H₁₀O₅)ₙ 但 n 不同、结构不同；人体不能消化纤维素，但能促进肠道蠕动'},
  oil:{n:'油脂', f:'高级脂肪酸甘油酯', cls:'酯类（不属于高分子）', hyd:'碱性水解（皂化）生成高级脂肪酸盐（肥皂）+ 甘油；酸性水解生成高级脂肪酸 + 甘油', tests:[['银镜反应', '不反应', 0, C.ink3], ['新制 Cu(OH)₂ 共热', '不反应', 0, C.ink3], ['碘水 / 溴水', '植物油含不饱和键，能使溴水褪色（可加成氢化）', 1, C.teal]], note:'油（液态，含不饱和键）与脂肪（固态，饱和）统称油脂；皂化反应制肥皂；油脂不是高分子'},
  aa:{n:'氨基酸', f:'R—CH(NH₂)—COOH', cls:'两性化合物', hyd:'脱水缩合成多肽/蛋白质', tests:[['与酸反应', '氨基 —NH₂ 显碱性，与 HCl 反应', 1, C.teal], ['与碱反应', '羧基 —COOH 显酸性，与 NaOH 反应', 1, C.blue], ['缩合', '两个氨基酸脱去 1 分子水形成肽键 —CO—NH—', 1, C.amber]], note:'氨基酸既有氨基又有羧基，具有两性；人体必需的氨基酸共 8 种'},
  pro:{n:'蛋白质', f:'天然高分子', cls:'高分子化合物', hyd:'水解最终生成氨基酸（酶、酸、碱催化）', tests:[['盐析', '加轻金属盐（如 Na₂SO₄）析出，加水可再溶（可逆）', 1, C.teal], ['变性', '加热、重金属盐、强酸强碱、酒精使蛋白质失去活性（不可逆）', 1, C.red], ['颜色 / 灼烧', '遇浓硝酸变黄；灼烧有烧焦羽毛味', 1, C.amber]], note:'蛋白质由氨基酸脱水缩合而成，含肽键；酶是特殊的蛋白质，具有催化活性和专一性'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width, b = BIO[S.sub];
  ctx.clearRect(0, 0, W, H);
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blueD; ctx.font = "bold 18px 'Noto Sans SC',sans-serif"; ctx.fillText(b.n + '  ' + b.f, 26, 32);
  ctx.fillStyle = C.amber; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText(b.cls, 26, 60);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText('水解：' + b.hyd, 26, 88, W - 52, 20);
  // 检验卡片
  const y0 = 130, rh = 54;
  b.tests.forEach((t, i) => {
    const y = y0 + i * (rh + 8);
    ctx.fillStyle = t[2] ? '#f4faf7' : '#faf9f6'; ctx.strokeStyle = t[2] ? C.teal : C.border; ctx.lineWidth = 1.3;
    rr(ctx, 26, y, W - 52, rh, 10); ctx.fill(); ctx.stroke();
    ctx.fillStyle = t[2] ? C.teal : C.ink3; ctx.beginPath(); ctx.arc(50, y + rh / 2, 13, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText(t[2] ? '✓' : '×', 50, y + rh / 2);
    ctx.textAlign = 'left'; ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText(t[0], 76, y + 18);
    ctx.fillStyle = t[2] ? C.ink2 : C.ink3; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; ctx.fillText(t[1], 76, y + 38);
  });
  const yn = y0 + b.tests.length * (rh + 8) + 8;
  ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif"; wrapText('提示：' + b.note, 26, Math.min(yn, H - 24), W - 52, 20);
  setStat('a', b.n); setStat('b', b.cls); setStat('c', b.hyd); setStat('d', b.tests.map(t => (t[2] ? '✓ ' : '✗ ') + t[0]).join(' '));
  $('fb').innerHTML = '<b>' + b.n + '</b>（' + b.f + '）：' + b.cls + '。水解：' + b.hyd + '。' + b.note + '。';
}
''' + WRAP,
    explain=dict(
        principle='糖类是多羟基醛或多羟基酮及其缩合物：葡萄糖是单糖（还原性糖），蔗糖、麦芽糖是二糖，淀粉、纤维素是多糖（天然高分子），二糖和多糖能水解生成葡萄糖。油脂是高级脂肪酸与甘油形成的酯，碱性水解（皂化）生成肥皂和甘油。氨基酸既有氨基（碱性）又有羧基（酸性），脱水缩合形成肽键，进而构成蛋白质。',
        howto='点上方按钮在葡萄糖、蔗糖、麦芽糖、淀粉、纤维素、油脂、氨基酸、蛋白质之间切换，看类别、水解产物，以及下方检验卡片（✓ 表示有该现象、× 表示没有）和底部提示。',
        conclusion='葡萄糖、麦芽糖是还原性糖（能发生银镜反应、与新制 Cu(OH)₂ 生成砖红色沉淀），蔗糖、淀粉、纤维素本身不还原，水解后才有还原性；淀粉遇碘变蓝；油脂碱性水解成肥皂和甘油；氨基酸两性，蛋白质能盐析（可逆）和变性（不可逆），灼烧有烧焦羽毛味。',
        pitfall='淀粉和纤维素虽然通式都是 (C₆H₁₀O₅)ₙ，但 n 不同、结构不同，不是同分异构体；油脂不是高分子化合物；蔗糖是非还原性糖，不能直接发生银镜反应；蛋白质盐析是可逆的物理过程（可再溶），变性是不可逆的化学过程；浓硝酸使蛋白质变黄是显色反应，灼烧烧焦羽毛味可用于鉴别羊毛（蛋白质）与棉线（纤维素）。',
    ),
))

# ───────────────────────── 6. 合成高分子实验室（选必3 第五章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/合成高分子实验室.html',
    title='合成高分子实验室', subject='化学', grade='高中', topic='合成高分子',
    difficulty='中', priority='B', cognitive='比较',
    desc='对比加聚与缩聚两类反应，看单体怎样变成链节，三大合成材料分别属于哪一类',
    sub='乙烯变成聚乙烯，为什么没有副产物？而合成涤纶却要脱掉小分子？',
    stats=[('a', '当前高分子', '聚乙烯', 'var(--blue)'), ('b', '反应类型', '加聚反应'), ('c', '单体 → 链节', '—'), ('d', '特点 / 用途', '—')],
    controls=[('buttons', 'poly', '选择高分子', [('pe', '聚乙烯'), ('pvc', '聚氯乙烯'), ('ps', '聚苯乙烯'), ('ptfe', '聚四氟乙烯'), ('pet', '涤纶 PET'), ('n66', '尼龙 66'), ('pf', '酚醛树脂')], 'pe', 'grid-column:1/-1')],
    script=r'''
const POLY = {
  pe:{n:'聚乙烯', t:'加聚', mono:'CH₂=CH₂（乙烯）', unit:'—CH₂—CH₂—', eq:'n CH₂=CH₂ →(催化剂) [CH₂—CH₂]ₙ', note:'链节主链 2 个碳；聚乙烯可制食品袋、薄膜，是三大合成材料中塑料的一种', kind:'plastic'},
  pvc:{n:'聚氯乙烯', t:'加聚', mono:'CH₂=CHCl（氯乙烯）', unit:'—CH₂—CHCl—', eq:'n CH₂=CHCl →(催化剂) [CH₂—CHCl]ₙ', note:'链节主链 2 个碳，含氯原子；用于管材、电线绝缘层，不宜包装食品', kind:'plastic'},
  ps:{n:'聚苯乙烯', t:'加聚', mono:'C₆H₅—CH=CH₂（苯乙烯）', unit:'—CH₂—CH(C₆H₅)—', eq:'n C₆H₅CH=CH₂ → [CH₂—CH(C₆H₅)]ₙ', note:'链节主链 2 个碳，侧链是苯环；可制泡沫塑料、包装材料', kind:'plastic'},
  ptfe:{n:'聚四氟乙烯', t:'加聚', mono:'CF₂=CF₂（四氟乙烯）', unit:'—CF₂—CF₂—', eq:'n CF₂=CF₂ → [CF₂—CF₂]ₙ', note:'耐高温、耐腐蚀、不粘锅涂层（特氟龙）；链节主链 2 个碳', kind:'plastic'},
  pet:{n:'涤纶（聚对苯二甲酸乙二醇酯）', t:'缩聚', mono:'HOOC—C₆H₄—COOH + HO—CH₂CH₂—OH', unit:'—OC—C₆H₄—CO—O—CH₂CH₂—O—', eq:'n HOOC—C₆H₄—COOH + n HOCH₂CH₂OH → [OC—C₆H₄—CO—O—CH₂CH₂—O]ₙ + (2n−1)H₂O', note:'缩聚反应生成高分子同时脱去小分子（H₂O）；涤纶是合成纤维，做衣料、绳索', kind:'fiber'},
  n66:{n:'尼龙 66（聚酰胺 66）', t:'缩聚', mono:'HOOC—(CH₂)₄—COOH + H₂N—(CH₂)₆—NH₂', unit:'—OC—(CH₂)₄—CO—NH—(CH₂)₆—NH—', eq:'n HOOC—(CH₂)₄—COOH + n H₂N—(CH₂)₆—NH₂ → [OC—(CH₂)₄—CO—NH—(CH₂)₆—NH]ₙ + (2n−1)H₂O', note:'含肽键（酰胺键）；强度高、耐磨，用于绳索、轮胎帘子线、纺织', kind:'fiber'},
  pf:{n:'酚醛树脂', t:'缩聚', mono:'C₆H₅OH（苯酚）+ HCHO（甲醛）', unit:'—C₆H₃(OH)—CH₂—', eq:'n C₆H₅OH + n HCHO →(酸或碱催化) [C₆H₃(OH)—CH₂]ₙ + (n−1)H₂O', note:'由苯酚与甲醛缩聚而成；热固性塑料，用于电器开关、插座（电木）', kind:'plastic'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width, p = POLY[S.poly];
  ctx.clearRect(0, 0, W, H);
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blueD; ctx.font = "bold 17px 'Noto Sans SC',sans-serif"; ctx.fillText(p.n, 26, 30);
  const isAdd = p.t === '加聚';
  ctx.fillStyle = isAdd ? C.teal : C.amber; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
  ctx.fillText(p.t + '反应' + (isAdd ? '（只有一种单体，不脱小分子）' : '（两种单体，脱去小分子）'), 26, 58);
  // 单体 → 链节 流程
  const bw = (W - 52 - 70) / 2, by = 86, bh = 78;
  ctx.fillStyle = '#f2f0ea'; ctx.strokeStyle = C.border; ctx.lineWidth = 1.4; rr(ctx, 26, by, bw, bh, 10); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.fillText('单体', 38, by + 16);
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'JetBrains Mono','Noto Sans SC',sans-serif"; wrapText(p.mono, 38, by + 42, bw - 24, 20);
  arrow(ctx, 26 + bw + 8, by + bh / 2, 26 + bw + 52, by + bh / 2, C.ink3, 2.5, 9);
  const x2 = 26 + bw + 70;
  ctx.fillStyle = isAdd ? '#f1faf6' : '#fdf6ec'; ctx.strokeStyle = isAdd ? C.teal : C.amber; rr(ctx, x2, by, bw, bh, 10); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink3; ctx.font = "11.5px 'Noto Sans SC',sans-serif"; ctx.fillText('链节（重复单元）', x2 + 12, by + 16);
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'JetBrains Mono','Noto Sans SC',sans-serif"; wrapText(p.unit, x2 + 12, by + 42, bw - 24, 20);
  // 链节数示意
  const y3 = by + bh + 30;
  ctx.fillStyle = C.ink2; ctx.font = "13px 'JetBrains Mono','Noto Sans SC',sans-serif";
  wrapText('… — 链节 — 链节 — 链节 — …  （n 个链节连成长链，n 可达几千~几十万）', 26, y3, W - 52, 22);
  // 方程式
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText('化学方程式：', 26, y3 + 50);
  ctx.fillStyle = C.ink; ctx.font = "13px 'JetBrains Mono','Noto Sans SC',sans-serif"; wrapText(p.eq, 26, y3 + 76, W - 52, 22);
  const y5 = y3 + 76 + Math.ceil(ctx.measureText(p.eq).width / (W - 52)) * 22 + 16;
  ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif"; wrapText('说明：' + p.note, 26, Math.min(y5, H - 24), W - 52, 20);
  setStat('a', p.n); setStat('b', p.t + '反应'); setStat('c', p.mono + ' → ' + p.unit); setStat('d', p.note);
  $('fb').innerHTML = '<b>' + p.n + '</b>：' + p.t + '反应。单体：' + p.mono + '；链节：' + p.unit + '。方程式：' + p.eq + '。' + p.note + '。';
}
''' + WRAP,
    explain=dict(
        principle='合成高分子由小分子单体通过聚合反应生成。加聚反应：含碳碳双键（或三键）的单体相互加成连成长链，没有小分子副产物，链节与单体组成相同；缩聚反应：单体间脱去小分子（H₂O、HCl 等）形成高分子，链节与单体组成不同，常含酯键、肽键等。',
        howto='点上方按钮在聚乙烯、聚氯乙烯、聚苯乙烯、聚四氟乙烯、涤纶、尼龙 66、酚醛树脂之间切换，看反应类型、单体与链节的对照、链节数示意和化学方程式。',
        conclusion='加聚：乙烯→聚乙烯、氯乙烯→聚氯乙烯、苯乙烯→聚苯乙烯、四氟乙烯→聚四氟乙烯；缩聚：对苯二甲酸+乙二醇→涤纶、己二酸+己二胺→尼龙 66、苯酚+甲醛→酚醛树脂。加聚产物链节与单体组成相同，缩聚产物链节比单体总组成少小分子。',
        pitfall='判断加聚还是缩聚：看单体是否只有碳碳双键/三键（加聚），是否有 —COOH、—OH、—NH₂ 等能缩合脱小分子的基团（缩聚）；聚乙烯链节是 —CH₂—CH₂—，聚氯乙烯是 —CH₂—CHCl—，不要把 Cl 写掉；油脂、淀粉、蛋白质是天然高分子，而油脂不是高分子；酚醛树脂是热固性塑料，受热不熔融；合成纤维（涤纶、尼龙）属于三大合成材料之一，但聚乙烯、聚氯乙烯是塑料。',
    ),
))
