// 对全部工具 HTML 做运行时冒烟：逐个加载、拖动所有滑杆、点击所有按钮，收集 JS 异常
import { spawn } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'

const ROOT = path.resolve(process.argv[2] || 'D:/deepseek/stem-viz-kit')
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
const port = 9500 + Math.floor(Math.random() * 200)
const profile = path.join(process.env.TEMP || '/tmp', 'cdp-check-' + Date.now())
const chrome = spawn(CHROME, [
  '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
  `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--window-size=1280,900', 'about:blank',
], { stdio: 'ignore' })
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function getTarget() {
  for (let i = 0; i < 60; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
      const p = list.find((t) => t.type === 'page')
      if (p) return p
    } catch {}
    await sleep(200)
  }
  throw new Error('chrome not ready')
}
const target = await getTarget()
const ws = new WebSocket(target.webSocketDebuggerUrl)
let id = 0
const pending = new Map()
let logs = []
ws.addEventListener('message', (ev) => {
  const m = JSON.parse(ev.data)
  if (m.id && pending.has(m.id)) {
    const { resolve, reject } = pending.get(m.id); pending.delete(m.id)
    m.error ? reject(new Error(m.error.message)) : resolve(m.result)
  }
  if (m.method === 'Page.javascriptDialogOpening') { send('Page.handleJavaScriptDialog', { accept: true }).catch(() => {}) }
  if (m.method === 'Runtime.exceptionThrown') logs.push(m.params.exceptionDetails?.exception?.description || m.params.exceptionDetails?.text)
  if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') logs.push('[console.error] ' + m.params.args.map((a) => a.value ?? a.description ?? '').join(' '))
})
await new Promise((res) => ws.addEventListener('open', res))
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const mid = ++id; pending.set(mid, { resolve, reject }); ws.send(JSON.stringify({ id: mid, method, params }))
})
await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable'); await send('Network.setBlockedURLs', { urls: ['*fonts.googleapis.com*', '*fonts.gstatic.com*'] })
await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false })

const files = []
for (const subj of (process.env.SUBJECTS ? process.env.SUBJECTS.split(',') : ['物理', '化学'])) {
  const walk = (d) => {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name)
      if (e.isDirectory()) walk(p)
      else if (e.name.endsWith('.html')) files.push(p)
    }
  }
  walk(path.join(ROOT, subj))
}
files.sort()
let bad = 0
for (const f of files) {
  logs = []
  const url = 'file:///' + f.replace(/\\/g, '/')
  await send('Page.navigate', { url })
  await sleep(500)
  await send('Runtime.evaluate', {
    expression: `(() => {
      const rs = [...document.querySelectorAll('input[type=range]')];
      rs.forEach(el => { const min = +el.min || 0, max = +el.max || 100; [min, (min+max)/2, max].forEach(v => { el.value = v; el.dispatchEvent(new Event('input', {bubbles:true})); }); });
      [...document.querySelectorAll('button')].filter(b => !/^cls/.test(b.id)).forEach(b => b.click());
      return rs.length;
    })()`, returnByValue: true,
  })
  await sleep(250)
  const rel = path.relative(ROOT, f).replace(/\\/g, '/')
  if (logs.length) { bad++; console.log('FAIL', rel, '::', logs[0].split('\n')[0]) }
  else console.log('ok  ', rel)
}
console.log('checked', files.length, 'failed', bad)
ws.close(); chrome.kill()
process.exit(0)
