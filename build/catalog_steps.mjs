// 总目录交互冒烟测试：搜索、学科/学段筛选、打开预览
export default async function ({ send, sleep }) {
  const ev = async (expr) => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    return r.result.value;
  };
  const pick = (group, value) =>
    `(()=>{const b=[...document.querySelectorAll('.filter-btn')].find(x=>x.dataset.group==='${group}'&&x.dataset.value==='${value}'); b.click();})()`;
  console.log('TOTAL_CARDS ' + await ev(`document.querySelectorAll('.card').length`));
  await ev(`(()=>{const i=document.getElementById('searchInput'); i.value='平抛'; i.dispatchEvent(new Event('input',{bubbles:true}));})()`);
  await sleep(300);
  console.log('SEARCH_平抛 ' + await ev(`document.querySelectorAll('.card').length`));
  await ev(`(()=>{const i=document.getElementById('searchInput'); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true}));})()`);
  await sleep(200);
  await ev(pick('subject', '物理'));
  await sleep(300);
  console.log('FILTER_物理 ' + await ev(`document.querySelectorAll('.card').length`));
  await ev(pick('grade', '高中'));
  await sleep(300);
  console.log('物理_高中 ' + await ev(`document.querySelectorAll('.card').length`));
  await ev(`(()=>{document.querySelector('.card').click();})()`);
  await sleep(800);
  console.log('MODAL_OPEN ' + await ev(`decodeURIComponent(document.getElementById('modalFrame').src).slice(-40)`));
  await ev(`(()=>{const m=document.getElementById('modal'); if(m) m.click();})()`);
  await sleep(300);
}
