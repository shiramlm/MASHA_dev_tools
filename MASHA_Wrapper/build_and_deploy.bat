@echo off
:: Check for admin rights
net session >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo Requesting administrator privileges...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

echo ========================================
echo   MASHA Wrapper - Build and Deploy
echo ========================================
echo.

cd /d C:\Users\masha_user\Documents\github\MASHA\MASHA_Wrapper

echo [1/3] Building MASHA_Wrapper (Debug)...
dotnet build MASHA_Wrapper.csproj -c Debug
if %ERRORLEVEL% neq 0 (
    echo.
    echo *** BUILD FAILED ***
    pause
    exit /b 1
)
echo Build OK.
echo.

set SRC=C:\Users\masha_user\Documents\github\MASHA\MASHA_Wrapper\bin\Debug\net48
set DST=C:\Program Files (x86)\OTM\OTM Drivers\MASHA

echo [2/3] Creating destination folder if needed...
if not exist "%DST%" mkdir "%DST%"

echo [3/3] Copying files to "%DST%"...
copy /y "%SRC%\MASHA_Wrapper.dll" "%DST%\"
if %ERRORLEVEL% neq 0 (
    echo *** COPY FAILED - is OTM running? Close it and retry. ***
    pause
    exit /b 1
)
copy /y "%SRC%\Config.ini" "%DST%\"

echo.
echo ========================================
echo   Deploy complete!
echo ========================================
pause
