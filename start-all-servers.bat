@echo off
echo.
echo ===================================
echo 🚀 Starting CalmSteps - Full System
echo ===================================
echo.

set SCRIPT_DIR=%~dp0

echo ✅ Starting Resume Analyzer (port 5050)...
start "Resume Analyzer" cmd /k "cd /d %SCRIPT_DIR% && python resume_analyzer_backend.py"
timeout /t 2 /nobreak >nul

echo ✅ Starting Jobs API (port 5051)...
start "Jobs API" cmd /k "cd /d %SCRIPT_DIR% && python jobs_api.py"
timeout /t 2 /nobreak >nul

echo ✅ Starting Frontend (port 8000)...
start "Frontend Server" cmd /k "cd /d %SCRIPT_DIR% && python -m http.server 8000"
timeout /t 1 /nobreak >nul

echo.
echo ====================================
echo ✅ All Systems Running!
echo ====================================
echo.
echo 📊 Resume Analyzer: http://localhost:5050
echo 💼 Jobs API:        http://localhost:5051
echo 🌐 Frontend:        http://localhost:8000
echo.
echo Opening browser...
timeout /t 2 /nobreak >nul
start http://localhost:8000/CalmSteps-Website.html

echo.
echo Three windows opened. Close all to stop servers.
echo.
pause
