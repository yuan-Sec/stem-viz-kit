# -*- coding: utf-8 -*-
"""化学 · 补齐：初中化学与生活 + 高中必修二四章（非金属、能量、有机、可持续发展）。"""
import mini

TOOLS = []

# ───────────────────────── 1. 营养素与化学材料实验室（初中 第十二单元 化学与生活）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/初中/营养素与化学材料实验室.html',
    title='营养素与化学材料实验室', subject='化学', grade='初中', topic='化学与生活',
    difficulty='低', priority='B', cognitive='比较',
    desc='点选六大营养素与三大合成材料，看供能占比与材料来源，建立“食物—营养素—材料”的分类观',
    sub='米饭、鸡蛋、蔬菜里分别有什么？塑料、尼龙、轮胎又从哪里来？',
    stats=[('cur', '当前物质', '糖类', 'var(--blue)'), ('role', '主要作用', '—'),
           ('src', '主要来源', '—'), ('tip', '记忆点', '—')],
    controls=[('buttons', 'item', '选择物质（营养素 / 合成材料）', [
        ('carb', '糖类'), ('fat', '油脂'), ('prot', '蛋白质'), ('vit', '维生素'),
        ('min', '无机盐'), ('water', '水'), ('plastic', '塑料'), ('fiber', '合成纤维'), ('rubber', '合成橡胶')],
        'carb', 'grid-column:1/-1')],
    script=r'''
const ITEMS = {
  carb:{n:'糖类', role:'人体最主要的供能物质（约占 60%~70%）', src:'米饭、面条、馒头、马铃薯', tip:'淀粉、葡萄糖、蔗糖都属于糖类，过量会转化为脂肪', pct:60},
  fat:{n:'油脂', role:'备用能源物质，也是细胞膜的成分', src:'食用油、肥肉、花生、大豆', tip:'等质量油脂完全氧化放热约为糖类的 2 倍', pct:25},
  prot:{n:'蛋白质', role:'构成细胞的基础物质，参与生长、修复与供能', src:'鸡蛋、牛奶、瘦肉、鱼、大豆', tip:'遇重金属盐、强酸强碱会变性；水解最终产物是氨基酸', pct:15},
  vit:{n:'维生素', role:'调节新陈代谢、预防疾病，本身不供能', src:'新鲜蔬菜、水果、动物肝脏', tip:'缺维A夜盲症、缺维C坏血病、缺维D佝偻病', pct:0},
  min:{n:'无机盐', role:'构成骨骼、维持体液平衡与生理功能', src:'食盐、牛奶、海带、动物肝脏', tip:'缺钙佝偻病/骨质疏松、缺铁贫血、缺碘甲状腺肿大', pct:0},
  water:{n:'水', role:'约占体重 60%~70%，运输营养、调节体温', src:'饮水、汤、水果蔬菜', tip:'属于六大营养素，但本身不供能', pct:0},
  plastic:{n:'塑料', role:'三大合成材料之一，可制薄膜、管材、电器外壳', src:'聚乙烯、聚氯乙烯、聚丙烯', tip:'聚乙烯可制食品袋；“白色污染”指废弃塑料造成的污染', pct:0},
  fiber:{n:'合成纤维', role:'强度高、耐磨、不易皱，可制衣物、绳索', src:'涤纶、锦纶（尼龙）、腈纶', tip:'吸湿性、透气性不如棉、麻等天然纤维', pct:0},
  rubber:{n:'合成橡胶', role:'弹性好、耐磨，用于轮胎、密封圈、鞋底', src:'丁苯橡胶、顺丁橡胶', tip:'天然橡胶来自橡胶树，合成橡胶由石油化工制得', pct:0}
};
function draw(){
  const W = cvs.getBoundingClientRect().width, it = ITEMS[S.item];
  ctx.clearRect(0, 0, W, H);
  setStat('cur', it.n); setStat('role', it.role); setStat('src', it.src); setStat('tip', it.tip);
  ctx.textBaseline = 'middle';
  const isNut = ['carb','fat','prot','vit','min','water'].indexOf(S.item) >= 0;
  if(isNut){
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('三大供能营养素的供能占比（每天）', 24, 34);
    const bx = 24, by = 70, bw = W - 48, bh = 46;
    const segs = [['carb', C.blue, 60, '糖类 60%'], ['fat', C.amber, 25, '油脂 25%'], ['prot', C.teal, 15, '蛋白质 15%']];
    let x = bx;
    segs.forEach(s => {
      const w = bw * s[2] / 100;
      ctx.fillStyle = s[1]; ctx.globalAlpha = (S.item === s[0]) ? 1 : 0.28;
      rr(ctx, x, by, w - 2, bh, 6); ctx.fill(); ctx.globalAlpha = 1;
      ctx.fillStyle = (S.item === s[0]) ? '#fff' : C.ink; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(s[3], x + (w - 2) / 2, by + bh / 2);
      x += w;
    });
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    const extra = {vit:'维生素、无机盐、水不供能，但缺一不可：它们参与调节、构成组织、运输物质。',
                   min:'无机盐与维生素需要量很小，但作用不可替代。', water:'水不提供能量，却是六大营养素之一。',
                   carb:'淀粉遇碘变蓝；葡萄糖是人体可直接吸收的糖。', fat:'油脂难溶于水，易溶于汽油、四氯化碳等有机溶剂。',
                   prot:'灼烧蛋白质有烧焦羽毛的气味，可用于鉴别羊毛与合成纤维。'}[S.item];
    ctx.fillText(extra, 24, by + bh + 34);
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('点击上方按钮切换营养素或合成材料', 24, H - 22);
  } else {
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('三大合成材料的来源（石油化工）', 24, 34);
    const boxes = [['石油、煤、天然气', 24, C.ink2], ['裂解 → 小分子', 0, C.ink2], ['塑料 / 合成纤维 / 合成橡胶', 0, C.blue]];
    const bw = (W - 48 - 60) / 3, by = 92, bh = 56;
    const names = ['石油、煤、天然气', '裂解成小分子', '三大合成材料'];
    names.forEach((nm, i) => {
      const x = 24 + i * (bw + 30);
      const on = (i === 2) || (i === 2 && S.item);
      ctx.fillStyle = (i === 2) ? C.blueL : '#f2f0ea';
      ctx.strokeStyle = (i === 2) ? C.blue : C.border; ctx.lineWidth = 1.5;
      rr(ctx, x, by, bw, bh, 10); ctx.fill(); ctx.stroke();
      ctx.fillStyle = (i === 2) ? C.blueD : C.ink2; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
      ctx.fillText(nm, x + bw / 2, by + bh / 2);
      if(i < 2) arrow(ctx, x + bw + 4, by + bh / 2, x + bw + 26, by + bh / 2, C.ink3, 2, 7);
    });
    const y2 = by + bh + 40;
    ctx.textAlign = 'left'; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillStyle = C.teal;
    ctx.fillText('当前：' + it.n, 24, y2);
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    ctx.fillText('代表物质：' + it.src, 24, y2 + 26);
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('三大合成材料都以石油、煤、天然气为原料，通过化学方法合成。', 24, H - 22);
  }
}
''',
    explain=dict(
        principle='食物中的六大营养素是糖类、油脂、蛋白质、维生素、无机盐和水；其中糖类、油脂、蛋白质能为人体提供能量（糖类约占 60%~70%）。合成材料包括塑料、合成纤维、合成橡胶三大类，都以石油、煤、天然气为原料经化工合成。',
        howto='点上方按钮在糖类、油脂、蛋白质、维生素、无机盐、水与塑料、合成纤维、合成橡胶之间切换，看上方读数卡（主要作用 / 来源 / 记忆点）和画布上的供能占比条或来源流程图。',
        conclusion='糖类是最主要的供能物质、油脂是备用能源、蛋白质构成细胞；维生素、无机盐、水不供能但不可缺少。塑料、合成纤维、合成橡胶属于三大合成材料，都来自石油化工。',
        pitfall='水是无机物，但属于六大营养素之一；维生素不是供能物质；合成纤维（涤纶、尼龙）不是天然纤维，鉴别可用灼烧法——羊毛有烧焦羽毛味、合成纤维熔融成硬球；“白色污染”指废弃塑料污染，不是白色垃圾。',
    ),
))

