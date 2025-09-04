@echo off
echo ================================================
echo PDF JPG Converter - Build Script
echo ================================================
echo.

echo Checking if PyInstaller is installed...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
) else (
    echo PyInstaller is already installed.
)

echo.
echo Building executable...
echo.

pyinstaller --onefile --windowed --name="PDF-JPG-Converter" pdf_jpg_converter.py

if exist "dist\PDF-JPG-Converter.exe" (
    echo.
    echo ================================================
    echo BUILD SUCCESSFUL!
    echo ================================================
    echo.
    echo Executable created: dist\PDF-JPG-Converter.exe
    echo File size: 
    for %%A in ("dist\PDF-JPG-Converter.exe") do echo %%~zA bytes
    echo.
    echo You can now distribute this .exe file to any Windows computer.
    echo No Python installation required on target machines.
    echo.
    pause
    
    echo Opening dist folder...
    start explorer dist
) else (
    echo.
    echo ================================================
    echo BUILD FAILED!
    echo ================================================
    echo.
    echo Please check the error messages above.
    echo Make sure all required packages are installed:
    echo pip install -r requirements.txt
    echo.
    pause
)

echo.
echo Cleaning up build files...
if exist "build" rmdir /s /q build
if exist "PDF-JPG-Converter.spec" del "PDF-JPG-Converter.spec"

echo Done!
pause
