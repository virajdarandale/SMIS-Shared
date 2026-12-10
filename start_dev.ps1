# AI-SMIS PowerShell Launcher
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Starting AI-SMIS Stock Market Intelligence System" -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""

$rootPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $rootPath

# 1. Verify Virtual Environment
$pythonExe = Join-Path $rootPath "backend\venv\Scripts\python.exe"
if (-not (Test-Path $pythonExe)) {
    Write-Host "[ERROR] Virtual environment not found at backend\venv" -ForegroundColor Red
    exit 1
}

# 2. Check Port 8000
$port8000Active = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Where-Object { $_.State -eq 'Listen' }
if ($port8000Active) {
    Write-Host "[INFO] Backend is already running on port 8000." -ForegroundColor Yellow
} else {
    Write-Host "[1/2] Starting Backend on http://127.0.0.1:8000 ..." -ForegroundColor Green
    Start-Process -FilePath $pythonExe -ArgumentList "backend\run.py" -WorkingDirectory $rootPath -WindowStyle Minimized
}

# 3. Check Port 5173
$port5173Active = Get-NetTCPConnection -LocalPort 5173 -ErrorAction SilentlyContinue | Where-Object { $_.State -eq 'Listen' }
if ($port5173Active) {
    Write-Host "[INFO] Frontend is already running on port 5173." -ForegroundColor Yellow
} else {
    Write-Host "[2/2] Starting Frontend on http://127.0.0.1:5173 ..." -ForegroundColor Green
    Start-Process cmd -ArgumentList "/c npm --prefix frontend run dev" -WorkingDirectory $rootPath -WindowStyle Minimized
}

Write-Host ""
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Platform is Live!" -ForegroundColor Green
Write-Host "--------------------------------------------------------" -ForegroundColor Cyan
Write-Host "Frontend Application: http://127.0.0.1:5173" -ForegroundColor White
Write-Host "Backend API & Docs:   http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host "Unified Production:   http://127.0.0.1:8000" -ForegroundColor White
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""
