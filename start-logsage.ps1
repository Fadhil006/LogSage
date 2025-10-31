# LogSage Startup Script for Windows PowerShell
Write-Host "🚀 Starting LogSage..." -ForegroundColor Green
Write-Host ""

# Check if backend config exists
$configPath = "backend\src\custom\config.py"
if (Test-Path $configPath) {
    $configContent = Get-Content $configPath -Raw
    if ($configContent -match 'GEMINI_API_KEY = "YOUR_API_KEY_HERE"') {
        Write-Host "⚠️  WARNING: Gemini API key not configured!" -ForegroundColor Yellow
        Write-Host "   Edit backend\src\custom\config.py and add your API key" -ForegroundColor Yellow
        Write-Host ""
    }
}

Write-Host "Starting Backend (FastAPI)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; python api.py"

Write-Host "Waiting for backend to start..." -ForegroundColor Cyan
Start-Sleep -Seconds 3

Write-Host "Starting Frontend (Vite)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev"

Write-Host ""
Write-Host "✅ LogSage is starting up!" -ForegroundColor Green
Write-Host ""
Write-Host "📍 Backend:  http://localhost:8000" -ForegroundColor White
Write-Host "📍 Frontend: http://localhost:5173" -ForegroundColor White
Write-Host ""
Write-Host "Press any key to exit this window (servers will keep running)..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
