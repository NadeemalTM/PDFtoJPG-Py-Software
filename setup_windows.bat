@echo off
echo ================================================
echo PDF JPG Converter - Windows Setup Script
echo ================================================
echo.

echo Checking Python installation...
echo.

:: Method 1: Try py launcher
py --version >nul 2>&1
if errorlevel 1 (
    echo Python launcher 'py' not found.
    goto :check_python_direct
) else (
    echo Found Python via 'py' launcher:
    py --version
    goto :install_packages_py
)

:check_python_direct
:: Method 2: Try direct python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python 'python' command not found.
    goto :no_python
) else (
    echo Found Python via 'python' command:
    python --version
    goto :install_packages_python
)

:no_python
echo.
echo ================================================
echo PYTHON NOT FOUND!
echo ================================================
echo.
echo Please install Python from: https://python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation.
echo.
pause
exit /b 1

:install_packages_py
echo.
echo Installing packages using 'py -m pip'...
echo.

:: First, ensure pip is available
py -m ensurepip --upgrade
if errorlevel 1 (
    echo Failed to ensure pip. Trying alternative method...
    goto :download_get_pip
)

py -m pip install --upgrade pip
py -m pip install PyMuPDF pillow

if errorlevel 1 (
    echo Package installation failed. Trying alternative method...
    goto :download_get_pip
) else (
    goto :success
)

:install_packages_python
echo.
echo Installing packages using 'python -m pip'...
echo.

python -m ensurepip --upgrade
python -m pip install --upgrade pip
python -m pip install PyMuPDF pillow

if errorlevel 1 (
    echo Package installation failed.
    goto :manual_install
) else (
    goto :success
)

:download_get_pip
echo.
echo Downloading and installing pip manually...
echo.

:: Download get-pip.py
powershell -Command "(New-Object System.Net.WebClient).DownloadFile('https://bootstrap.pypa.io/get-pip.py', 'get-pip.py')"

if exist get-pip.py (
    py get-pip.py
    py -m pip install PyMuPDF pillow
    del get-pip.py
    goto :success
) else (
    echo Failed to download get-pip.py
    goto :manual_install
)

:manual_install
echo.
echo ================================================
echo AUTOMATIC INSTALLATION FAILED
echo ================================================
echo.
echo Please try manual installation:
echo.
echo 1. Download and install Python from: https://python.org/downloads/
echo 2. Make sure to check "Add Python to PATH"
echo 3. Open a new command prompt and run:
echo    py -m pip install PyMuPDF pillow
echo.
echo Alternative: Install from Microsoft Store:
echo    - Open Microsoft Store
echo    - Search for "Python 3.13"
echo    - Install Python 3.13
echo.
pause
exit /b 1

:success
echo.
echo ================================================
echo INSTALLATION SUCCESSFUL!
echo ================================================
echo.
echo Required packages installed:
echo - PyMuPDF (for PDF processing)
echo - Pillow (for image processing)
echo.
echo You can now run the application with:
echo    py pdf_jpg_converter.py
echo.
echo Or build the executable with:
echo    .\build_exe_fixed.bat
echo.
pause
