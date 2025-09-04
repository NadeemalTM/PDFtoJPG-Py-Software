# PDF JPG Ntool - Professional Windows Application

## 🎯 **QUICK START** (Choose Your Path)

### ⚡ **Option 1: Auto-Setup (Recommended)**
1. **Double-click:** `setup_windows.bat`
2. **Double-click:** `run_app.bat` → Choose PyQt5 version
3. **Done!** 🎉

### ⚡ **Option 2: Manual Setup**
```powershell
py -m pip install PyMuPDF pillow PyQt5
py pdf_jpg_converter_pyqt5.py
```

## 📦 **What You Get**

### ✅ **Two GUI Versions**
- **`pdf_jpg_converter_pyqt5.py`** - **RECOMMENDED** (PyQt5 - Modern & Stable)
- **`pdf_jpg_converter.py`** - Backup (Tkinter - May have Windows compatibility issues)

### ✅ **Core Features**
- **PDF → JPG**: Convert unlimited PDF files to high-quality JPG images (300 DPI)
- **JPG → PDF**: Combine multiple JPG/PNG/BMP/TIFF images into a single PDF
- **Multi-file selection**: Select multiple files at once
- **Progress tracking**: Real-time progress bar with cancel option
- **Professional GUI**: Modern PyQt5 interface
- **Comprehensive error handling**: Handles all edge cases
- **Detailed logging**: Real-time status updates
- **Threading**: Non-blocking UI during conversions

## 🚀 **Installation & Usage**

### **Step 1: Install Dependencies**
Run the automated installer:
```powershell
.\setup_windows.bat
```

Or manually:
```powershell
py -m pip install PyMuPDF pillow PyQt5 pyinstaller
```

### **Step 2: Run Application**
```powershell
.\run_app.bat
```

Or directly:
```powershell
py pdf_jpg_converter_pyqt5.py    # PyQt5 version (recommended)
py pdf_jpg_converter.py          # Tkinter version (backup)
```

### **Step 3: Build Executable (Optional)**
```powershell
.\build_pyqt5.bat
```

Output: `dist\PDF-JPG-Converter-PyQt5.exe` (standalone, no Python required)

## 🛠️ **Troubleshooting**

### **Common Issues & Solutions:**

| Problem | Solution |
|---------|----------|
| `pip not found` | Use: `py -m pip install ...` |
| `Python not found` | Install from python.org with "Add to PATH" checked |
| `Tkinter TCL error` | Use PyQt5 version: `py pdf_jpg_converter_pyqt5.py` |
| `Platform libraries` warning | Safe to ignore - app will work |
| Large .exe file (30-50MB) | Normal for PyInstaller builds |

**Full troubleshooting guide:** See `TROUBLESHOOTING.md`

## 📁 **File Structure**

```
📁 Your Folder/
├── 📄 pdf_jpg_converter_pyqt5.py    # Main application (PyQt5)
├── 📄 pdf_jpg_converter.py          # Backup application (Tkinter)
├── 📄 requirements.txt              # Package dependencies
├── 📄 README.md                     # This file
├── 📄 TROUBLESHOOTING.md            # Detailed troubleshooting
├── 🚀 setup_windows.bat             # Auto-installer
├── 🚀 run_app.bat                   # App launcher
├── 🚀 build_pyqt5.bat               # Build PyQt5 executable
├── 🚀 build_exe_fixed.bat           # Build Tkinter executable
└── 📄 icon_instructions.txt         # Icon creation guide
```

## 🎨 **Application Features**

### **PDF → JPG Conversion**
- **High Quality**: 300 DPI output
- **Batch Processing**: Handle unlimited PDF files
- **Organized Output**: Creates subfolders for each PDF
- **Page Naming**: `filename_page_001.jpg`, `filename_page_002.jpg`, etc.

### **JPG → PDF Conversion**
- **Multiple Formats**: JPG, PNG, BMP, TIFF support
- **Smart Conversion**: Auto-converts to RGB if needed
- **Custom Naming**: Choose your own PDF name
- **Quality Preservation**: Maintains original image quality

### **User Experience**
- **Modern GUI**: Clean PyQt5 interface with styled buttons
- **Progress Tracking**: Visual progress bar and detailed logs
- **Cancellation**: Stop operations anytime
- **Error Handling**: User-friendly error messages
- **Multi-threading**: Responsive UI during long operations

## 🏗️ **Building Windows .exe File**

### **Method 1: Automated (Recommended)**
```powershell
.\build_pyqt5.bat
```

### **Method 2: Manual**
```powershell
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed --name="PDF-JPG-Converter" pdf_jpg_converter_pyqt5.py
```

### **Output**
- **Location**: `dist\PDF-JPG-Converter-PyQt5.exe`
- **Size**: ~30-50MB (includes Python + all libraries)
- **Standalone**: Works on any Windows computer without Python

## ✅ **Production-Ready Features**

- **Type Hints**: Full type annotation for better code quality
- **Error Recovery**: Handles corrupted files gracefully
- **Memory Management**: Efficient processing of large files
- **Resource Cleanup**: Properly closes all file handles
- **Thread Safety**: Safe multi-threaded operations
- **Windows Compatibility**: Tested on Windows 7/8/10/11

## 🎯 **System Requirements**

### **Development**
- Windows 7/8/10/11
- Python 3.7+ 
- 100MB free disk space

### **End Users (with .exe)**
- Windows 7/8/10/11
- No Python installation required
- 50MB free disk space

## 🚀 **Ready to Use!**

Your professional PDF/JPG converter is ready! The PyQt5 version provides the best Windows compatibility and user experience.

**Next Steps:**
1. Run `.\setup_windows.bat` to install everything
2. Test with `.\run_app.bat`
3. Build your .exe with `.\build_pyqt5.bat`
4. Distribute the standalone .exe file to any Windows computer!

**Your PDF JPG Ntool is ready for professional use! 🚀**
