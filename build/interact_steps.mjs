// 通用交互冒烟测试：拖动所有滑杆、点击所有按钮，收集运行时异常
export default async function ({ send, sleep }) {
  const r = await send('Runtime.evaluate', {
    expression: `(() => {
      const out = { ranges: 0, buttons: 0, clicked: [] };
      const rs = [...document.querySelectorAll('input[type=range]')];
      rs.forEach(el => {
        out.ranges++;
        const min = +el.min || 0, max = +el.max || 100;
        for (const v of [min, (min + max) / 2, max]) {
          el.value = v;
          el.dispatchEvent(new Event('input', { bubbles: true }));
          el.dispatchEvent(new Event('change', { bubbles: true }));
        }
      });
      const bs = [...document.querySelectorAll('button')];
      bs.forEach(el => {
        out.buttons++;
        out.clicked.push((el.textContent || '').trim().slice(0, 12));
        el.click();
      });
      return JSON.stringify(out);
    })()`,
    returnByValue: true,
  });
  await sleep(600);
  console.log('INTERACT ' + r.result.value);
}
