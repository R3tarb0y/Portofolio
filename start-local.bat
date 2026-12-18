@echo off
cd /d "%~dp0"
echo ========================================================
echo  BEYOND THE CODE - LOCAL PORTFOLIO
 echo  Open http://localhost:3000/
echo  Press Ctrl+C to stop.
echo ========================================================
where py >nul 2>nul
if %errorlevel%==0 (
  py -m http.server 3000 --directory public
) else (
  python -m http.server 3000 --directory public
)
pause
