@echo off
setlocal
cd /d "%~dp0"

echo [1/2] Starting Backend (FastAPI on http://localhost:8000)...
start "Omskodoku Backend" cmd /k "cd /d "%~dp0backend" && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

echo [2/2] Starting Frontend (Vite on http://localhost:5173)...
start "Omskodoku Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo.
echo Services are starting:
echo   Backend Swagger: http://localhost:8000/docs
echo   Frontend SPA:    http://localhost:5173
endlocal
