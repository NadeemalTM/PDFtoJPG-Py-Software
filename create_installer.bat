@echo off
echo ================================================
echo PDF JPG Ntool - Installation Creator
echo ================================================
echo.
echo This script creates a simple installer package
echo for easy distribution of PDF JPG Ntool.
echo.

if not exist "PDF_JPG_Ntool.exe" (
    echo ❌ PDF_JPG_Ntool.exe not found!
    echo Please run build_simple.bat first to create the executable.
    pause
    exit /b 1
)

:: Create distribution folder
if not exist "Distribution" mkdir "Distribution"

echo ✅ Creating distribution package...

:: Copy main executable
copy "PDF_JPG_Ntool.exe" "Distribution\"

:: Copy documentation
copy "EXECUTABLE_SETUP_GUIDE.md" "Distribution\README.txt"
copy "BUG_FIX_REPORT.md" "Distribution\"

:: Create installer script
echo @echo off > "Distribution\Install.bat"
echo echo ============================================= >> "Distribution\Install.bat"
echo echo    PDF JPG Ntool - Quick Installer >> "Distribution\Install.bat"
echo echo ============================================= >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo echo Installing PDF JPG Ntool... >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo. >> "Distribution\Install.bat"
echo :: Create Program Files folder >> "Distribution\Install.bat"
echo set "INSTALL_DIR=%%USERPROFILE%%\Desktop\PDF JPG Ntool" >> "Distribution\Install.bat"
echo if not exist "%%INSTALL_DIR%%" mkdir "%%INSTALL_DIR%%" >> "Distribution\Install.bat"
echo. >> "Distribution\Install.bat"
echo :: Copy executable >> "Distribution\Install.bat"
echo copy "PDF_JPG_Ntool.exe" "%%INSTALL_DIR%%\" >> "Distribution\Install.bat"
echo copy "README.txt" "%%INSTALL_DIR%%\" >> "Distribution\Install.bat"
echo. >> "Distribution\Install.bat"
echo :: Create desktop shortcut >> "Distribution\Install.bat"
echo echo Creating desktop shortcut... >> "Distribution\Install.bat"
echo set "SHORTCUT_PATH=%%USERPROFILE%%\Desktop\PDF JPG Ntool.lnk" >> "Distribution\Install.bat"
echo powershell -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%%SHORTCUT_PATH%%'); $s.TargetPath = '%%INSTALL_DIR%%\PDF_JPG_Ntool.exe'; $s.WorkingDirectory = '%%INSTALL_DIR%%'; $s.Description = 'Professional PDF to JPG Converter'; $s.Save()" >> "Distribution\Install.bat"
echo. >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo echo ✅ Installation completed! >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo echo PDF JPG Ntool has been installed to: >> "Distribution\Install.bat"
echo echo %%INSTALL_DIR%% >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo echo A desktop shortcut has been created. >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo echo Would you like to start PDF JPG Ntool now? (Y/N) >> "Distribution\Install.bat"
echo set /p choice="Enter your choice: " >> "Distribution\Install.bat"
echo if /i "%%choice%%"=="Y" start "" "%%INSTALL_DIR%%\PDF_JPG_Ntool.exe" >> "Distribution\Install.bat"
echo echo. >> "Distribution\Install.bat"
echo pause >> "Distribution\Install.bat"

:: Create uninstaller
echo @echo off > "Distribution\Uninstall.bat"
echo echo ============================================= >> "Distribution\Uninstall.bat"
echo echo    PDF JPG Ntool - Uninstaller >> "Distribution\Uninstall.bat"
echo echo ============================================= >> "Distribution\Uninstall.bat"
echo echo. >> "Distribution\Uninstall.bat"
echo echo This will remove PDF JPG Ntool from your system. >> "Distribution\Uninstall.bat"
echo echo. >> "Distribution\Uninstall.bat"
echo set /p confirm="Are you sure? (Y/N): " >> "Distribution\Uninstall.bat"
echo if /i not "%%confirm%%"=="Y" exit /b 0 >> "Distribution\Uninstall.bat"
echo. >> "Distribution\Uninstall.bat"
echo set "INSTALL_DIR=%%USERPROFILE%%\Desktop\PDF JPG Ntool" >> "Distribution\Uninstall.bat"
echo if exist "%%INSTALL_DIR%%" rmdir /s /q "%%INSTALL_DIR%%" >> "Distribution\Uninstall.bat"
echo if exist "%%USERPROFILE%%\Desktop\PDF JPG Ntool.lnk" del "%%USERPROFILE%%\Desktop\PDF JPG Ntool.lnk" >> "Distribution\Uninstall.bat"
echo echo. >> "Distribution\Uninstall.bat"
echo echo ✅ PDF JPG Ntool has been uninstalled. >> "Distribution\Uninstall.bat"
echo pause >> "Distribution\Uninstall.bat"

:: Get file size
for %%I in (PDF_JPG_Ntool.exe) do set "FILESIZE=%%~zI"

echo.
echo ================================================
echo          DISTRIBUTION PACKAGE READY!
echo ================================================
echo.
echo ✅ Package created in: Distribution\
echo.
echo Contents:
echo   📁 PDF_JPG_Ntool.exe (%FILESIZE% bytes)
echo   📁 Install.bat (Quick installer)
echo   📁 Uninstall.bat (Removal tool)
echo   📁 README.txt (User guide)
echo   📁 BUG_FIX_REPORT.md (Technical details)
echo.
echo Distribution Options:
echo   1. ZIP the Distribution folder for easy sharing
echo   2. Copy Distribution contents to USB/CD
echo   3. Upload to cloud storage (Google Drive, Dropbox, etc.)
echo   4. Email the ZIP file to users
echo.
echo Users can simply:
echo   1. Extract/copy the files
echo   2. Run Install.bat for guided installation
echo   3. Or double-click PDF_JPG_Ntool.exe to run directly
echo.

echo Would you like to create a ZIP file now? (requires PowerShell)
set /p zip_choice="Create ZIP? (Y/N): "

if /i "%zip_choice%"=="Y" (
    echo.
    echo Creating ZIP file...
    powershell -Command "Compress-Archive -Path 'Distribution\*' -DestinationPath 'PDF_JPG_Ntool_v2.0_Setup.zip' -Force"
    
    if exist "PDF_JPG_Ntool_v2.0_Setup.zip" (
        echo ✅ ZIP created: PDF_JPG_Ntool_v2.0_Setup.zip
        for %%I in (PDF_JPG_Ntool_v2.0_Setup.zip) do echo ZIP size: %%~zI bytes
    ) else (
        echo ❌ ZIP creation failed
    )
)

echo.
echo 🎉 Your software is ready for distribution!
echo.
pause
