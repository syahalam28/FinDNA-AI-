@echo off
echo ========================================================
echo  Launching FinDNA AI Full-Stack Platform
echo ========================================================
echo [1/2] Starting FastAPI Backend on http://localhost:8000 ...
start "FinDNA Backend (Port 8000)" cmd /k "cd apps\backend && uv run uvicorn findna.main:build_application --factory --host 127.0.0.1 --port 8000 --reload"

echo Waiting 3 seconds for backend initialization...
timeout /t 3 /nobreak > nul

echo [2/2] Starting Next.js Frontend on http://localhost:3000 ...
start "FinDNA Frontend (Port 3000)" cmd /k "cd apps\frontend && npm run dev"

echo.
echo ========================================================
echo  FinDNA AI is running!
echo  - Frontend Web:   http://localhost:3000
echo  - Backend API:    http://localhost:8000
echo  - OpenAPI Docs:   http://localhost:8000/docs
echo ========================================================
echo.
pause
