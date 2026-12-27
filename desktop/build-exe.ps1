# Build StemVizKit Windows desktop app (portable Electron folder + zip).
# ASCII-only on purpose: Windows PowerShell 5.1 reads BOM-less .ps1 as ANSI.
# Usage: powershell -ExecutionPolicy Bypass -File desktop\build-exe.ps1
param(
  [string]$ElectronDist = "H:\teleagent\.temp\electron",
  [string]$OutDir = "",
  [string]$ZipPath = "",
  [string]$RCEDIT_DIR = "H:\teleagent\.temp\node_modules"
)
$ErrorActionPreference = 'Stop'

$repo = Split-Path -Parent $PSScriptRoot
$release = Join-Path (Split-Path -Parent $repo) 'release'
if (-not $OutDir) { $OutDir = Join-Path $release 'StemVizKit-1.4.0-win-x64' }
if (-not $ZipPath) { $ZipPath = Join-Path $release 'StemVizKit-1.4.0-win-x64.zip' }

foreach ($p in @(
    (Join-Path $ElectronDist 'electron.exe'),
    (Join-Path $ElectronDist 'resources'),
    (Join-Path $PSScriptRoot 'main.js'),
    (Join-Path $PSScriptRoot 'package.json'),
    (Join-Path $PSScriptRoot 'icon.ico'),
    (Join-Path $PSScriptRoot 'zip_dir.py'),
    (Join-Path $repo '总目录.html'),
    (Join-Path $repo '数学'),
    (Join-Path $repo '物理'),
    (Join-Path $repo '化学')
  )) {
  if (-not (Test-Path -LiteralPath $p)) { throw "missing: $p" }
}

New-Item -ItemType Directory -Path $release -Force | Out-Null
if (Test-Path -LiteralPath $OutDir) { Remove-Item -LiteralPath $OutDir -Recurse -Force }
New-Item -ItemType Directory -Path $OutDir -Force | Out-Null

# 1. copy Electron runtime (skip the downloaded zip archive)
Get-ChildItem -LiteralPath $ElectronDist -Force | Where-Object { $_.Name -ne 'electron.zip' } |
  ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination $OutDir -Recurse -Force }
$exe = Join-Path $OutDir 'StemVizKit.exe'
Rename-Item -LiteralPath (Join-Path $OutDir 'electron.exe') -NewName 'StemVizKit.exe'
$defaultAsar = Join-Path $OutDir 'resources\default_app.asar'
if (Test-Path -LiteralPath $defaultAsar) { Remove-Item -LiteralPath $defaultAsar -Force }
'electron copied'

# 2. build resources\app (main.js + package.json + icon + site files)
$app = Join-Path $OutDir 'resources\app'
$site = Join-Path $app 'site'
New-Item -ItemType Directory -Path $site -Force | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'main.js') -Destination $app -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'package.json') -Destination $app -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'icon.ico') -Destination $app -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'icon.png') -Destination $app -Force
Copy-Item -LiteralPath (Join-Path $PSScriptRoot '使用说明.txt') -Destination (Join-Path $OutDir '使用说明.txt') -Force
Copy-Item -LiteralPath (Join-Path $repo '总目录.html') -Destination $site -Force
foreach ($d in @('数学', '物理', '化学')) {
  Copy-Item -LiteralPath (Join-Path $repo $d) -Destination (Join-Path $site $d) -Recurse -Force
}
$n = (Get-ChildItem -LiteralPath $site -Recurse -Filter *.html -File | Measure-Object).Count
"site files: $n html"

# 3. optional: write exe icon + version info with rcedit
if (Test-Path -LiteralPath (Join-Path $RCEDIT_DIR 'rcedit')) {
  $env:NODE_PATH = $RCEDIT_DIR
  & node (Join-Path $PSScriptRoot 'set-icon.js') $exe (Join-Path $PSScriptRoot 'icon.ico')
  if ($LASTEXITCODE -ne 0) { throw 'rcedit failed' }
  'rcedit ok'
} else {
  'rcedit not found, skip icon/version patch'
}

# 4. zip (UTF-8 entry names via python zipfile)
if (Test-Path -LiteralPath $ZipPath) { Remove-Item -LiteralPath $ZipPath -Force }
& python (Join-Path $PSScriptRoot 'zip_dir.py') $OutDir $ZipPath
if ($LASTEXITCODE -ne 0) { throw 'zip failed' }

$size = (Get-Item -LiteralPath $exe).Length
"EXE_OK=$exe size=$size"
"ZIP_OK=$ZipPath"
exit 0