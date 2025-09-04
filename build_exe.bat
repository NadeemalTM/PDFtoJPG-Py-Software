@echo off
echo ================================================
echo PDF JPG Ntool - Executable Builder v2.0
echo ================================================
echo.
echo This script will build a standalone .exe file
echo that can run on any Windows computer without
echo requiring Python to be installed.
echo.

:: Check if PyInstaller is installed
py -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    py -m pip install pyinstaller
    if errorlevel 1 (
        echo Failed to install PyInstaller!
        pause
        exit /b 1
    )
) else (
    echo PyInstaller is already installed.
)

echo.

:: Clean previous builds
echo Cleaning previous builds...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "__pycache__" rmdir /s /q "__pycache__"
if exist "PDF_JPG_Ntool.exe" del "PDF_JPG_Ntool.exe"

echo.
echo Building executable...
echo This may take a few minutes...
echo.

:: Build the executable using the spec file
py -m PyInstaller pdf_jpg_ntool.spec

if errorlevel 1 (
    echo.
    echo ❌ Build failed!
    echo Check the error messages above.
    pause
    exit /b 1
)

:: Check if the executable was created
if exist "dist\PDF_JPG_Ntool.exe" (
    echo.
    echo ✅ Build successful!
    echo.
    echo Moving executable to current directory...
    move "dist\PDF_JPG_Ntool.exe" "PDF_JPG_Ntool.exe"
    
    echo.
    echo ================================================
    echo               BUILD COMPLETE!
    echo ================================================
    echo.
    echo ✅ PDF_JPG_Ntool.exe has been created!
    echo.
    echo File location: %CD%\PDF_JPG_Ntool.exe
    echo.
    echo You can now:
    echo 1. Run the executable directly
    echo 2. Copy it to any Windows computer
    echo 3. No Python installation required on target computers
    echo.
    
    :: Get file size
    for %%I in (PDF_JPG_Ntool.exe) do echo File size: %%~zI bytes
    
    echo.
    echo Cleaning up build files...
    if exist "build" rmdir /s /q "build"
    if exist "dist" rmdir /s /q "dist"
    
    echo.
    echo Would you like to test the executable now? (Y/N)
    set /p choice="Enter your choice: "
    if /i "%choice%"=="Y" (
        echo.
        echo Starting PDF_JPG_Ntool.exe...
        start PDF_JPG_Ntool.exe
    )
    
) else (
    echo.
    echo ❌ Executable not found in dist folder!
    echo Build may have failed.
)

echo.
pause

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
