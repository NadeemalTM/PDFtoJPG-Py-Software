@echo off
echo ================================================
echo PDF JPG Ntool - Quick Build (Alternative)
echo ================================================
echo.
echo This is a simple one-line build command
echo for creating the executable quickly.
echo.

:: Install PyInstaller if needed
py -m pip install pyinstaller

echo.
echo Building PDF_JPG_Ntool.exe...
echo.

:: Simple one-file build command
py -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name="PDF_JPG_Ntool" ^
    --add-data="BUG_FIX_REPORT.md;." ^
    --hidden-import="PyQt5.QtCore" ^
    --hidden-import="PyQt5.QtGui" ^
    --hidden-import="PyQt5.QtWidgets" ^
    --hidden-import="fitz" ^
    --hidden-import="PIL" ^
    --exclude-module="tkinter" ^
    --exclude-module="matplotlib" ^
    --exclude-module="numpy" ^
    pdf_jpg_converter_pyqt5.py

if errorlevel 1 (
    echo.
    echo ❌ Build failed!
    pause
    exit /b 1
)

echo.
echo ✅ Build complete! Check the dist folder.

if exist "dist\PDF_JPG_Ntool.exe" (
    echo.
    echo Moving executable to current directory...
    move "dist\PDF_JPG_Ntool.exe" "PDF_JPG_Ntool.exe"
    echo ✅ PDF_JPG_Ntool.exe is ready!
)

echo.
pause
