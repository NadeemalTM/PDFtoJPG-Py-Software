@echo off 
echo ============================================= 
echo    PDF JPG Ntool - Quick Installer 
echo ============================================= 
echo. 
echo Installing PDF JPG Ntool... 
echo. 
 
:: Create Program Files folder 
set "INSTALL_DIR=%USERPROFILE%\Desktop\PDF JPG Ntool" 
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%" 
 
:: Copy executable 
copy "PDF_JPG_Ntool.exe" "%INSTALL_DIR%\" 
copy "README.txt" "%INSTALL_DIR%\" 
 
:: Create desktop shortcut 
echo Creating desktop shortcut... 
set "SHORTCUT_PATH=%USERPROFILE%\Desktop\PDF JPG Ntool.lnk" 
powershell -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%SHORTCUT_PATH%'); $s.TargetPath = '%INSTALL_DIR%\PDF_JPG_Ntool.exe'; $s.WorkingDirectory = '%INSTALL_DIR%'; $s.Description = 'Professional PDF to JPG Converter'; $s.Save()" 
 
echo. 
echo ✅ Installation completed! 
echo. 
echo PDF JPG Ntool has been installed to: 
echo %INSTALL_DIR% 
echo. 
echo A desktop shortcut has been created. 
echo. 
echo Would you like to start PDF JPG Ntool now? (Y/N) 
set /p choice="Enter your choice: " 
if /i "%choice%"=="Y" start "" "%INSTALL_DIR%\PDF_JPG_Ntool.exe" 
echo. 
pause 