# ───────────────────────── 2. 硫氮硅价类二维图实验室（必修二 第五章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/硫氮硅价类二维图实验室.html',
    title='硫氮硅价类二维图实验室', subject='化学', grade='高中', topic='非金属元素',
    difficulty='中', priority='A', cognitive='比较',
    desc='在“价—类二维图”上定位硫、氮、硅的常见物质，理解同种元素不同价态与类别的转化关系',
    sub='SO₂ 为什么既像酸又像碱？氮的价态从 −3 到 +5，各自对应什么物质？',
    stats=[('cur', '当前物质', 'H₂S', 'var(--blue)'), ('val', '化合价', '−2'), ('cat', '物质类别', '氢化物'),
           ('note', '典型性质 / 用途', '—')],
    controls=[('buttons', 'el', '选择元素', [('S', '硫 S'), ('N', '氮 N'), ('Si', '硅 Si')], 'S', 'grid-column:1/-1'),
              ('range', 'idx', '沿价类二维图移动（按价态与类别排序）', 0, 7, 1, 0, '', 'grid-column:1/-1')],
    script=r'''
const DATA = {
  S: {name:'硫', pts:[
    {f:'H₂S', v:-2, c:0, n:'有臭鸡蛋气味的气体，水溶液呈弱酸性，具有还原性', r:'H₂S 燃烧：2H₂S+3O₂ → 2SO₂+2H₂O（O₂ 不足生成 S）'},
    {f:'S', v:0, c:1, n:'淡黄色固体，不溶于水，易溶于 CS₂；既有氧化性又有还原性', r:'与金属：Fe+S → FeS（生成 +2 价铁）'},
    {f:'SO₂', v:4, c:2, n:'无色有刺激性气味的气体，酸性氧化物，漂白性（化合型）', r:'2SO₂+O₂ ⇌ 2SO₃（催化剂、加热）；SO₂+H₂O ⇌ H₂SO₃'},
    {f:'SO₃', v:6, c:2, n:'白色固体，极易溶于水并放出大量热', r:'SO₃+H₂O → H₂SO₄'},
    {f:'H₂SO₃', v:4, c:3, n:'弱酸，不稳定，易分解', r:'H₂SO₃ ⇌ SO₂+H₂O'},
    {f:'H₂SO₄', v:6, c:3, n:'强酸，浓硫酸有吸水性、脱水性和强氧化性', r:'Cu+2H₂SO₄(浓) → CuSO₄+SO₂↑+2H₂O'},
    {f:'Na₂SO₃', v:4, c:4, n:'亚硫酸盐，具有还原性，可被氧化为硫酸盐', r:'Na₂SO₃+H₂O+SO₂ → 2NaHSO₃'},
    {f:'Na₂SO₄', v:6, c:4, n:'硫酸盐，性质稳定，可溶', r:'Ba²⁺+SO₄²⁻ → BaSO₄↓（不溶于稀硝酸）'}
  ]},
  N: {name:'氮', pts:[
    {f:'NH₃', v:-3, c:0, n:'无色有刺激性气味的气体，极易溶于水，水溶液呈碱性', r:'NH₃+H₂O ⇌ NH₃·H₂O ⇌ NH₄⁺+OH⁻'},
    {f:'N₂', v:0, c:1, n:'无色无味气体，化学性质稳定（N≡N 键能大）', r:'N₂+3H₂ ⇌ 2NH₃（高温高压、催化剂）'},
    {f:'NO', v:2, c:2, n:'无色气体，难溶于水，遇空气立即变红棕色', r:'2NO+O₂ → 2NO₂'},
    {f:'NO₂', v:4, c:2, n:'红棕色有刺激性气味的气体，与水反应生成硝酸和 NO', r:'3NO₂+H₂O → 2HNO₃+NO'},
    {f:'HNO₃', v:5, c:3, n:'强酸，具有强氧化性和不稳定性，见光分解', r:'Cu+4HNO₃(浓) → Cu(NO₃)₂+2NO₂↑+2H₂O'},
    {f:'NH₄Cl', v:-3, c:4, n:'铵盐，受热易分解，与碱共热放出氨气', r:'NH₄Cl+NaOH → NaCl+NH₃↑+H₂O（加热）'},
    {f:'NaNO₃', v:5, c:4, n:'硝酸盐，易溶于水，受热易分解', r:'2NaNO₃ → 2NaNO₂+O₂↑（加热）'},
    {f:'N₂O₅', v:5, c:2, n:'硝酸的酸酐，白色固体', r:'N₂O₅+H₂O → 2HNO₃'}
  ]},
  Si: {name:'硅', pts:[
    {f:'Si', v:0, c:1, n:'灰黑色固体，良好的半导体材料，用于芯片、太阳能电池', r:'Si+2NaOH+H₂O → Na₂SiO₃+2H₂↑'},
    {f:'SiO₂', v:4, c:2, n:'二氧化硅，酸性氧化物，不溶于水；光导纤维、石英、水晶的主要成分', r:'SiO₂+4HF → SiF₄↑+2H₂O（氢氟酸不能存玻璃瓶）'},
    {f:'H₂SiO₃', v:4, c:3, n:'硅酸，白色胶状沉淀，酸性比碳酸弱', r:'Na₂SiO₃+2HCl → 2NaCl+H₂SiO₃↓'},
    {f:'Na₂SiO₃', v:4, c:4, n:'硅酸钠，水溶液俗称水玻璃，可作黏合剂、防火材料', r:'Na₂SiO₃+CO₂+H₂O → H₂SiO₃↓+Na₂CO₃'},
    {f:'SiH₄', v:-4, c:0, n:'硅烷，极不稳定，在空气中自燃', r:'SiH₄+2O₂ → SiO₂+2H₂O'},
    {f:'SiCl₄', v:4, c:4, n:'四氯化硅，无色液体，遇水水解', r:'SiCl₄+3H₂O → H₂SiO₃↓+4HCl'},
    {f:'SiC', v:4, c:1, n:'碳化硅（金刚砂），硬度大，可作砂纸、耐磨材料', r:'SiO₂+3C → SiC+2CO↑（高温）'},
    {f:'SiF₄', v:4, c:0, n:'四氟化硅，无色气体，是刻蚀玻璃的产物', r:'SiO₂+4HF → SiF₄↑+2H₂O'}
  ]}
};
const CATS = ['氢化物', '单质', '氧化物', '酸', '盐'];
function draw(){
  const W = cvs.getBoundingClientRect().width, d = DATA[S.el];
  const maxI = d.pts.length - 1; if(S.idx > maxI) S.idx = maxI;
  const p = d.pts[S.idx];
  ctx.clearRect(0, 0, W, H);
  const L = 70, R = W - 24, T = 30, B = H - 46;
  // 网格
  ctx.strokeStyle = C.border; ctx.lineWidth = 1; ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif";
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const xs = i => L + (R - L) * i / 4;
  CATS.forEach((c, i) => { ctx.fillText(c, xs(i), B + 20); ctx.beginPath(); ctx.moveTo(xs(i), T); ctx.lineTo(xs(i), B); ctx.stroke(); });
  const vmin = -4, vmax = 6;
  const ys = v => B - (B - T) * (v - vmin) / (vmax - vmin);
  ctx.textAlign = 'right';
  for(let v = vmin; v <= vmax; v += 2){ ctx.fillText((v > 0 ? '+' : '') + v, L - 8, ys(v)); ctx.beginPath(); ctx.moveTo(L, ys(v)); ctx.lineTo(R, ys(v)); ctx.stroke(); }
  ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, B); ctx.lineTo(R, B); ctx.stroke();
  ctx.fillStyle = C.ink2; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
  ctx.fillText(d.name + '的价类二维图（纵轴：化合价，横轴：物质类别）', L, 16);
  // 点
  d.pts.forEach((q, i) => {
    const x = xs(q.c), y = ys(q.v), on = i === S.idx;
    ctx.beginPath(); ctx.arc(x, y, on ? 10 : 6, 0, Math.PI * 2);
    ctx.fillStyle = on ? C.blue : C.ink3; ctx.fill();
    if(on){ ctx.strokeStyle = C.blue; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, 15, 0, Math.PI * 2); ctx.stroke(); }
    ctx.fillStyle = on ? C.blueD : C.ink2; ctx.font = (on ? 'bold ' : '') + "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText(q.f, x, y - (on ? 24 : 16));
  });
  setStat('cur', p.f); setStat('val', (p.v > 0 ? '+' : '') + p.v); setStat('cat', CATS[p.c]);
  setStat('note', p.n);
  $('fb').innerHTML = '<b>' + p.f + '</b>（' + CATS[p.c] + '，' + (p.v > 0 ? '+' : '') + p.v + ' 价）：' + p.n + '。<br>典型反应：' + p.r;
}
''',
    explain=dict(
        principle='价类二维图：横轴是物质类别（氢化物、单质、氧化物、酸、盐），纵轴是某元素的化合价。同一种元素可以形成不同价态、不同类别的物质，相邻价态之间可以发生氧化还原转化，同价态不同类别之间多是酸碱盐的转化。',
        howto='先点“硫 / 氮 / 硅”选择元素，再拖滑杆沿二维图上的点逐个移动，看上方读数（物质、化合价、类别、性质）和底部典型反应。',
        conclusion='硫：−2（H₂S）→ 0（S）→ +4（SO₂、H₂SO₃、Na₂SO₃）→ +6（SO₃、H₂SO₄、Na₂SO₄）；氮：−3（NH₃、NH₄⁺）→ 0（N₂）→ +2（NO）→ +4（NO₂）→ +5（HNO₃）；硅：0（Si）→ +4（SiO₂、H₂SiO₃、Na₂SiO₃）。高价态的酸（H₂SO₄、HNO₃）氧化性强，低价态物质多表现还原性。',
        pitfall='SO₂ 中硫是 +4 价不是 +6 价；NO₂ 与水反应生成的是硝酸和 NO（不是直接生成硝酸）；SiO₂ 是酸性氧化物但不溶于水，不能直接与水反应制硅酸；硅酸酸性弱于碳酸，所以 Na₂SiO₃ 溶液中通 CO₂ 会析出硅酸；浓硫酸与铜反应生成 SO₂ 而不是 H₂。',
    ),
))

