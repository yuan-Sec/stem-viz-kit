#!/usr/bin/env bash
# macOS / Linux 一键打开总目录（Windows 请双击 启动课堂.bat）
set -e
cd "$(dirname "$0")"
target="$PWD/总目录.html"
if [ ! -f "$target" ]; then
  echo "找不到 总目录.html，请确认本脚本与 总目录.html 在同一目录。"
  exit 1
fi
if command -v open >/dev/null 2>&1; then
  open "$target"
elif command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$target" >/dev/null 2>&1
else
  echo "请用浏览器打开：$target"
fi