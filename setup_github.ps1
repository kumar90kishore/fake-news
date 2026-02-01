# Quick Git Setup Script for Windows PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "GitHub Upload Helper" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
$gitExists = Get-Command git -ErrorAction SilentlyContinue
if (-not $gitExists) {
    Write-Host "ERROR: Git is not installed!" -ForegroundColor Red
    Write-Host "Please install Git from: https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit
}

Write-Host "Git is installed!" -ForegroundColor Green
Write-Host ""

# Get GitHub username
$username = Read-Host "Enter your GitHub username"
Write-Host ""

# Initialize repository
Write-Host "Initializing Git repository..." -ForegroundColor Yellow
git init

Write-Host "Adding files..." -ForegroundColor Yellow
git add .

Write-Host "Creating initial commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Fake News Detection ML Project with 97.6% accuracy"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Go to: https://github.com/new" -ForegroundColor Yellow
Write-Host "2. Repository name: FakeNewsDetection" -ForegroundColor Yellow
Write-Host "3. Description: Fake News Detection using Machine Learning - 97.6% accuracy" -ForegroundColor Yellow
Write-Host "4. Choose Public or Private" -ForegroundColor Yellow
Write-Host "5. DO NOT initialize with README" -ForegroundColor Yellow
Write-Host "6. Click 'Create repository'" -ForegroundColor Yellow
Write-Host ""
Write-Host "Then run these commands:" -ForegroundColor Green
Write-Host ""
Write-Host "git remote add origin https://github.com/$username/FakeNewsDetection.git" -ForegroundColor Cyan
Write-Host "git branch -M main" -ForegroundColor Cyan
Write-Host "git push -u origin main" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your repository will be at:" -ForegroundColor Green
Write-Host "https://github.com/$username/FakeNewsDetection" -ForegroundColor White
Write-Host ""

Read-Host "Press Enter to exit"
