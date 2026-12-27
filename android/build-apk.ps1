# Build StemVizKit Android APK without Gradle / Android Studio (aapt2 + d8 + apksigner).
# ASCII-only on purpose: Windows PowerShell 5.1 reads BOM-less .ps1 as ANSI.
# Toolchain layout expected under -ToolsRoot:
#   jdk\jdk-17*\bin, bt\android-14\{aapt2,aapt,zipalign,dexdump,lib\d8.jar,lib\apksigner.jar}, plat\android-35\android.jar
# Usage: powershell -ExecutionPolicy Bypass -File android\build-apk.ps1
param(
  [string]$ToolsRoot = "H:\teleagent\.temp\apk-tools",
  [string]$OutFile = ""
)
$ErrorActionPreference = 'Stop'
$proj = Split-Path -Parent $PSScriptRoot
if (-not $OutFile) {
  $release = Join-Path (Split-Path -Parent $proj) 'release'
  $OutFile = Join-Path $release 'StemVizKit-1.4.0.apk'
}

$jdkDir = Get-ChildItem -LiteralPath (Join-Path $ToolsRoot 'jdk') -Directory | Select-Object -First 1
$jdk = $jdkDir.FullName
$bt = Join-Path $ToolsRoot 'bt\android-14'
$jar = Join-Path $ToolsRoot 'plat\android-35\android.jar'
$javac = Join-Path $jdk 'bin\javac.exe'
$java = Join-Path $jdk 'bin\java.exe'
$keytool = Join-Path $jdk 'bin\keytool.exe'
$aapt2 = Join-Path $bt 'aapt2.exe'
$aapt = Join-Path $bt 'aapt.exe'
$zipalign = Join-Path $bt 'zipalign.exe'
$dexdump = Join-Path $bt 'dexdump.exe'
$d8jar = Join-Path $bt 'lib\d8.jar'
$apksignerJar = Join-Path $bt 'lib\apksigner.jar'
foreach ($p in @($javac, $java, $keytool, $jar, $aapt2, $aapt, $zipalign, $d8jar, $apksignerJar)) {
  if (-not (Test-Path -LiteralPath $p)) { throw "missing tool: $p" }
}

$work = Join-Path $PSScriptRoot '.build\work'
foreach ($d in @('assets', 'res', 'src\com\yuansec\stemviz', 'obj', 'dex')) {
  $full = Join-Path $work $d
  if (Test-Path -LiteralPath $full) { Remove-Item -LiteralPath $full -Recurse -Force }
  New-Item -ItemType Directory -Path $full -Force | Out-Null
}
foreach ($f in @('unsigned.apk', 'base.apk', 'res.zip', 'classes.dex')) {
  $full = Join-Path $work $f
  if (Test-Path -LiteralPath $full) { Remove-Item -LiteralPath $full -Force }
}

# 1. pack web assets (total dir + 3 subjects) into www.zip
& python (Join-Path $PSScriptRoot 'pack_www.py')
if ($LASTEXITCODE -ne 0) { throw 'pack_www failed' }
Copy-Item -LiteralPath (Join-Path $PSScriptRoot '.build\www.zip') -Destination (Join-Path $work 'assets\www.zip') -Force

# 2. compile java
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'MainActivity.java') -Destination (Join-Path $work 'src\com\yuansec\stemviz\MainActivity.java') -Force
& $javac -encoding UTF-8 -source 8 -target 8 -nowarn -bootclasspath $jar -d (Join-Path $work 'obj') (Join-Path $work 'src\com\yuansec\stemviz\MainActivity.java')
if ($LASTEXITCODE -ne 0) { throw 'javac failed' }
'javac ok'

