@echo off
echo ================================================
echo PDF JPG Ntool v2.0 - Stable Edition
echo ================================================
echo.
echo Note: Any Python library warnings can be ignored.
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

echo Choose version to run:
echo 1. PyQt5 version (recommended for Windows)
echo 2. Tkinter version (may have compatibility issues)
echo.
choice /c 12 /m "Enter your choice"

if errorlevel 2 goto :run_tkinter
if errorlevel 1 goto :run_pyqt5

:run_pyqt5
echo.
echo Starting PDF JPG Ntool (PyQt5 version)...
echo Using Python command: %PYTHON_CMD%
echo.

%PYTHON_CMD% pdf_jpg_converter_pyqt5.py

if errorlevel 1 (
    echo.
    echo ================================================
    echo APPLICATION ERROR!
    echo ================================================
    echo.
    echo The PyQt5 application failed to start. This might be because:
    echo 1. PyQt5 is not installed
    echo 2. Required packages are missing
    echo.
    echo Please run: .\setup_windows.bat
    echo.
    pause
)
goto :end

:run_tkinter
echo.
echo Starting PDF JPG Ntool (Tkinter version)...
echo Using Python command: %PYTHON_CMD%
echo.
echo WARNING: Tkinter may have compatibility issues on your system.
echo.

%PYTHON_CMD% pdf_jpg_converter.py

if errorlevel 1 (
    echo.
    echo ================================================
    echo APPLICATION ERROR!
    echo ================================================
    echo.
    echo The Tkinter application failed to start. This might be because:
    echo 1. Tkinter is not properly installed
    echo 2. Python installation has TCL/TK issues
    echo.
    echo Try running the PyQt5 version instead.
    echo.
    pause
)

:end
