#requires -Version 5.1
<#
.SYNOPSIS
  期末论文工具一键安装（Windows 10/11，需要 winget）。
.DESCRIPTION
  安装 Python 3 + pip 依赖（pymupdf / matplotlib / numpy / python-docx），
  默认同时安装 MiKTeX（LaTeX）。只写 Word 论文可加 -NoLaTeX 跳过。
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File .\一键安装.ps1
  powershell -ExecutionPolicy Bypass -File .\一键安装.ps1 -NoLaTeX
#>
[CmdletBinding()]
param(
    [switch]$NoLaTeX
)

$ErrorActionPreference = 'Stop'

function Test-Command($name) {
    return [bool](Get-Command $name -ErrorAction SilentlyContinue)
}

function Update-SessionPath {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
                [Environment]::GetEnvironmentVariable('Path', 'User')
}

Write-Host "== 1/4 检查 winget ==" -ForegroundColor Cyan
if (-not (Test-Command 'winget')) {
    Write-Host "没找到 winget。请打开微软商店安装「应用安装程序」(App Installer)，或按 期末论文使用说明.md 里的手动步骤安装。" -ForegroundColor Red
    exit 1
}

Write-Host "== 2/4 安装 Python 3 ==" -ForegroundColor Cyan
if (Test-Command 'python') {
    Write-Host "已检测到 Python，跳过安装"
} else {
    winget install --id Python.Python.3.13 -e --silent --accept-package-agreements --accept-source-agreements
}
Update-SessionPath
if (-not (Test-Command 'python')) {
    Write-Host "Python 已装好，但当前窗口还没识别。请关掉本窗口、重新打开 PowerShell，再运行一次本脚本。" -ForegroundColor Yellow
    exit 0
}

Write-Host "== 3/4 安装 Python 依赖 ==" -ForegroundColor Cyan
python -m pip install --upgrade pip
python -m pip install pymupdf matplotlib numpy python-docx

if (-not $NoLaTeX) {
    Write-Host "== 4/4 安装 MiKTeX（LaTeX） ==" -ForegroundColor Cyan
    if (Test-Command 'xelatex') {
        Write-Host "已检测到 LaTeX，跳过安装"
    } else {
        winget install --id MiKTeX.MiKTeX -e --silent --accept-package-agreements --accept-source-agreements
    }
    Update-SessionPath
}

Write-Host ""
Write-Host "== 验证 ==" -ForegroundColor Cyan
python --version
python -c "import fitz, docx, matplotlib; print('Python 依赖 OK')"
if (-not $NoLaTeX) {
    if (Test-Command 'xelatex') {
        xelatex --version | Select-Object -First 1
    } else {
        Write-Host "xelatex 要重新打开终端后才会进 PATH。MiKTeX 首次编译中文模板会自动补装缺失宏包，请保持联网并允许安装。" -ForegroundColor Yellow
    }
}
Write-Host "完成。接下来看本目录的 期末论文使用说明.md" -ForegroundColor Green