# 3. dex
$classes = Get-ChildItem -LiteralPath (Join-Path $work 'obj') -Recurse -Filter *.class | ForEach-Object { $_.FullName }
& $java -cp $d8jar com.android.tools.r8.D8 --release --min-api 21 --lib $jar --output (Join-Path $work 'dex') $classes
if ($LASTEXITCODE -ne 0) { throw 'd8 failed' }
Copy-Item -LiteralPath (Join-Path $work 'dex\classes.dex') -Destination (Join-Path $work 'classes.dex') -Force
'dex ok'

# 4. resources + manifest -> base.apk
Copy-Item -Path (Join-Path $PSScriptRoot 'res\*') -Destination (Join-Path $work 'res') -Recurse -Force
& $aapt2 compile --dir (Join-Path $work 'res') -o (Join-Path $work 'res.zip')
if ($LASTEXITCODE -ne 0) { throw 'aapt2 compile failed' }
& $aapt2 link -o (Join-Path $work 'base.apk') -I $jar --manifest (Join-Path $PSScriptRoot 'AndroidManifest.xml') `
  --min-sdk-version 21 --target-sdk-version 34 --version-code 140 --version-name 1.4.0 `
  --auto-add-overlay (Join-Path $work 'res.zip')
if ($LASTEXITCODE -ne 0) { throw 'aapt2 link failed' }
Copy-Item -LiteralPath (Join-Path $work 'base.apk') -Destination (Join-Path $work 'unsigned.apk') -Force
'resources ok'

# 5. add assets + classes.dex (aapt add uses forward-slash paths relative to cwd)
Push-Location $work
& $aapt add unsigned.apk 'assets/www.zip'
$aaptAssets = $LASTEXITCODE
Pop-Location
if ($aaptAssets -ne 0) { throw 'aapt add assets failed' }
Push-Location $work
& $aapt add unsigned.apk 'classes.dex'
$aaptDex = $LASTEXITCODE
Pop-Location
if ($aaptDex -ne 0) { throw 'aapt add dex failed' }
'assets + dex added'

# 6. align
& $zipalign -f -p 4 (Join-Path $work 'unsigned.apk') (Join-Path $work 'aligned.apk')
if ($LASTEXITCODE -ne 0) { throw 'zipalign failed' }

# 7. sign (persistent project keystore so upgrades keep the same signature)
$ks = Join-Path $PSScriptRoot 'debug.keystore'
if (-not (Test-Path -LiteralPath $ks)) {
  & $keytool -genkeypair -keystore $ks -alias stemviz -storepass android -keypass android `
    -dname "CN=StemVizKit, OU=yuan-Sec, O=StemVizKit, L=Chengdu, ST=Sichuan, C=CN" `
    -keyalg RSA -keysize 2048 -validity 10000
  if ($LASTEXITCODE -ne 0) { throw 'keytool failed' }
}
$outDir = Split-Path -Parent $OutFile
if (-not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Path $outDir -Force | Out-Null }
if (Test-Path -LiteralPath $OutFile) { Remove-Item -LiteralPath $OutFile -Force }
& $java -jar $apksignerJar sign --ks $ks --ks-pass pass:android --key-pass pass:android --ks-key-alias stemviz --out $OutFile (Join-Path $work 'aligned.apk')
if ($LASTEXITCODE -ne 0) { throw 'apksigner sign failed' }

# 8. verify
& $java -jar $apksignerJar verify --verbose --print-certs $OutFile
if ($LASTEXITCODE -ne 0) { throw 'apksigner verify failed' }
& $zipalign -c -p 4 $OutFile
if ($LASTEXITCODE -ne 0) { throw 'zipalign check failed' }
& $dexdump (Join-Path $work 'classes.dex') | Select-String -Pattern 'Class descriptor' | ForEach-Object { $_.Line.Trim() }
& $aapt dump badging $OutFile | Select-String -Pattern '^(package|sdkVersion|targetSdkVersion|application-label|application-icon|launchable-activity)'
"APK_OK=$OutFile size=$((Get-Item -LiteralPath $OutFile).Length)"
exit 0