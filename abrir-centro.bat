@echo off
cd /d "%~dp0"
git pull origin main
where python >nul 2>nul && (python centro.py) || (py centro.py)
pause
