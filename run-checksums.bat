@echo off
setlocal enabledelayedexpansion
REM DGelectron Dependencies Maintenance & Checksum Generator
REM ========================================================

echo.
echo ========================================================
echo DGelectron Depencies - Clean JSON & Checksum Generator
echo ========================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Cleaning data.json and gamefixer.json...
python clean_json.py data.json gamefixer.json

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to clean JSON files
    pause
    exit /b 1
)

echo.
echo [2/4] Generating checksums for current directory...
python generate_checksums.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to generate checksums
    pause
    exit /b 1
)

echo.
echo [3/4] Verifying generated checksums...
python generate_checksums.py --verify

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Verification failed
    pause
    exit /b 1
)

echo.
echo [4/4] Success! JSON files updated and checksums verified.
echo.
echo Output file: checksums.json
echo.
echo Next steps:
echo   - Run 'python generate_checksums.py --update' to update checksums
echo   - Run 'python generate_checksums.py --verify' to verify files
echo   - See README-CHECKSUMS.md for more options
echo.

pause
