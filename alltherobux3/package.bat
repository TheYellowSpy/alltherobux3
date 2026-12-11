
@echo off
setlocal

if not exist "data" mkdir "data"

echo [1/2] Compiling source executables...

for %%F in (source\*.py) do (
    echo Compiling %%~nxF

    pyinstaller --onefile --noconfirm --clean ^
        --name "%%~nF" ^
        --distpath "data" ^
        --workpath "build\%%~nF" ^
        "%%F"

    if errorlevel 1 exit /b 1
)

echo [2/2] Building installer...

pyinstaller --onefile --uac-admin --windowed --noconfirm ^
    --add-data "data;data" ^
    --icon=alltherobuxicon.ico ^
    alltherobux3installer.py

echo.
echo Build complete!
pause
