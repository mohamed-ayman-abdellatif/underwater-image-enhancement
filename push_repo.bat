@echo off
title Push Underwater Image Enhancer Repository
echo ====================================================
echo  Mohamed's Git Deployer: Underwater Image Enhancer
echo ====================================================
echo.

cd /d "%~dp0"

echo [1/5] Initializing Git...
git init

echo [2/5] Staging files...
git add .

echo [3/5] Committing changes...
git commit -m "Initialize project: Red wavelength color correction & CLAHE contrast boost with Dockerfile support"

echo [4/5] Setting branch to main...
git branch -M main

echo [5/5] Adding remote destination...
git remote remove origin >nul 2>&1
git remote add origin https://github.com/mohamed-ayman-abdellatif/underwater-image-enhancement.git

echo.
echo ====================================================
echo  Ready to push! Please create a repository named:
echo  "underwater-image-enhancement" on your GitHub first.
echo ====================================================
echo.
git push -u origin main

echo.
echo ====================================================
echo  Completed! Press any key to exit.
echo ====================================================
echo.
pause
