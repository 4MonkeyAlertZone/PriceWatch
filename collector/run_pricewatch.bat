@echo off
cd /d "%~dp0"
set PYTHONUTF8=1
echo ==== %date% %time% >> pricewatch_run.log
where py >nul 2>&1
if %errorlevel%==0 (py -3 run_pricewatch.py %* >> pricewatch_run.log 2>&1) else (python run_pricewatch.py %* >> pricewatch_run.log 2>&1)
