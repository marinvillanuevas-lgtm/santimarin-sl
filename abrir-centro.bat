@echo off
cd /d "%~dp0"
set GIT=git
if exist "C:\Program Files\Git\cmd\git.exe" set GIT="C:\Program Files\Git\cmd\git.exe"
%GIT% pull --ff-only origin main
where python >nul 2>nul && (python centro.py) || (py centro.py)
pause
