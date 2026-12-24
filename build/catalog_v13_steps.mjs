// v1.3 总目录校验：卡片总数 + 按教材逐章抽查（数学/物理/化学）
export default async function ({ send, sleep }) {
  const ev = async (expr) => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) return 'ERR ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text);
    return r.result.value;
  };
  console.log('CARDS ' + await ev(`document.querySelectorAll('.card').length`));
  await ev(`setMode('book')`); await sleep(300);
  const pick = async (subj, grade, book, chap) => {
    await ev(`setBookSubject('${subj}')`); await sleep(150);
    await ev(`(()=>{const g=[...document.querySelectorAll('#bookGrade button')].find(b=>b.textContent==='${grade}'); if(g) g.click();})()`); await sleep(200);
    const books = await ev(`[...document.querySelectorAll('.book-group')].map(e=>e.textContent).join(' | ')`);
    const r = await ev(`(()=>{ const c=[...document.querySelectorAll('#bookTree .book-chap')].find(b=>b.dataset.chapter==='${chap}'); if(!c) return 'NO_CHAP'; c.click(); return 'ok'; })()`);
    await sleep(250);
    const head = await ev(`document.getElementById('bookHead').innerText.replace(/\\s+/g,' ')`);
    const titles = await ev(`[...document.querySelectorAll('#bookList .bt-title')].map(e=>e.textContent.trim()).join(', ')`);
    console.log(`[${subj}·${grade}] books: ${books}`);
    console.log(`  ${chap}: ${r} | ${head} | tools: ${titles}`);
  };
  await pick('化学', '高中', '', '第五章 合成高分子');
  await pick('化学', '初中', '', '第十二单元 化学与生活');
  await pick('物理', '初中', '', '第十四章 内能的利用');
  await pick('物理', '高中', '', '第一章 运动的描述');
  await pick('数学', '小学', '', '第五单元 圆');
  await pick('数学', '初中', '', '第七章 平面直角坐标系');
  await pick('数学', '高中', '', '第七章 随机变量及其分布');
}
