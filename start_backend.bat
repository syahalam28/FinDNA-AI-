@echo off
echo ========================================================
echo  Starting FinDNA AI - FastAPI Backend API (Port 8000)
echo ========================================================
cd apps\backend
uv run uvicorn findna.main:build_application --factory --host 127.0.0.1 --port 8000 --reload
pause
