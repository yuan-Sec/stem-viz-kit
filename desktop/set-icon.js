// 用 rcedit 写入 exe 图标与版本信息（可选步骤，需要先 npm i rcedit）
// 用法：NODE_PATH=<dir with node_modules> node set-icon.js <exe> <ico>
const mod = require('rcedit')
const rcedit = mod.rcedit || mod.default || mod
const [exe, ico] = process.argv.slice(2)
rcedit(exe, {
  icon: ico,
  'version-string': {
    CompanyName: 'yuan-Sec',
    FileDescription: '科学可视化课堂 (307 个互动数理化工具)',
    ProductName: '科学可视化课堂',
    LegalCopyright: 'MIT License',
    OriginalFilename: 'StemVizKit.exe'
  },
  'file-version': '1.4.0',
  'product-version': '1.4.0'
}).then(() => console.log('RCEDIT_OK')).catch((e) => { console.error('RCEDIT_FAIL', e); process.exit(1) })