# ───────────────────────── 3. 化学反应与能量变化实验室（必修二 第六章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/化学反应与能量变化实验室.html',
    title='化学反应与能量变化实验室', subject='化学', grade='高中', topic='化学反应与能量',
    difficulty='中', priority='A', cognitive='比较',
    desc='对比放热反应与吸热反应的能量台阶，再拆解锌铜原电池的电子与离子流向',
    sub='为什么有些反应放热、有些吸热？电池里的电从哪里来、往哪里流？',
    stats=[('a', '当前内容', '中和反应', 'var(--blue)'), ('b', '反应类型', '放热反应'),
           ('c', '能量变化 / 电极', '—'), ('d', '关键结论', '—')],
    controls=[('buttons', 'mode', '实验模块', [('heat', '吸热与放热'), ('cell', '原电池（Zn–Cu 稀硫酸）')], 'heat', 'grid-column:1/-1'),
              ('buttons', 'rx', '选择反应（吸放热模块）', [('n1', '中和反应'), ('n2', '甲烷燃烧'), ('n3', 'Ba(OH)₂·8H₂O+NH₄Cl'), ('n4', 'C+CO₂'), ('n5', 'CaCO₃ 分解')], 'n1', 'grid-column:1/-1')],
    script=r'''
const RX = {
  n1: {n:'中和反应（盐酸+氢氧化钠）', t:'放热', dh:-57, act:48, eq:'H⁺+OH⁻ → H₂O', note:'酸碱中和放出热量，反应物总能量高于生成物总能量'},
  n2: {n:'甲烷燃烧', t:'放热', dh:-890, act:120, eq:'CH₄+2O₂ → CO₂+2H₂O', note:'燃烧都是放热反应，化学能转化为热能和光能'},
  n3: {n:'Ba(OH)₂·8H₂O + NH₄Cl', t:'吸热', dh:60, act:95, eq:'Ba(OH)₂·8H₂O+2NH₄Cl → BaCl₂+2NH₃↑+10H₂O', note:'玻璃片上的水结冰，说明该反应吸收热量'},
  n4: {n:'C + CO₂（高温）', t:'吸热', dh:172, act:220, eq:'C+CO₂ → 2CO', note:'多数需要持续高温才能进行的反应是吸热反应'},
  n5: {n:'CaCO₃ 分解', t:'吸热', dh:178, act:240, eq:'CaCO₃ → CaO+CO₂↑', note:'工业煅烧石灰石需要吸收大量热'}
};
let t0 = 0;
function draw(){
  const W = cvs.getBoundingClientRect().width;
  ctx.clearRect(0, 0, W, H);
  if(S.mode === 'heat'){
    const r = RX[S.rx];
    const L = 70, R = W - 40, base = H - 60, top = 46;
    // 能量轴
    ctx.strokeStyle = C.ink3; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(L - 26, base + 10); ctx.lineTo(L - 26, top - 10); ctx.stroke();
    ctx.fillStyle = C.ink3; ctx.font = "11px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('能量', L - 26, top - 18);
    const mid = base - 70;
    const eh = r.dh < 0 ? mid - Math.min(70, Math.abs(r.dh) / 8) : mid + Math.min(70, r.dh / 4);
    // 反应物能级
    ctx.strokeStyle = C.blue; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(L + 20, mid); ctx.lineTo(L + 150, mid); ctx.stroke();
    ctx.fillStyle = C.blue; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center'; ctx.fillText('反应物总能量', L + 85, mid - 12);
    // 生成物能级
    ctx.strokeStyle = C.teal; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(R - 170, eh); ctx.lineTo(R - 20, eh); ctx.stroke();
    ctx.fillStyle = C.teal; ctx.fillText('生成物总能量', R - 95, eh + (r.dh < 0 ? -12 : 18));
    // 活化能曲线
    const x1 = L + 150, x2 = R - 170, xm = (x1 + x2) / 2;
    const peakY = Math.min(mid, eh) - Math.max(40, r.act / 4);
    ctx.strokeStyle = C.amber; ctx.lineWidth = 2.5; ctx.beginPath();
    ctx.moveTo(x1, mid); ctx.quadraticCurveTo(xm, peakY - 30, xm, peakY); ctx.quadraticCurveTo(xm + (x2 - xm) * 0.6, peakY - 10, x2, eh); ctx.stroke();
    // 活化能标注
    ctx.strokeStyle = C.amber; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(xm, peakY); ctx.lineTo(xm, mid); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = C.amber; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('活化能', xm + 8, (peakY + mid) / 2);
    // ΔH 箭头
    const ax = R - 30;
    arrow(ctx, ax, mid, ax, eh, r.dh < 0 ? C.red : C.blue, 2, 7);
    ctx.fillStyle = r.dh < 0 ? C.red : C.blue; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('ΔH ' + (r.dh > 0 ? '+' : '') + r.dh + ' kJ/mol', ax - 140, (mid + eh) / 2 - 14);
    // 标题
    ctx.fillStyle = C.ink; ctx.font = "bold 14px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText(r.n, L, 26);
    ctx.fillStyle = r.dh < 0 ? C.teal : C.blue; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'right';
    ctx.fillText(r.t + '反应', W - 30, 26);
    setStat('a', r.n); setStat('b', r.t + '反应'); setStat('c', 'ΔH = ' + (r.dh > 0 ? '+' : '') + r.dh + ' kJ/mol'); setStat('d', r.t === '放热' ? '反应物能量 > 生成物能量' : '反应物能量 < 生成物能量');
    $('fb').innerHTML = '<b>' + r.n + '</b>：' + r.note + '。化学方程式：' + r.eq + '。';
  } else {
    // 原电池：Zn-Cu 稀硫酸
    const cx = W / 2, bx = cx - 150, by = 96, bw = 300, bh = 150;
    ctx.fillStyle = '#eaf3fb'; ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.lineTo(bx + bw, by); ctx.stroke();
    ctx.fillStyle = 'rgba(160,200,235,.35)'; ctx.fillRect(bx, by + 18, bw, bh - 18);
    ctx.fillStyle = C.ink2; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('稀硫酸（H₂SO₄）', cx, by + bh - 14);
    // 电极
    const ex1 = bx + 70, ex2 = bx + bw - 70;
    ctx.fillStyle = '#9aa0a6'; rr(ctx, ex1 - 12, by - 26, 24, 110, 4); ctx.fill();
    ctx.fillStyle = '#c87820'; rr(ctx, ex2 - 12, by - 26, 24, 110, 4); ctx.fill();
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
    ctx.fillText('Zn（负极）', ex1, by - 40); ctx.fillText('Cu（正极）', ex2, by - 40);
    // 导线
    ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ex1, by - 26); ctx.lineTo(ex1, by - 58); ctx.lineTo(ex2, by - 58); ctx.lineTo(ex2, by - 26); ctx.stroke();
    // 电子流动（沿导线从 Zn 到 Cu）
    const p = ((performance.now() - t0) % 1600) / 1600;
    const px = ex1 + (ex2 - ex1) * p;
    ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(px, by - 58, 5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = C.red; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left';
    ctx.fillText('e⁻ 电子流向：Zn → 导线 → Cu', ex1 + 6, by - 72);
    // 离子移动
    ctx.fillStyle = C.blue; ctx.font = "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'center';
    ctx.fillText('H⁺ →', ex2 - 46, by + 48); ctx.fillText('SO₄²⁻ ←', ex1 + 50, by + 80);
    // 电极反应
    ctx.textAlign = 'left'; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    ctx.fillStyle = C.blue; ctx.fillText('负极（氧化）：Zn − 2e⁻ → Zn²⁺', bx, by + bh + 34);
    ctx.fillStyle = C.teal; ctx.fillText('正极（还原）：2H⁺ + 2e⁻ → H₂↑', bx, by + bh + 56);
    ctx.fillStyle = C.ink2; ctx.fillText('总反应：Zn + H₂SO₄ → ZnSO₄ + H₂↑', bx, by + bh + 78);
    ctx.fillStyle = C.ink3; ctx.font = "12px 'Noto Sans SC',sans-serif";
    ctx.fillText('电子只走导线，离子只在溶液中移动；铜片本身不反应，表面有气泡。', bx, by + bh + 100);
    setStat('a', 'Zn–Cu 原电池'); setStat('b', '化学能 → 电能'); setStat('c', '负极 Zn 氧化 / 正极 H₂'); setStat('d', '电子：Zn → Cu；H⁺ 向 Cu 移动');
    $('fb').innerHTML = '<b>原电池</b>：把氧化反应和还原反应分别在两个电极上进行，化学能直接转化为电能。锌失去电子作负极，电子经导线流向铜电极，溶液中的 H⁺ 在铜表面得到电子生成氢气。';
  }
}
function loop(){ draw(); requestAnimationFrame(loop); }
function init(){ t0 = performance.now(); requestAnimationFrame(loop); }
''',
    explain=dict(
        principle='化学反应中，旧键断裂吸收能量、新键形成放出能量。反应物总能量高于生成物总能量时为放热反应（ΔH 为负），反之为吸热反应（ΔH 为正）。原电池把氧化反应和还原反应分开在两个电极上进行：负极失电子发生氧化反应，正极得电子发生还原反应，电子经导线流动形成电流，化学能转化为电能。',
        howto='先选“吸热与放热”模块，切换五种反应看能量台阶、活化能与 ΔH 箭头；再切到“原电池”模块，看锌片溶解、铜片表面冒气泡、电子沿导线从 Zn 流向 Cu，以及 H⁺ 向铜电极移动。',
        conclusion='放热反应：反应物能量高、生成物能量低，ΔH 小于 0（中和、燃烧）；吸热反应：ΔH 大于 0（Ba(OH)₂·8H₂O 与 NH₄Cl、C 与 CO₂、CaCO₃ 分解）。原电池中负极 Zn 氧化、正极 H⁺ 还原，总反应 Zn+H₂SO₄=ZnSO₄+H₂↑。',
        pitfall='有加热条件的反应不一定是吸热反应（如燃烧需要点燃却是放热反应）；活化能是反应发生必须越过的能垒，与 ΔH 不是一回事；原电池中电子只在外电路移动，不会进入溶液；铜片作正极不是铜失电子，而是溶液中的 H⁺ 得电子；电解质溶液里阳离子移向正极、阴离子移向负极。',
    ),
))

