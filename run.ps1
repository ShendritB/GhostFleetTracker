Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  Ghost Fleet Tracker - Windows Runner" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

Write-Host "[1/3] Checking dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

$env:MQTT_PREFIX = "fleet_" + -join ((48..57) + (97..122) | Get-Random -Count 8 | % {[char]$_})
Write-Host "[System] Generated unique MQTT_PREFIX: $env:MQTT_PREFIX" -ForegroundColor Cyan

Write-Host "[2/3] Starting Fleet Simulator in new window..." -ForegroundColor Yellow
Start-Process cmd -ArgumentList "/c set MQTT_PREFIX=$env:MQTT_PREFIX && python simulator.py" -NoNewWindow:$false

Write-Host "[3/3] Starting FastAPI Server..." -ForegroundColor Yellow
Write-Host "Tips: Web UI will be available at http://localhost:8000" -ForegroundColor Green
uvicorn main:app --reload --host 0.0.0.0 --port 8000
