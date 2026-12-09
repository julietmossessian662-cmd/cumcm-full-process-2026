@echo off
rem ============================================================
rem  编译 + 三项计数检查（论文终版验收）
rem  与 compile_check.sh 等价，但不需要 Git Bash / latexmk / Perl
rem  用法：放在论文工程根目录（与 main.tex 同级）双击运行
rem  要求：xelatex 在 PATH（MiKTeX 或 TeX Live）
rem ============================================================
cd /d "%~dp0"
if not exist main.tex (
  echo 没找到 main.tex，请把本文件放到论文工程根目录（与 main.tex 同级）
  pause
  exit /b 1
)
xelatex -interaction=nonstopmode main.tex >nul 2>&1
xelatex -interaction=nonstopmode main.tex >nul 2>&1
if not exist main.log (
  echo 没有生成 main.log，xelatex 可能没装好或不在 PATH
  pause
  exit /b 1
)
set /a errors=0
set /a overfull=0
set /a missing=0
for /f "delims=" %%l in ('findstr /r "^!" main.log 2^>nul') do set /a errors+=1
for /f "delims=" %%l in ('findstr /c:"Overfull" main.log 2^>nul') do set /a overfull+=1
for /f "delims=" %%l in ('findstr /c:"Missing character" main.log 2^>nul') do set /a missing+=1
echo =================== 编译结果 ===================
echo 错误数: %errors%
echo Overfull: %overfull%
echo Missing character: %missing%
echo 页数:
findstr /c:"Output written" main.log
echo.
echo === 错误详情（如有）===
findstr /r "^!" main.log
echo ==================================================
echo 验收标准：错误 / Overfull / Missing character 三项都为 0
pause
