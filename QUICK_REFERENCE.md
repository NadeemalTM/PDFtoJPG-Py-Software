# PDF JPG Ntool - Quick Developer Reference

## ⚡ **INSTANT COMMANDS**

### 🚀 **Setup & Run**
```powershell
# Quick setup
.\setup_windows.bat

# Run application
.\run_app.bat

# Test GUI
py test_gui.py
```

### 🔨 **Build Commands**
```powershell
# Quick build
.\build_simple.bat

# Advanced build
.\build_exe.bat

# Create distribution
.\create_installer.bat

# Manual PyInstaller
py -m PyInstaller pdf_jpg_ntool.spec
```

### 🔧 **Development**
```powershell
# Install dependencies
py -m pip install PyMuPDF pillow PyQt5 pyinstaller

# Clean build
rmdir /s build dist __pycache__

# Test build
py -c "import fitz, PIL, PyQt5; print('All OK!')"
```

---

## 📝 **MODIFICATION CHEAT SHEET**

### 🎨 **UI Changes**
```python
# Title (line ~770)
self.setWindowTitle("Your Custom Title")

# Colors (line ~830)
stop:0 #YOUR_COLOR1, stop:1 #YOUR_COLOR2

# Button colors (line ~890)
background-color: #YOUR_BUTTON_COLOR
```

### ⚙️ **Settings**
```python
# DPI (line ~140)
mat = fitz.Matrix(600/72, 600/72)  # 600 DPI

# Output format
f"{pdf_name}_page_{page_num + 1:03d}.png"  # PNG
```

### 🔌 **Add Features**
```python
# New button
new_btn = QPushButton("🔧 Feature")
new_btn.clicked.connect(self.new_function)
button_layout.addWidget(new_btn)

# New function
def new_function(self):
    self.log_message("🔧 Feature executed!")
```

---

## 📁 **KEY FILES**

| File | Purpose |
|------|---------|
| `pdf_jpg_converter_pyqt5.py` | Main application |
| `pdf_jpg_ntool.spec` | Build configuration |
| `build_simple.bat` | Quick build script |
| `version_info.txt` | Version metadata |
| `README.md` | Full documentation |

---

## 🐛 **TROUBLESHOOTING**

### Common Fixes
```powershell
# PyQt5 issues
py -m pip uninstall PyQt5
py -m pip install PyQt5

# Build issues
rmdir /s build dist __pycache__
.\build_simple.bat

# Python path issues
py --version
# Reinstall Python if needed
```

### Debug Mode
```python
# In pdf_jpg_ntool.spec
debug=True,
console=True,
```

---

## 📊 **VERSION CONTROL**

```powershell
# Git workflow
git add .
git commit -m "Your changes"
git push origin main

# Tag release
git tag v2.1.0
git push origin v2.1.0
```

---

## 🎯 **DISTRIBUTION**

```powershell
# Create package
.\create_installer.bat

# Results:
# PDF_JPG_Ntool.exe (64.8 MB)
# PDF_JPG_Ntool_v2.0_Setup.zip (64.4 MB)
```

---

**Quick Reference - September 4, 2025**
