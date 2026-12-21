# 一键：从源模板重置 dev 副本 → 补入开场界面 → 构建测试版（不覆盖正式成品）
# 用法： & ".\assets\splash\build_splash.ps1"
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Copy-Item -LiteralPath (Join-Path $root 'assets\_template.html') -Destination (Join-Path $root 'assets\_template_dev.html') -Force
python (Join-Path $root 'assets\splash\patch_all.py')
& (Join-Path $root 'assets\build.ps1') -Template '_template_dev.html' -Out '王者口算_开场测试.html'