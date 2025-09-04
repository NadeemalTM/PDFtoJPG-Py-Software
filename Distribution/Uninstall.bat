@echo off 
echo ============================================= 
echo    PDF JPG Ntool - Uninstaller 
echo ============================================= 
echo. 
echo This will remove PDF JPG Ntool from your system. 
echo. 
set /p confirm="Are you sure? (Y/N): " 
if /i not "%confirm%"=="Y" exit /b 0 
 
set "INSTALL_DIR=%USERPROFILE%\Desktop\PDF JPG Ntool" 
if exist "%INSTALL_DIR%" rmdir /s /q "%INSTALL_DIR%" 
if exist "%USERPROFILE%\Desktop\PDF JPG Ntool.lnk" del "%USERPROFILE%\Desktop\PDF JPG Ntool.lnk" 
echo. 
echo ✅ PDF JPG Ntool has been uninstalled. 
pause 
