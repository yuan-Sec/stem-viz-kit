@echo off
chcp 936 >nul
title 科学可视化课堂
cd /d "%~dp0"
set "TARGET=%~dp0总目录.html"
if not exist "%TARGET%" (
  echo 找不到 总目录.html，请确认本文件与总目录.html 在同一目录。
  pause
  exit /b
)
set "URL=file:///%TARGET:\=/%"
set "CHROME1=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
set "CHROME2=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
set "EDGE1=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
set "EDGE2=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if exist "%CHROME1%" (
  start "" "%CHROME1%" --app="%URL%" --start-maximized --no-first-run
  exit /b
)
if exist "%CHROME2%" (
  start "" "%CHROME2%" --app="%URL%" --start-maximized --no-first-run
  exit /b
)
if exist "%EDGE1%" (
  start "" "%EDGE1%" --app="%URL%" --start-maximized --no-first-run
  exit /b
)
if exist "%EDGE2%" (
  start "" "%EDGE2%" --app="%URL%" --start-maximized --no-first-run
  exit /b
)
start "" "%TARGET%"