# ───────────────────────── 4. 有机化合物结构与性质实验室（必修二 第七章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/有机化合物结构与性质实验室.html',
    title='有机化合物结构与性质实验室', subject='化学', grade='高中', topic='有机化合物',
    difficulty='中', priority='A', cognitive='比较',
    desc='点选甲烷、乙烯、苯、乙醇、乙酸，看结构式里官能团高亮与对应的特征反应',
    sub='甲烷和乙烯都含碳氢键，为什么性质差别这么大？决定性质的是哪个“部件”？',
    stats=[('cur', '当前物质', '甲烷 CH₄', 'var(--blue)'), ('formula', '分子式', 'CH₄'), ('group', '官能团 / 结构特点', '无（饱和烃）'),
           ('rx', '特征反应', '—')],
    controls=[('buttons', 'mol', '选择有机物', [('ch4', '甲烷'), ('c2h4', '乙烯'), ('c6h6', '苯'), ('etoh', '乙醇'), ('acooh', '乙酸')], 'ch4', 'grid-column:1/-1')],
    script=r'''
const MOLS = {
  ch4: {n:'甲烷', f:'CH₄', g:'无官能团（饱和碳原子，正四面体）', rx:'取代反应（光照下与 Cl₂）、氧化反应（燃烧）',
        atoms:[{x:.5,y:.5,s:'C',c:1},{x:.5,y:.14,s:'H'},{x:.84,y:.68,s:'H'},{x:.16,y:.68,s:'H'},{x:.5,y:.86,s:'H'}],
        bonds:[[0,1],[0,2],[0,3],[0,4]],
        eq:['CH₄+Cl₂ →(光照) CH₃Cl+HCl','CH₄+2O₂ →(点燃) CO₂+2H₂O'], note:'甲烷是正四面体结构，4 个 C—H 键完全相同，不能使溴水或酸性 KMnO₄ 褪色'},
  c2h4: {n:'乙烯', f:'C₂H₄', g:'碳碳双键 C=C（不饱和）', rx:'加成反应（与 Br₂、H₂、H₂O）、氧化反应（使酸性 KMnO₄ 褪色）、加聚',
        atoms:[{x:.32,y:.5,s:'C',c:1},{x:.68,y:.5,s:'C',c:1},{x:.16,y:.26,s:'H'},{x:.16,y:.74,s:'H'},{x:.84,y:.26,s:'H'},{x:.84,y:.74,s:'H'}],
        bonds:[[0,1,2],[0,2],[0,3],[1,4],[1,5]], hl:[[0,1]],
        eq:['CH₂=CH₂+Br₂ → CH₂BrCH₂Br','CH₂=CH₂+3O₂ →(点燃) 2CO₂+2H₂O','nCH₂=CH₂ →(催化剂) [CH₂—CH₂]ₙ'], note:'双键中含一个 π 键易断裂，所以乙烯能发生加成反应，使溴的四氯化碳溶液褪色'},
  c6h6: {n:'苯', f:'C₆H₆', g:'苯环（大 π 键，介于单双键之间）', rx:'取代反应（溴代、硝化）、加成反应（与 H₂）',
        atoms:[{x:.5,y:.22,s:'C',c:1},{x:.76,y:.37,s:'C',c:1},{x:.76,y:.63,s:'C',c:1},{x:.5,y:.78,s:'C',c:1},{x:.24,y:.63,s:'C',c:1},{x:.24,y:.37,s:'C',c:1},
               {x:.5,y:.06,s:'H'},{x:.92,y:.33,s:'H'},{x:.92,y:.67,s:'H'},{x:.5,y:.94,s:'H'},{x:.08,y:.67,s:'H'},{x:.08,y:.33,s:'H'}],
        bonds:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[0,6],[1,7],[2,8],[3,9],[4,10],[5,11]], ring:true,
        eq:['C₆H₆+Br₂ →(FeBr₃) C₆H₅Br+HBr','C₆H₆+HNO₃ →(浓硫酸,50~60℃) C₆H₅NO₂+H₂O','C₆H₆+3H₂ →(催化剂) C₆H₁₂'], note:'苯环上的碳碳键完全相同，邻位二元取代物只有一种；不能使酸性 KMnO₄ 褪色'},
  etoh: {n:'乙醇', f:'C₂H₅OH（C₂H₆O）', g:'羟基 —OH', rx:'与 Na 反应放 H₂、催化氧化为乙醛、与乙酸酯化',
        atoms:[{x:.22,y:.52,s:'C',c:1},{x:.44,y:.32,s:'C',c:1},{x:.68,y:.5,s:'O',c:2},{x:.86,y:.32,s:'H'},
               {x:.12,y:.78,s:'H'},{x:.30,y:.86,s:'H'},{x:.16,y:.26,s:'H'},{x:.36,y:.1,s:'H'},{x:.54,y:.14,s:'H'}],
        bonds:[[0,1],[1,2],[2,3],[0,4],[0,5],[0,6],[1,7],[1,8]], hl:[[1,2],[2,3]],
        eq:['2C₂H₅OH+2Na → 2C₂H₅ONa+H₂↑','2C₂H₅OH+O₂ →(Cu,Δ) 2CH₃CHO+2H₂O','CH₃COOH+C₂H₅OH ⇌(浓硫酸,Δ) CH₃COOC₂H₅+H₂O'], note:'羟基使乙醇能与钠反应；催化氧化时断开 O—H 和与羟基相连碳上的 C—H'},
  acooh: {n:'乙酸', f:'CH₃COOH（C₂H₄O₂）', g:'羧基 —COOH', rx:'酸的通性（使石蕊变红）、与碳酸钠反应、与乙醇酯化',
        atoms:[{x:.26,y:.6,s:'C',c:1},{x:.48,y:.38,s:'C',c:1},{x:.70,y:.56,s:'O',c:2},{x:.9,y:.38,s:'H'},
               {x:.62,y:.84,s:'O',c:2},{x:.16,y:.86,s:'H'},{x:.18,y:.36,s:'H'},{x:.36,y:.2,s:'H'}],
        bonds:[[0,1],[1,2,2],[2,3],[1,4,2],[0,5],[0,6],[0,7]], hl:[[1,2],[1,4],[2,3]],
        eq:['CH₃COOH+NaOH → CH₃COONa+H₂O','2CH₃COOH+Na₂CO₃ → 2CH₃COONa+CO₂↑+H₂O','CH₃COOH+C₂H₅OH ⇌(浓硫酸,Δ) CH₃COOC₂H₅+H₂O'], note:'羧基中羟基的氢能电离出 H⁺，所以乙酸显酸性；酸性：乙酸 > 碳酸'}
};
function draw(){
  const W = cvs.getBoundingClientRect().width, m = MOLS[S.mol];
  ctx.clearRect(0, 0, W, H);
  setStat('cur', m.n + ' ' + m.f); setStat('formula', m.f); setStat('group', m.g); setStat('rx', m.rx);
  const ox = W * 0.08, oy = 26, ow = W * 0.42, oh = H - 60;
  ctx.fillStyle = '#faf9f6'; ctx.strokeStyle = C.border; ctx.lineWidth = 1; rr(ctx, ox, oy, ow, oh, 12); ctx.fill(); ctx.stroke();
  // 结构式
  const P = a => [ox + 24 + a.x * (ow - 48), oy + 22 + a.y * (oh - 44)];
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
    }
  });
  m.atoms.forEach(a => {
    const p = P(a); ctx.fillStyle = a.c ? (a.s === 'O' ? C.red : C.blue) : C.ink; ctx.font = "bold 15px 'Noto Sans SC',sans-serif";
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(a.s, p[0], p[1]);
  });
  // 右侧文字
  const tx = ox + ow + 22, tw = W - tx - 16;
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blueD; ctx.font = "bold 16px 'Noto Sans SC',sans-serif"; ctx.fillText(m.n + '  ' + m.f, tx, 36);
  ctx.fillStyle = C.amber; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText('官能团：' + m.g, tx, 64);
  ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText('特征反应：', tx, 96);
  ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
  m.eq.forEach((e, i) => ctx.fillText(e, tx, 120 + i * 24));
  ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
  wrapText(m.note, tx, 120 + m.eq.length * 24 + 12, tw, 20);
  $('fb').innerHTML = '<b>' + m.n + '</b>（' + m.f + '）：' + m.g + '。特征反应：' + m.rx + '。' + m.note + '。';
}
function wrapText(text, x, y, maxW, lh){
  let line = '';
  for(const ch of text){
    if(ctx.measureText(line + ch).width > maxW){ ctx.fillText(line, x, y); line = ch; y += lh; }
    else line += ch;
  }
  if(line) ctx.fillText(line, x, y);
}
''',
    explain=dict(
        principle='有机物的性质主要由官能团决定：烷烃（甲烷）只有饱和碳碳单键，主要发生取代反应；烯烃（乙烯）含碳碳双键，易发生加成、氧化、加聚；苯环中的碳碳键介于单键和双键之间，易取代、难加成；羟基 —OH 使乙醇能与钠反应、能催化氧化；羧基 —COOH 使乙酸显酸性并能发生酯化。',
        howto='点上方按钮在甲烷、乙烯、苯、乙醇、乙酸之间切换，看左侧结构式（琥珀色高亮的是官能团或双键）、右侧分子式、官能团、特征反应方程式和底部提示。',
        conclusion='甲烷：取代（光照与 Cl₂）+ 燃烧；乙烯：加成（使溴水褪色）+ 氧化（使酸性 KMnO₄ 褪色）+ 加聚；苯：取代（溴代、硝化）+ 加成（与 H₂）；乙醇：与钠放 H₂、催化氧化为乙醛、酯化；乙酸：显酸性、与碳酸钠放 CO₂、与乙醇酯化。',
        pitfall='甲烷不能使溴水和酸性 KMnO₄ 褪色，乙烯可以；苯不能使酸性 KMnO₄ 褪色（甲苯可以）；乙醇与钠反应放出 H₂ 但比水与钠反应缓和；酯化反应中“酸脱羟基、醇脱氢”，所以生成的水中的氧来自乙酸；乙酸酸性强于碳酸，所以醋酸能与碳酸钠反应放出 CO₂。',
    ),
))

