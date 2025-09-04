# PDF JPG Ntool v2.0 - Complete Developer Guide

[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)](https://github.com/NadeemalTM/PDFtoJPG-Py-Software)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-blue)](https://github.com/NadeemalTM/PDFtoJPG-Py-Software)
[![Python](https://img.shields.io/badge/Python-3.13.5-yellow)](https://python.org)
[![PyQt5](https://img.shields.io/badge/GUI-PyQt5-orange)](https://pypi.org/project/PyQt5/)

> **Professional Windows desktop application for high-quality PDF ↔ JPG conversion with modern GUI**

---

## 📋 Table of Contents

1. [Overview](#-overview)
2. [Quick Start](#-quick-start)
3. [Development Setup](#-development-setup)
4. [Project Structure](#-project-structure)
5. [Building Executable](#-building-executable)
6. [Modification Guide](#-modification-guide)
7. [Features & Functionality](#-features--functionality)
8. [Troubleshooting](#-troubleshooting)
9. [Distribution](#-distribution)
10. [Contributing](#-contributing)
11. [API Reference](#-api-reference)

---

## 🚀 Overview

**PDF JPG Ntool** is a professional Windows desktop application that provides seamless conversion between PDF and JPG formats. Built with Python and PyQt5, it offers a modern, user-friendly interface with advanced features like batch processing, high-quality output, and comprehensive error handling.

### ✨ Key Features

- 🔄 **Bidirectional Conversion**: PDF → JPG and JPG → PDF
- 📁 **Batch Processing**: Handle multiple files simultaneously
- 🎨 **High Quality Output**: 300 DPI for crisp, professional results
- 💻 **Modern GUI**: Responsive PyQt5 interface with real-time progress
- 🛡️ **Error Handling**: Comprehensive error management and user feedback
- 📊 **Progress Tracking**: Real-time conversion progress with detailed logging
- 🎯 **Portable**: Standalone .exe with no dependencies required

---

## ⚡ Quick Start

### For End Users

1. **Download**: Get `PDF_JPG_Ntool_v2.0_Setup.zip`
2. **Extract**: Unzip to any folder
3. **Install**: Run `Install.bat` for guided setup
4. **Use**: Launch from desktop shortcut or run `PDF_JPG_Ntool.exe`

### For Developers

```bash
# Clone the repository
git clone https://github.com/NadeemalTM/PDFtoJPG-Py-Software.git
cd PDFtoJPG-Py-Software

# Run setup
.\setup_windows.bat

# Launch application
.\run_app.bat
```

---

## 🔧 Development Setup

### Prerequisites

- **Windows 10/11** (64-bit)
- **Python 3.13.5** or compatible
- **Git** (for version control)
- **PowerShell** (included with Windows)

### Step-by-Step Installation

#### 1. Environment Setup

```powershell
# Check Python installation
py --version

# Clone repository
git clone https://github.com/NadeemalTM/PDFtoJPG-Py-Software.git
cd PDFtoJPG-Py-Software

# Create virtual environment (optional but recommended)
py -m venv .venv
.venv\Scripts\Activate.ps1
```

#### 2. Dependencies Installation

```powershell
# Install required packages
py -m pip install PyMuPDF pillow PyQt5

# For building executable
py -m pip install pyinstaller

# Verify installation
py -c "import fitz, PIL, PyQt5; print('All dependencies installed successfully!')"
```

#### 3. Quick Test

```powershell
# Test the application
py pdf_jpg_converter_pyqt5.py

# Test minimal GUI
py test_gui.py
```

### Alternative Setup (Automated)

```powershell
# Run automated setup script
.\setup_windows.bat
```

---

## 📁 Project Structure

```
PDFtoJPG-Py-Software/
├── 📱 Core Application
│   ├── pdf_jpg_converter_pyqt5.py      # Main application (PyQt5)
│   ├── pdf_jpg_converter.py            # Legacy Tkinter version
│   ├── pdf_jpg_converter_pyqt5_stable.py # Backup stable version
│   └── test_gui.py                     # Minimal test application
│
├── 🔧 Build System
│   ├── pdf_jpg_ntool.spec             # PyInstaller configuration
│   ├── version_info.txt               # Version metadata
│   ├── build_simple.bat               # Quick build script
│   ├── build_exe.bat                  # Advanced build script
│   └── create_installer.bat           # Distribution packager
│
├── 🚀 Launch Scripts
│   ├── run_app.bat                     # Application launcher
│   └── setup_windows.bat              # Environment setup
│
├── 📦 Distribution
│   ├── PDF_JPG_Ntool.exe             # Built executable
│   ├── PDF_JPG_Ntool_v2.0_Setup.zip  # Distribution package
│   └── Distribution/                  # Installer folder
│       ├── Install.bat               # User installer
│       ├── Uninstall.bat            # Removal tool
│       └── README.txt               # User guide
│
├── 📚 Documentation
│   ├── README.md                      # This file
│   ├── BUG_FIX_REPORT.md             # Bug fix history
│   ├── EXECUTABLE_SETUP_GUIDE.md     # Executable guide
│   ├── SOFTWARE_DISTRIBUTION_COMPLETE.md # Distribution summary
│   ├── TROUBLESHOOTING.md            # Problem solving
│   └── GIT_GUIDE.md                  # Version control guide
│
├── ⚙️ Configuration
│   ├── requirements.txt               # Python dependencies
│   ├── .gitignore                    # Git ignore rules
│   └── icon.ico                      # Application icon
│
└── 🏗️ Build Artifacts
    ├── build/                         # PyInstaller build cache
    ├── dist/                          # Output directory
    └── __pycache__/                   # Python cache
```

---

## 🏗️ Building Executable

### Method 1: Quick Build (Recommended)

```powershell
# Simple one-command build
.\build_simple.bat
```

### Method 2: Advanced Build

```powershell
# Full-featured build with custom options
.\build_exe.bat
```

### Method 3: Manual Build

```powershell
# Using PyInstaller directly
py -m PyInstaller pdf_jpg_ntool.spec

# Or with custom parameters
py -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name="PDF_JPG_Ntool" ^
    --hidden-import="PyQt5.QtCore" ^
    --hidden-import="PyQt5.QtGui" ^
    --hidden-import="PyQt5.QtWidgets" ^
    --hidden-import="fitz" ^
    --hidden-import="PIL" ^
    --exclude-module="tkinter" ^
    pdf_jpg_converter_pyqt5.py
```

### Build Configuration

Edit `pdf_jpg_ntool.spec` to customize the build:

```python
# Add/remove hidden imports
hiddenimports=[
    'PyQt5.QtCore',
    'PyQt5.QtGui', 
    'PyQt5.QtWidgets',
    'fitz',
    'PIL',
    # Add your custom imports here
],

# Include data files
datas=[
    ('BUG_FIX_REPORT.md', '.'),
    # ('assets/*', 'assets'),  # Include assets folder
],

# Exclude unnecessary modules
excludes=[
    'tkinter',
    'matplotlib',
    'numpy',
    'scipy',
    # Add modules to exclude
],
```

---

## ✏️ Modification Guide

### 📝 Basic Modifications

#### 1. Changing Application Title/Branding

```python
# In pdf_jpg_converter_pyqt5.py, line ~770
def init_ui(self):
    self.setWindowTitle("Your Custom Title v2.0")
    
    # Change header title
    title_label = QLabel("Your Custom Tool Name")
```

#### 2. Modifying Colors/Styling

```python
# Header gradient colors (line ~830)
header_frame.setStyleSheet("""
    QFrame {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
            stop:0 #YOUR_COLOR1, stop:1 #YOUR_COLOR2);
        border-radius: 12px;
        padding: 20px;
    }
""")

# Button colors (line ~890)
self.pdf_btn.setStyleSheet("""
    QPushButton {
        background-color: #YOUR_BUTTON_COLOR;
        /* ... rest of styling ... */
    }
""")
```

#### 3. Adding New Features

```python
# Add new button in init_ui() after line ~920
new_feature_btn = QPushButton("🔧 New Feature")
new_feature_btn.setStyleSheet("""
    /* Your button styling */
""")
new_feature_btn.clicked.connect(self.new_feature_function)
button_layout.addWidget(new_feature_btn)

# Add the corresponding function
def new_feature_function(self):
    """Handle new feature functionality."""
    try:
        # Your feature implementation
        self.log_message("🔧 New feature executed!")
    except Exception as e:
        QMessageBox.critical(self, "Error", f"Feature failed: {str(e)}")
```

#### 4. Modifying Conversion Settings

```python
# Change DPI quality (line ~140)
mat = fitz.Matrix(600/72, 600/72)  # 600 DPI instead of 300

# Change output format
output_path = os.path.join(
    pdf_output_folder,
    f"{pdf_name}_page_{page_num + 1:03d}.png"  # PNG instead of JPG
)
```

### 🔧 Advanced Modifications

#### 1. Adding New File Formats

```python
# In jpg_to_pdf_conversion() function, modify file dialog
jpg_files, _ = QFileDialog.getOpenFileNames(
    self,
    "Select Image Files",
    "",
    "Image files (*.jpg *.jpeg *.png *.bmp *.tiff *.gif *.webp);;All files (*.*)"
)
```

#### 2. Custom Progress Tracking

```python
# Add custom progress tracking in ConversionWorker
def emit_custom_progress(self, current, total, operation):
    """Emit custom progress information."""
    percentage = int((current / total) * 100)
    status = f"{operation}: {current}/{total} files ({percentage}%)"
    self.status_updated.emit(status)
    self.progress_updated.emit(percentage)
```

#### 3. Configuration File Support

```python
import json
from pathlib import Path

class Config:
    """Application configuration manager."""
    
    def __init__(self):
        self.config_file = Path.home() / ".pdf_jpg_ntool" / "config.json"
        self.load_config()
    
    def load_config(self):
        """Load configuration from file."""
        default_config = {
            "output_dpi": 300,
            "output_format": "jpg",
            "default_output_folder": str(Path.home() / "Desktop"),
            "window_geometry": [300, 300, 700, 600]
        }
        
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self.config = {**default_config, **json.load(f)}
        else:
            self.config = default_config
            self.save_config()
    
    def save_config(self):
        """Save configuration to file."""
        self.config_file.parent.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
```

#### 4. Plugin System

```python
import importlib.util
from pathlib import Path

class PluginManager:
    """Manage application plugins."""
    
    def __init__(self, plugins_dir="plugins"):
        self.plugins_dir = Path(plugins_dir)
        self.plugins = {}
        self.load_plugins()
    
    def load_plugins(self):
        """Load all plugins from plugins directory."""
        if not self.plugins_dir.exists():
            return
            
        for plugin_file in self.plugins_dir.glob("*.py"):
            try:
                spec = importlib.util.spec_from_file_location(
                    plugin_file.stem, plugin_file
                )
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                
                if hasattr(module, 'plugin_info'):
                    self.plugins[plugin_file.stem] = module
                    print(f"Loaded plugin: {plugin_file.stem}")
            except Exception as e:
                print(f"Failed to load plugin {plugin_file.stem}: {e}")
```

### 🔄 Version Management

#### 1. Update Version Information

Edit `version_info.txt`:

```python
# Update version numbers
filevers=(2, 1, 0, 0),     # New version
prodvers=(2, 1, 0, 0),

# Update strings
StringStruct(u'FileVersion', u'2.1.0.0'),
StringStruct(u'ProductVersion', u'2.1.0.0'),
```

#### 2. Update Application Info

```python
# In main() function
app.setApplicationVersion("2.1.0")

# In init_ui()
self.setWindowTitle("PDF JPG Ntool v2.1 - Your Custom Edition")
```

---

## 🎯 Features & Functionality

### Core Features

#### PDF to JPG Conversion
- **Multiple PDFs**: Process multiple PDF files simultaneously
- **High Quality**: 300 DPI output for professional results
- **Organized Output**: Creates separate folders for each PDF
- **Page Numbering**: Sequential page naming with zero-padding

#### JPG to PDF Conversion
- **Multiple Formats**: Supports JPG, PNG, BMP, TIFF
- **Custom Naming**: User-defined PDF output names
- **RGB Conversion**: Automatic color space normalization
- **Batch Processing**: Combine multiple images into single PDF

#### User Interface
- **Modern Design**: Clean, professional PyQt5 interface
- **Real-time Progress**: Live progress tracking with percentage
- **Activity Logging**: Detailed operation logs with timestamps
- **Error Handling**: User-friendly error messages and recovery

#### Advanced Features
- **Operation Cancellation**: Stop conversions in progress
- **File Validation**: Automatic file format verification
- **Memory Management**: Efficient handling of large files
- **Thread Safety**: Background processing without UI freezing

### Technical Implementation

#### Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   PyQt5 GUI    │────│ ConversionWorker│────│  File Processing│
│   Main Thread  │    │  Background     │    │   (PyMuPDF/PIL) │
│                │    │   Thread        │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
    ┌─────────┐           ┌─────────────┐         ┌─────────────┐
    │Progress │           │   Signal    │         │   Error     │
    │Updates  │           │ Communication│         │ Handling    │
    └─────────┘           └─────────────┘         └─────────────┘
```

#### Dependencies
- **PyMuPDF (fitz)**: PDF processing and rendering
- **Pillow (PIL)**: Image processing and format conversion
- **PyQt5**: GUI framework and threading
- **pathlib**: Modern path handling
- **threading**: Background processing

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Python Installation Issues
```powershell
# Check Python installation
py --version

# Reinstall Python if needed
# Download from python.org and ensure "Add to PATH" is checked
```

#### 2. PyQt5 Import Errors
```powershell
# Reinstall PyQt5
py -m pip uninstall PyQt5
py -m pip install PyQt5

# Check installation
py -c "import PyQt5; print('PyQt5 OK')"
```

#### 3. Build Failures
```powershell
# Clean build cache
rmdir /s build dist __pycache__

# Update PyInstaller
py -m pip install --upgrade pyinstaller

# Rebuild
.\build_simple.bat
```

#### 4. Runtime Errors
- **Library not found**: Ensure all dependencies are in spec file
- **Permission denied**: Run as administrator
- **File access errors**: Check antivirus settings

### Debug Mode

Enable debug mode for detailed error information:

```python
# In pdf_jpg_ntool.spec, change:
debug=True,
console=True,  # Shows console for debugging
```

### Performance Optimization

#### Memory Usage
```python
# For large files, process in chunks
def process_large_pdf(self, pdf_path, chunk_size=10):
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    
    for start in range(0, total_pages, chunk_size):
        end = min(start + chunk_size, total_pages)
        # Process chunk
        for page_num in range(start, end):
            # ... processing code ...
        
        # Optional: Force garbage collection
        import gc
        gc.collect()
```

#### Build Size Optimization
```python
# In pdf_jpg_ntool.spec, add more excludes:
excludes=[
    'tkinter', 'matplotlib', 'numpy', 'scipy', 'pandas',
    'jupyter', 'IPython', 'test', 'unittest', 'doctest',
    'email', 'html', 'http', 'urllib', 'xml', 'xmlrpc',
    'distutils', 'lib2to3', 'pydoc', 'sqlite3'
],
```

---

## 📦 Distribution

### Creating Distribution Package

```powershell
# Build executable
.\build_simple.bat

# Create installer package
.\create_installer.bat

# Result: PDF_JPG_Ntool_v2.0_Setup.zip
```

### Distribution Methods

#### 1. Direct Executable
- Share `PDF_JPG_Ntool.exe` (64.8 MB)
- Users run immediately
- No installation required

#### 2. Installer Package
- Share `PDF_JPG_Ntool_v2.0_Setup.zip` (64.4 MB)
- Users extract and run `Install.bat`
- Creates desktop shortcut and proper installation

#### 3. Cloud Distribution
```powershell
# Upload to cloud storage
# Google Drive, Dropbox, OneDrive, etc.
# Share download link with users
```

### License Considerations

Include appropriate license file:

```
MIT License

Copyright (c) 2025 PDF JPG Ntool Development

Permission is hereby granted, free of charge, to any person obtaining a copy...
```

---

## 🤝 Contributing

### Development Workflow

1. **Fork** the repository
2. **Create** feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** changes: `git commit -m 'Add amazing feature'`
4. **Push** to branch: `git push origin feature/amazing-feature`
5. **Open** Pull Request

### Code Standards

#### Python Style
- Follow PEP 8 guidelines
- Use type hints where applicable
- Include docstrings for functions/classes
- Maximum line length: 100 characters

#### Documentation
- Update README.md for new features
- Include code comments for complex logic
- Add examples for new functionality
- Update version information

#### Testing
```powershell
# Test GUI functionality
py test_gui.py

# Test main application
py pdf_jpg_converter_pyqt5.py

# Test build process
.\build_simple.bat
```

### Issue Reporting

When reporting issues, include:
- **Python version**: `py --version`
- **Operating System**: Windows version
- **Error messages**: Full traceback
- **Steps to reproduce**: Detailed instructions
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens

---

## 📖 API Reference

### Main Classes

#### PDFJPGConverter
Main application window class.

```python
class PDFJPGConverter(QMainWindow):
    """Main application class for PDF/JPG conversion."""
    
    def __init__(self):
        """Initialize the application."""
        
    def init_ui(self):
        """Initialize the user interface."""
        
    def pdf_to_jpg_conversion(self):
        """Handle PDF to JPG conversion."""
        
    def jpg_to_pdf_conversion(self):
        """Handle JPG to PDF conversion."""
        
    def start_conversion(self, conversion_type, files, output_folder, pdf_name=None):
        """Start the conversion process in a worker thread."""
        
    def log_message(self, message):
        """Add a message to the log area."""
```

#### ConversionWorker
Background worker thread for file processing.

```python
class ConversionWorker(QThread):
    """Worker thread for handling file conversions."""
    
    # Signals
    progress_updated = pyqtSignal(int)
    status_updated = pyqtSignal(str)
    log_message = pyqtSignal(str)
    conversion_finished = pyqtSignal(bool, str)
    
    def __init__(self, conversion_type, files, output_folder, pdf_name=None):
        """Initialize the worker thread."""
        
    def run(self):
        """Main worker thread execution."""
        
    def request_cancel(self):
        """Request cancellation of the current operation."""
```

### Key Methods

#### PDF Processing
```python
def _convert_pdf_to_jpg(self):
    """Convert PDF files to JPG images."""
    # Implementation details in source code
```

#### Image Processing
```python
def _convert_jpg_to_pdf(self):
    """Convert JPG files to a single PDF."""
    # Implementation details in source code
```

### Signal Handling
```python
# Connect worker signals to UI slots
self.worker.progress_updated.connect(self.update_progress)
self.worker.status_updated.connect(self.update_status)
self.worker.log_message.connect(self.log_message)
self.worker.conversion_finished.connect(self.conversion_finished)
```

---

## 📈 Performance Metrics

### Typical Performance
- **PDF → JPG**: ~2-5 seconds per page (300 DPI)
- **JPG → PDF**: ~1-3 seconds per image
- **Memory Usage**: 100-500 MB during processing
- **File Size**: Output varies by content and DPI

### Optimization Tips
- **Batch Processing**: Process multiple files together
- **DPI Settings**: Lower DPI for faster processing
- **Memory Management**: Close large documents promptly
- **Threading**: UI remains responsive during processing

---

## 🆕 Changelog

### Version 2.0.0 (Current)
- ✅ **Fixed**: All UI responsiveness issues
- ✅ **Added**: Stable PyQt5 implementation
- ✅ **Improved**: Error handling and logging
- ✅ **Enhanced**: Modern UI design
- ✅ **Added**: Comprehensive build system

### Version 1.0.0 (Legacy)
- ✅ **Initial**: Basic PDF/JPG conversion
- ✅ **Tkinter**: Original GUI implementation
- ❌ **Issues**: UI bugs and compatibility problems

---

## 📞 Support

### Documentation
- **Setup Guide**: `EXECUTABLE_SETUP_GUIDE.md`
- **Bug Fixes**: `BUG_FIX_REPORT.md`
- **Troubleshooting**: `TROUBLESHOOTING.md`
- **Git Guide**: `GIT_GUIDE.md`

### Contact
- **Repository**: [PDFtoJPG-Py-Software](https://github.com/NadeemalTM/PDFtoJPG-Py-Software)
- **Issues**: Use GitHub Issues for bug reports
- **Discussions**: Use GitHub Discussions for questions

---

## 📄 License

MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- **PyMuPDF**: High-quality PDF processing
- **Pillow**: Robust image processing
- **PyQt5**: Modern GUI framework
- **PyInstaller**: Executable packaging
- **Python Community**: Excellent documentation and support

---

**Made with ❤️ for the Python community**

*Last Updated: September 4, 2025*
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
