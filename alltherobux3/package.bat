
@echo off
setlocal
cd /d "%~dp0"

if not exist "data" mkdir "data"

echo [1/3] Compiling source executables...

for %%F in (source\*.py) do (
    if /I not "%%~nxF"=="uninst.py" (
        echo Compiling %%~nxF

        pyinstaller --onefile --noconfirm --clean ^
            --name "%%~nF" ^
            --distpath "data" ^
            --workpath "build\%%~nF" ^
            "%%F"

        if errorlevel 1 exit /b 1
    )
)

echo [2/3] Building uninstaller...

pyinstaller --onefile --uac-admin --windowed --noconfirm --clean ^
    --name "uninst" ^
    --distpath "data" ^
    --workpath "build\uninst" ^
    "source\uninst.py"

if errorlevel 1 exit /b 1

echo [3/3] Building installer...

pyinstaller --onefile --uac-admin --windowed --noconfirm ^
    --add-data "data;data" ^
    --icon=alltherobuxicon.ico ^
    alltherobux3installer.py

if errorlevel 1 exit /b 1

echo.
echo Build complete!
pause
