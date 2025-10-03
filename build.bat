@echo off
REM CSV to SVP Converter - Build Script for Windows
REM Author: Keith Villarante
REM Version: 2.0.0

echo ========================================
echo CSV to SVP Converter - Build System
echo Author: Keith Villarante
echo Version: 2.0.0
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found, checking dependencies...

REM Install PyInstaller if not present
python -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
    if errorlevel 1 (
        echo ERROR: Failed to install PyInstaller
        pause
        exit /b 1
    )
)

echo Building executable...
python build_executable.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build completed successfully!
echo.
echo Your executable is located at:
echo   dist\CSV_to_SVP_Converter.exe
echo.
echo To distribute:
echo 1. Copy the .exe file to your target location
echo 2. For updates, use patch_system.py
echo ========================================
echo.
pause

