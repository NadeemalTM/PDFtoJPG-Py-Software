@echo off
echo ================================================
echo PDF JPG Converter - PyQt5 Build Script
echo ================================================
echo.

:: Check which Python command works
py --version >nul 2>&1
if errorlevel 1 (
    python --version >nul 2>&1
    if errorlevel 1 (
        echo Python not found! Please run setup_windows.bat first.
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python
    )
) else (
    set PYTHON_CMD=py
)

echo Using Python command: %PYTHON_CMD%
%PYTHON_CMD% --version
echo.

echo Checking if PyInstaller is installed...
%PYTHON_CMD% -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    %PYTHON_CMD% -m pip install pyinstaller
    if errorlevel 1 (
        echo Failed to install PyInstaller!
        pause
        exit /b 1
    )
) else (
    echo PyInstaller is already installed.
)

echo.
echo Building PyQt5 version executable...
echo.

%PYTHON_CMD% -m PyInstaller --onefile --windowed --name="PDF-JPG-Converter-PyQt5" pdf_jpg_converter_pyqt5.py

if exist "dist\PDF-JPG-Converter-PyQt5.exe" (
    echo.
    echo ================================================
    echo BUILD SUCCESSFUL!
    echo ================================================
    echo.
    echo Executable created: dist\PDF-JPG-Converter-PyQt5.exe
    echo.
    for %%A in ("dist\PDF-JPG-Converter-PyQt5.exe") do (
        set /a "size=%%~zA/1024/1024"
        echo File size: %%~zA bytes (approximately !size! MB)
    )
    echo.
    echo This is the PyQt5 version - more stable for Windows!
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
    echo Make sure all required packages are installed by running:
    echo    .\setup_windows.bat
    echo.
    pause
)

echo.
echo Cleaning up build files...
if exist "build" rmdir /s /q build
if exist "PDF-JPG-Converter-PyQt5.spec" del "PDF-JPG-Converter-PyQt5.spec"

echo Done!
