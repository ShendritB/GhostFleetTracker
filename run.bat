@echo off
echo ==========================================
echo   Ghost Fleet Tracker - Windows Runner
echo ==========================================

echo [1/3] Checking dependencies...
pip install -r requirements.txt

echo [2/3] Starting Fleet Simulator in new window...
start "Fleet Simulator" cmd /c "python simulator.py"

echo [3/3] Starting FastAPI Server...
echo Tips: Web UI will be available at http://localhost:8000
uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause
