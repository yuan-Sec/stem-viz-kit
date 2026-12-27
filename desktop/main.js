// 科学可视化课堂 · Electron 主进程
// 离线加载 site/总目录.html；355 个以内工具页通过相对链接与新窗口打开，不产生任何网络请求。
const { app, BrowserWindow, Menu, shell, dialog } = require('electron')
const path = require('path')
const { pathToFileURL } = require('url')

const SITE_DIR = path.join(__dirname, 'site')
const HOME_URL = pathToFileURL(path.join(SITE_DIR, '总目录.html')).href
const TITLE = '科学可视化课堂 · 307 个互动工具'

app.setAppUserModelId('com.yuansec.stemviz')

function createWindow(url, opts = {}) {
  const win = new BrowserWindow({
    width: opts.width || 1440,
    height: opts.height || 920,
    minWidth: 900,
    minHeight: 600,
    show: false,
    backgroundColor: '#f7f6f2',
    title: TITLE,
    icon: path.join(__dirname, 'icon.ico'),
    autoHideMenuBar: true,
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      spellcheck: false,
      webSecurity: true,
      backgroundThrottling: false
    }
  })
  win.setMenuBarVisibility(false)

  const wc = win.webContents
  const openUrl = (raw) => {
    let u
    try { u = new URL(raw, wc.getURL()).href } catch (_) { return }
    if (u.startsWith('file:')) {
      createWindow(u, { width: 1360, height: 900 })
    } else if (/^https?:/i.test(u)) {
      shell.openExternal(u).catch(() => {})
    }
  }

  // 总目录的「▶ 上课」「↗ 新窗口打开」、数学连接等都走 window.open / target=_blank
  wc.setWindowOpenHandler(({ url }) => {
    openUrl(url)
    return { action: 'deny' }
  })
  // 只允许本地 file:// 导航，外部链接交给系统浏览器
  wc.on('will-navigate', (e, url) => {
    if (url.startsWith('file:')) return
    e.preventDefault()
    if (/^https?:/i.test(url)) shell.openExternal(url).catch(() => {})
  })
  wc.on('will-attach-webview', (e) => e.preventDefault())
  // F11 全屏 / 退出全屏（课堂模式里也有全屏按钮）
  wc.on('before-input-event', (e, input) => {
    if (input.type !== 'keyDown') return
    if (input.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault() }
  })
  wc.on('did-fail-load', (_e, code, desc, failedUrl) => {
    if (code === -3) return // 用户或重定向中止，不算失败
    dialog.showErrorBox('页面加载失败', desc + ' (' + code + ')\n' + failedUrl)
  })

  win.once('ready-to-show', () => { if (!opts.hidden && process.env.STEM_SMOKE !== '1') win.show() })
  win.loadURL(url)
  return win
}

app.whenReady().then(() => {
  Menu.setApplicationMenu(null)
  const win = createWindow(HOME_URL)
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow(HOME_URL)
  })
  // CI/冒烟用：STEM_SMOKE=1 时加载完成后检查总目录并退出（正常使用不受影响）
  if (process.env.STEM_SMOKE === '1') {
    win.webContents.once('did-finish-load', async () => {
      try {
        await new Promise((r) => setTimeout(r, 1800))
        const info = await win.webContents.executeJavaScript(
          "({title: document.title, cards: document.querySelectorAll('.card').length, total: (typeof TOOLS !== 'undefined' ? TOOLS.length : 0)})")
        console.log('STEM_SMOKE ' + JSON.stringify(info))
        app.exit(info.cards === 307 && info.total === 307 ? 0 : 2)
      } catch (e) {
        console.log('STEM_SMOKE_ERR ' + (e && e.message))
        app.exit(3)
      }
    })
  }
})

app.on('window-all-closed', () => app.quit())