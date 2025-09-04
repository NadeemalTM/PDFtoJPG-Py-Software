# Windows Troubleshooting Guide
# PDF ↔ JPG Converter

## Problem Resolution Steps

### 🔧 Issue 1: "pip not found" or "Python not found"

**Solution A - Use Python Launcher:**
```powershell
py -m pip install PyMuPDF pillow PyQt5
```

**Solution B - Reinstall Python:**
1. Download Python from: https://python.org/downloads/
2. ✅ CHECK "Add Python to PATH" during installation
3. ✅ CHECK "Install pip" 
4. Restart your computer
5. Try again

**Solution C - Microsoft Store Python:**
1. Open Microsoft Store
2. Search "Python 3.13"
3. Install Python 3.13
4. Use commands with `py` instead of `python`

### 🔧 Issue 2: "Can't find a usable init.tcl" (Tkinter Error)

**This is why we created the PyQt5 version!**

**Solution:** Use the PyQt5 version instead:
```powershell
py pdf_jpg_converter_pyqt5.py
```

**Alternative Fix for Tkinter:**
1. Reinstall Python with full installer
2. Make sure "tcl/tk and IDLE" is checked during installation

### 🔧 Issue 3: "Could not find platform independent libraries"

**This is a warning, not an error.** The application should still work.

**To fix (optional):**
1. Set environment variable: `PYTHONHOME=C:\Python313`
2. Or reinstall Python to default location

### 🔧 Issue 4: Antivirus Blocking .exe File

**Solution:**
1. Add exclusion for the `dist` folder in your antivirus
2. Or temporarily disable real-time protection during build
3. Upload to VirusTotal.com to verify it's safe

### 🔧 Issue 5: Large .exe File Size (30-50MB)

**This is normal for PyInstaller.** The file includes:
- Python interpreter
- All required libraries
- PyQt5 GUI framework

**To reduce size (advanced):**
```powershell
py -m pip install upx
py -m PyInstaller --onefile --windowed --upx-dir=PATH_TO_UPX pdf_jpg_converter_pyqt5.py
```

### 🔧 Issue 6: "Access Denied" or Permission Errors

**Solution:**
1. Run Command Prompt as Administrator
2. Or change to a folder you have write access to
3. Make sure target folder isn't read-only

### 🔧 Issue 7: Application Won't Start on Other Computers

**Solution:**
1. Install Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe
2. Or build with `--onefile --windowed --add-data` to include all dependencies

## ✅ Quick Testing Commands

**Test Python:**
```powershell
py --version
```

**Test Packages:**
```powershell
py -c "import fitz; print('PyMuPDF OK')"
py -c "import PIL; print('Pillow OK')"
py -c "import PyQt5; print('PyQt5 OK')"
```

**Test Application:**
```powershell
py pdf_jpg_converter_pyqt5.py
```

## 🚀 Recommended Installation Order

1. **Run setup script:**
   ```powershell
   .\setup_windows.bat
   ```

2. **Test the application:**
   ```powershell
   .\run_app.bat
   ```

3. **Build executable:**
   ```powershell
   .\build_pyqt5.bat
   ```

## 📞 Still Having Issues?

**Check these files exist:**
- ✅ `pdf_jpg_converter_pyqt5.py` (main PyQt5 application)
- ✅ `pdf_jpg_converter.py` (backup Tkinter version)
- ✅ `requirements.txt` (package list)
- ✅ `setup_windows.bat` (installer script)

**System Requirements:**
- ✅ Windows 7/8/10/11
- ✅ Python 3.7 or newer
- ✅ 100MB free disk space
- ✅ Administrator rights (for installation only)

**Final Resort - Clean Installation:**
1. Uninstall Python completely
2. Delete `%APPDATA%\Python` folder
3. Download fresh Python from python.org
4. Install with "Add to PATH" checked
5. Restart computer
6. Run `.\setup_windows.bat`

## 🎯 Success Indicators

**Application started successfully when you see:**
- ✅ PyQt5 window opens (modern GUI)
- ✅ No console error messages
- ✅ "PDF ↔ JPG Converter" title visible
- ✅ Buttons are clickable

**Build successful when you see:**
- ✅ `dist\PDF-JPG-Converter-PyQt5.exe` file created
- ✅ File size 30-50MB (normal)
- ✅ No error messages in build log