# ───────────────────────── 5. 资源利用与环境保护实验室（必修二 第八章）─────────────────────────
TOOLS.append(mini.tool(
    path='化学/高中/资源利用与环境保护实验室.html',
    title='资源利用与环境保护实验室', subject='化学', grade='高中', topic='化学与可持续发展',
    difficulty='中', priority='B', cognitive='比较',
    desc='按金属活动性选冶炼方法、走一遍海水提镁流程、再算一算原子利用率，理解资源利用与绿色化学',
    sub='为什么有的金属用电解、有的用热还原、有的直接加热就能得到？海水里能提出多少东西？',
    stats=[('a', '当前模块', '金属冶炼', 'var(--blue)'), ('b', '关键判断', '—'), ('c', '典型反应 / 数据', '—'), ('d', '结论', '—')],
    controls=[('buttons', 'mode', '模块', [('metal', '金属冶炼'), ('sea', '海水资源'), ('green', '绿色化学')], 'metal', 'grid-column:1/-1'),
              ('range', 'k', '选择金属 / 流程步骤 / 反应', 0, 5, 1, 0, '', 'grid-column:1/-1')],
    script=r'''
const METALS = [
  {n:'K、Ca、Na、Mg、Al', m:'电解法', ex:'2NaCl(熔融) →(电解) 2Na+Cl₂↑；2Al₂O₃(熔融) →(电解) 4Al+3O₂↑', why:'金属很活泼，一般还原剂难以还原，只能电解熔融盐或氧化物', note:'Al 用电解熔融 Al₂O₃（加冰晶石助熔），不能电解 AlCl₃（共价化合物）'},
  {n:'Zn、Fe、Sn、Pb、Cu', m:'热还原法', ex:'Fe₂O₃+3CO →(高温) 2Fe+3CO₂；CuO+H₂ →(Δ) Cu+H₂O', why:'金属比较活泼，用 C、CO、H₂、Al 等还原剂在高温下还原', note:'高炉炼铁、铝热反应（Al+Fe₂O₃）都属于热还原法'},
  {n:'Hg、Ag', m:'热分解法', ex:'2HgO →(Δ) 2Hg+O₂↑；2Ag₂O →(Δ) 4Ag+O₂↑', why:'金属不活泼，其氧化物受热易分解', note:'Hg 的氧化物加热分解得到汞和氧气'},
  {n:'Pt、Au', m:'物理方法 / 富集', ex:'砂里淘金、王水溶解（Au+HNO₃+4HCl → HAuCl₄+NO↑+2H₂O）', why:'化学性质极不活泼，以游离态存在', note:'黄金化学性质稳定，不被普通酸腐蚀，但溶于王水'},
  {n:'Al（铝热反应）', m:'热还原法（铝热）', ex:'2Al+Fe₂O₃ →(高温) 2Fe+Al₂O₃', why:'铝还原性强、放热多，可用于焊接钢轨、冶炼难熔金属', note:'铝热反应需要镁条引燃、氯酸钾助燃'},
  {n:'Cu（湿法炼铜）', m:'湿法（置换）', ex:'Fe+CuSO₄ → FeSO₄+Cu', why:'用较活泼金属置换较不活泼金属', note:'“曾青得铁则化为铜”说的就是湿法炼铜'}
];
const SEA = [
  {n:'海水 → 粗盐', ex:'蒸发结晶、过滤', note:'粗盐含泥沙、MgCl₂、CaCl₂、Na₂SO₄，需用 NaOH、BaCl₂、Na₂CO₃ 除杂后过滤蒸发', why:'NaCl 是氯碱工业、纯碱工业的基础原料'},
  {n:'海水提镁', ex:'MgCl₂+Ca(OH)₂ → Mg(OH)₂↓+CaCl₂；Mg(OH)₂+2HCl → MgCl₂+2H₂O；MgCl₂(熔融) →(电解) Mg+Cl₂↑', note:'贝壳煅烧成 CaO 再制 Ca(OH)₂ 作沉淀剂；电解熔融 MgCl₂ 得镁', why:'海水中的 Mg²⁺ 浓度低，先富集成 Mg(OH)₂ 沉淀'},
  {n:'海水提溴', ex:'Cl₂+2Br⁻ → 2Cl⁻+Br₂；Br₂ 用空气吹出后吸收：Br₂+SO₂+2H₂O → 2HBr+H₂SO₄；再通 Cl₂ 氧化', note:'“吹出—吸收—再氧化”是为了富集溴，最后蒸馏得液溴', why:'溴离子在海水中浓度低，需要富集'},
  {n:'海带提碘', ex:'灼烧成灰 → 浸泡取碘离子 → 酸化后通 Cl₂ 或加 H₂O₂ 氧化：2I⁻+H₂O₂+2H⁺ → I₂+2H₂O → 萃取', note:'用 CCl₄ 萃取碘水中的碘，下层为紫红色', why:'碘元素以 I⁻ 形式存在于海带中'},
  {n:'海水淡化', ex:'蒸馏法、电渗析法、离子交换法', note:'蒸馏法能耗高但水质好，是常用的海水淡化方法', why:'淡水资源短缺，海水淡化是开源途径'},
  {n:'海水晒盐', ex:'蒸发结晶 → 析出 NaCl 粗盐', note:'日晒风吹使水分蒸发，NaCl 达到饱和后析出', why:'食盐是化工之母，电解饱和食盐水制烧碱、氯气、氢气'}
];
const GREEN = [
  {n:'乙烯环氧化制环氧乙烷', r:'C₂H₄ + ½O₂ →(Ag 催化) C₂H₄O', eff:100, note:'原子全部进入产物，原子利用率为 100%', why:'一步反应，无副产物'},
  {n:'氯乙醇法制环氧乙烷（旧法）', r:'C₂H₄+Cl₂+H₂O → C₂H₄ClOH+HCl；C₂H₄ClOH+Ca(OH)₂ → C₂H₄O+CaCl₂+H₂O', eff:25, note:'生成 CaCl₂ 等副产物，原子利用率低、污染大', why:'两步反应，原子利用率只有约 25%'},
  {n:'甲烷与氯气取代制一氯甲烷', r:'CH₄+Cl₂ →(光照) CH₃Cl+HCl', eff:50, note:'生成 HCl 副产物，原子利用率低', why:'取代反应必然产生副产物 HCl'},
  {n:'乙烯加聚制聚乙烯', r:'n CH₂=CH₂ → [CH₂—CH₂]ₙ', eff:100, note:'加聚反应原子全部进入高分子，原子利用率 100%', why:'加成聚合没有小分子副产物'},
  {n:'氨的催化氧化制硝酸（第一步）', r:'4NH₃+5O₂ →(催化剂,Δ) 4NO+6H₂O', eff:100, note:'工业上再经 2NO+O₂=2NO₂、3NO₂+H₂O=2HNO₃+NO 制硝酸', why:'原子经济性好，但后续步骤有循环'},
  {n:'硫酸工业制 SO₃', r:'2SO₂+O₂ ⇌(催化剂,Δ) 2SO₃', eff:100, note:'接触室中 SO₂ 催化氧化，SO₃ 用 98.3% 浓硫酸吸收', why:'化合反应，原子利用率 100%'}
];
function draw(){
  const W = cvs.getBoundingClientRect().width, mode = S.mode;
  ctx.clearRect(0, 0, W, H);
  const arr = mode === 'metal' ? METALS : (mode === 'sea' ? SEA : GREEN);
  const i = Math.min(S.k, arr.length - 1), it = arr[i];
  // 左侧序号点
  const lx = 46, ly0 = 64, step = Math.min(52, (H - 110) / Math.max(1, arr.length - 1));
  ctx.strokeStyle = C.border; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(lx, ly0); ctx.lineTo(lx, ly0 + step * (arr.length - 1)); ctx.stroke();
  arr.forEach((q, k) => {
    const y = ly0 + k * step, on = k === i;
    ctx.beginPath(); ctx.arc(lx, y, on ? 10 : 6, 0, Math.PI * 2); ctx.fillStyle = on ? C.blue : C.ink3; ctx.fill();
    ctx.fillStyle = on ? C.blueD : C.ink2; ctx.font = (on ? 'bold ' : '') + "12px 'Noto Sans SC',sans-serif"; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(mode === 'metal' ? q.n.split('（')[0] : (mode === 'sea' ? q.n : '方案 ' + (k + 1)), lx + 18, y);
  });
  // 右侧详情
  const tx = 250, tw = W - tx - 20;
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillStyle = C.blueD; ctx.font = "bold 16px 'Noto Sans SC',sans-serif"; ctx.fillText(it.n, tx, 34);
  ctx.fillStyle = C.teal; ctx.font = "bold 13px 'Noto Sans SC',sans-serif";
  ctx.fillText(mode === 'metal' ? '冶炼方法：' + it.m : (mode === 'sea' ? '流程要点' : '原子利用率：' + it.eff + '%'), tx, 62);
  if(mode === 'green'){
    const bw = Math.min(320, tw - 20), by = 84, bh = 22;
    ctx.fillStyle = '#eee'; rr(ctx, tx, by, bw, bh, 8); ctx.fill();
    ctx.fillStyle = it.eff >= 100 ? C.teal : (it.eff >= 50 ? C.amber : C.red); rr(ctx, tx, by, bw * it.eff / 100, bh, 8); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = "bold 12px 'Noto Sans SC',sans-serif"; ctx.fillText(it.eff + '%', tx + 10, by + bh / 2);
    ctx.fillStyle = C.ink; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    ctx.fillText(it.r, tx, by + bh + 26);
    ctx.fillStyle = C.ink2; wrapText(it.note, tx, by + bh + 52, tw, 20);
    ctx.fillStyle = C.ink3; wrapText(it.why, tx, by + bh + 96, tw, 20);
  } else if(mode === 'metal'){
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText('原因：' + it.why, tx, 92, tw, 20);
    ctx.fillStyle = C.ink; ctx.font = "bold 13px 'Noto Sans SC',sans-serif"; ctx.fillText('典型反应：', tx, 150);
    ctx.fillStyle = C.ink; ctx.font = "13px 'JetBrains Mono','Noto Sans SC',sans-serif";
    wrapText(it.ex, tx, 176, tw, 24);
    ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText(it.note, tx, 176 + 52, tw, 20);
  } else {
    ctx.fillStyle = C.ink2; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText('目的：' + it.why, tx, 92, tw, 20);
    ctx.fillStyle = C.ink; ctx.font = "13px 'JetBrains Mono','Noto Sans SC',sans-serif";
    wrapText(it.ex, tx, 140, tw, 22);
    ctx.fillStyle = C.teal; ctx.font = "12.5px 'Noto Sans SC',sans-serif";
    wrapText(it.note, tx, 140 + 3 * 22 + 12, tw, 20);
  }
  setStat('a', mode === 'metal' ? '金属冶炼' : (mode === 'sea' ? '海水资源' : '绿色化学'));
  setStat('b', mode === 'metal' ? it.m : (mode === 'sea' ? it.n : '原子利用率 ' + it.eff + '%'));
  setStat('c', mode === 'green' ? it.r : (mode === 'metal' ? it.n : it.ex));
  setStat('d', mode === 'metal' ? it.why : (mode === 'sea' ? it.why : it.note));
  $('fb').innerHTML = '<b>' + it.n + '</b>：' + (mode === 'metal' ? '采用' + it.m + '。' + it.why + '。典型反应：' + it.ex : (mode === 'sea' ? it.ex + '。' + it.note : '原子利用率 ' + it.eff + '%。' + it.note + '。' + it.r));
}
function wrapText(text, x, y, maxW, lh){
  let line = '';
  for(const ch of text){
    if(ctx.measureText(line + ch).width > maxW){ ctx.fillText(line, x, y); line = ch; y += lh; }
    else line += ch;
  }
  if(line) ctx.fillText(line, x, y);
}
''',
    explain=dict(
        principle='金属冶炼的实质是把金属离子还原成金属单质：金属越活泼，越难被还原，需要越强的还原手段（电解法 > 热还原法 > 热分解法）。海水是巨大的资源库，其中的 NaCl、Mg²⁺、Br⁻、I⁻ 等可以提取，但浓度低时需要先富集。绿色化学的核心是“原子经济性”：反应物的原子尽量全部转化为目标产物，原子利用率 = 目标产物质量 / 反应物总质量 × 100%。',
        howto='先点“金属冶炼”模块，拖滑杆在五类金属之间移动，看对应方法与反应；再切到“海水资源”逐步看晒盐、提镁、提溴、提碘；最后切到“绿色化学”，对比几个反应的原子利用率条形。',
        conclusion='K、Ca、Na、Mg、Al 用电解法；Zn、Fe、Cu 等用热还原法；Hg、Ag 用热分解法；Pt、Au 用物理方法。海水提镁：沉淀为 Mg(OH)₂ → 加盐酸得 MgCl₂ → 电解熔融 MgCl₂；提溴、提碘都要先富集再氧化。原子利用率 100% 的反应（乙烯环氧化、加聚、化合反应）最符合绿色化学。',
        pitfall='电解 Al₂O₃ 要加冰晶石降低熔点，不能电解 AlCl₃（AlCl₃ 是共价化合物，熔融不导电）；湿法炼铜是铁置换铜，不是铜置换铁；海水提溴时先通 Cl₂ 氧化出 Br₂，再吹出吸收是为了富集而不是直接得到液溴；原子利用率 100% 不代表没有副反应——加成、化合、加聚才可能达到 100%，取代反应一定产生副产物。',
    ),
))
