// 全量运行时冒烟：逐个加载工具页，拖动全部滑杆到 min / 中值 / max，点击全部按钮，收集 JS 异常。
// 用法：node build/check_runtime.mjs [项目根目录] [--subjects=数学,物理,化学]
// 可选环境变量：CHROME_PATH（浏览器可执行文件）、SUBJECTS（与 --subjects 等价）
// 退出码：0 = 全部通过；1 = 有失败项；2 = 启动失败（找不到浏览器等）。
import { spawn, spawnSync } from 'node:child_process'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
let rootArg = ''
let subjectsArg = process.env.SUBJECTS || ''
for (const a of process.argv.slice(2)) {
  if (a.startsWith('--subjects=')) subjectsArg = a.slice('--subjects='.length)
  else if (!a.startsWith('--')) rootArg = a
}
const ROOT = path.resolve(rootArg || path.join(HERE, '..'))
const SUBJECTS = (subjectsArg || '数学,物理,化学').split(',').map((s) => s.trim()).filter(Boolean)

function findBrowser() {
  const env = process.env.CHROME_PATH || process.env.BROWSER_PATH
  if (env && fs.existsSync(env)) return env
  let cands = []
  if (process.platform === 'win32') {
    const pf = process.env['ProgramFiles'] || 'C:/Program Files'
    const pf86 = process.env['ProgramFiles(x86)'] || 'C:/Program Files (x86)'
    const local = process.env['LOCALAPPDATA'] || ''
    cands = [
      path.join(pf, 'Google/Chrome/Application/chrome.exe'),
      path.join(pf86, 'Google/Chrome/Application/chrome.exe'),
      path.join(local, 'Google/Chrome/Application/chrome.exe'),
      path.join(pf86, 'Microsoft/Edge/Application/msedge.exe'),
      path.join(pf, 'Microsoft/Edge/Application/msedge.exe'),
    ]
  } else if (process.platform === 'darwin') {
    cands = [
      '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
      '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
      '/Applications/Chromium.app/Contents/MacOS/Chromium',
    ]
  } else {
    cands = ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser',
      '/snap/bin/chromium', '/usr/bin/microsoft-edge', '/usr/bin/microsoft-edge-stable']
    for (const name of ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge']) {
      const r = spawnSync('which', [name], { encoding: 'utf8' })
      if (r.status === 0 && r.stdout && r.stdout.trim()) cands.unshift(r.stdout.trim())
    }
  }
  const hit = cands.find((p) => p && fs.existsSync(p))
  if (!hit) throw new Error('找不到 Chrome / Edge / Chromium，请设置环境变量 CHROME_PATH 指向浏览器可执行文件')
  return hit
}

let browser
let profileDir = null
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function run() {
  const CHROME = findBrowser()
  const port = 9500 + Math.floor(Math.random() * 400)
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'stem-viz-kit-smoke-'))
  profileDir = profile
  const args = [
    '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
    `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--window-size=1280,900',
  ]
  if (process.platform === 'linux') args.push('--no-sandbox', '--disable-dev-shm-usage')
  args.push('about:blank')
  browser = spawn(CHROME, args, { stdio: 'ignore' })

  async function getTarget() {
    for (let i = 0; i < 100; i++) {
      try {
        const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
        const p = list.find((t) => t.type === 'page')
        if (p) return p
      } catch {}
      await sleep(200)
    }
    throw new Error('浏览器调试端口未就绪：' + CHROME)
  }
  const target = await getTarget()
  const ws = new WebSocket(target.webSocketDebuggerUrl)
  let id = 0
  const pending = new Map()
  let logs = []
  let send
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
  send = (method, params = {}) => new Promise((resolve, reject) => {
    const mid = ++id; pending.set(mid, { resolve, reject }); ws.send(JSON.stringify({ id: mid, method, params }))
  })
  await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable')
  await send('Network.setBlockedURLs', { urls: ['*fonts.googleapis.com*', '*fonts.gstatic.com*'] })
  await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false })

  const files = []
  for (const subj of SUBJECTS) {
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
  ws.close()
  return bad
}

try {
  const bad = await run()
  process.exitCode = bad ? 1 : 0
} catch (err) {
  console.error('SMOKE ERROR:', err && err.message ? err.message : err)
  process.exitCode = 2
} finally {
  if (browser) { try { browser.kill() } catch {} }
  if (profileDir) {
    for (let i = 0; i < 10; i++) {
      try { fs.rmSync(profileDir, { recursive: true, force: true }); break } catch { await sleep(300) }
    }
  }
}