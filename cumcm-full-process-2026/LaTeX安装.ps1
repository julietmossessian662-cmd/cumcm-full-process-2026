#requires -Version 5.1
<#
.SYNOPSIS
  LaTeX（MiKTeX）单独下载安装脚本（Windows 10/11，需要 winget）。
.DESCRIPTION
  只安装 LaTeX，不装 Python。适合：已装好 Python、只缺 LaTeX 的同学。
  全量环境（Python + LaTeX）请用 一键安装.ps1。
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File .\LaTeX安装.ps1
#>
$ErrorActionPreference = 'Stop'

function Test-Command($name) {
    return [bool](Get-Command $name -ErrorAction SilentlyContinue)
}

Write-Host "== 1/3 检查 winget ==" -ForegroundColor Cyan
if (-not (Test-Command 'winget')) {
    Write-Host "没找到 winget。请打开微软商店安装「应用安装程序」(App Installer)，或到 miktex.org 手动下载安装。" -ForegroundColor Red
    exit 1
}

Write-Host "== 2/3 安装 MiKTeX ==" -ForegroundColor Cyan
if (Test-Command 'xelatex') {
    Write-Host "已检测到 LaTeX，跳过安装"
} else {
    winget install --id MiKTeX.MiKTeX -e --silent --accept-package-agreements --accept-source-agreements
}

# 刷新当前会话 PATH（新装的程序不会自动出现在已打开的窗口里）
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
            [Environment]::GetEnvironmentVariable('Path', 'User')

Write-Host "== 3/3 验证 ==" -ForegroundColor Cyan
if (Test-Command 'xelatex') {
    xelatex --version | Select-Object -First 1
    Write-Host "完成。" -ForegroundColor Green
} else {
    Write-Host "MiKTeX 已装好。请关掉本窗口、重新打开 PowerShell，运行 xelatex --version 验证。" -ForegroundColor Yellow
}
Write-Host "首次编译中文论文时会自动联网补装宏包，慢是正常的；弹窗问是否安装时点允许。"
Write-Host "接下来看本目录的 期末论文使用说明.md 或 templates/论文骨架/使用说明.md"
