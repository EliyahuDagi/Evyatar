# Run script for Face Fun application
# This script installs dependencies and runs the application

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Evyatar's Face Fun Setup & Launch" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue

if (-not $pythonCmd) {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.9+ from https://www.python.org/" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

$pythonVersion = python --version
Write-Host "Found: $pythonVersion" -ForegroundColor Green
Write-Host ""

# Check if requirements are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$pipList = pip list 2>$null

if ($pipList -notmatch "opencv-python" -or $pipList -notmatch "mediapipe" -or $pipList -notmatch "PyQt5") {
    Write-Host "Installing required packages..." -ForegroundColor Yellow
    pip install -r requirements.txt
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    
    Write-Host "Dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "Dependencies already installed" -ForegroundColor Green
}

Write-Host ""

# Check for assets
Write-Host "Checking assets..." -ForegroundColor Yellow
$facesCount = (Get-ChildItem "assets/faces" -Filter "*.png" -ErrorAction SilentlyContinue).Count
$accessoriesCount = (Get-ChildItem "assets/accessories" -Filter "*.png" -ErrorAction SilentlyContinue).Count

if ($facesCount -eq 0 -and $accessoriesCount -eq 0) {
    Write-Host "WARNING: No assets found!" -ForegroundColor Red
    Write-Host "The application will work, but face replacements and accessories won't be available." -ForegroundColor Yellow
    Write-Host "Please add PNG images to assets/faces/ and assets/accessories/" -ForegroundColor Yellow
    Write-Host "See assets/README.md for details" -ForegroundColor Yellow
} else {
    Write-Host "Found $facesCount face(s) and $accessoriesCount accessory(ies)" -ForegroundColor Green
}

Write-Host ""
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Starting Face Fun Application..." -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Instructions:" -ForegroundColor Yellow
Write-Host "1. Position yourself in front of the camera" -ForegroundColor White
Write-Host "2. Click buttons to apply effects" -ForegroundColor White
Write-Host "3. Click 'Wave Hand!' and wave to see hand effects" -ForegroundColor White
Write-Host "4. Use 'Take Photo' to capture images" -ForegroundColor White
Write-Host "5. Use 'Reset All' to clear effects" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C here or close the window to exit" -ForegroundColor Yellow
Write-Host ""

# Run the application
python main.py

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Application exited with an error" -ForegroundColor Red
    Read-Host "Press Enter to exit"
}
