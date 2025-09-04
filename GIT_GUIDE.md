# Git Repository Contents Guide
# =============================
# PDF JPG Ntool Project

## ✅ Files INCLUDED in Git Repository (Small, Important Files)

### 📄 Source Code
- `pdf_jpg_converter.py` - Main Tkinter application
- `pdf_jpg_converter_pyqt5.py` - Main PyQt5 application (recommended)

### 📚 Documentation
- `README.md` - Main documentation and setup guide
- `TROUBLESHOOTING.md` - Detailed troubleshooting guide
- `icon_instructions.txt` - Guide for adding custom icons

### ⚙️ Configuration & Setup
- `requirements.txt` - Python package dependencies
- `.gitignore` - Git ignore rules (this prevents large files)

### 🚀 Build & Run Scripts
- `setup_windows.bat` - Automated dependency installer
- `run_app.bat` - Application launcher
- `build_pyqt5.bat` - PyQt5 executable builder
- `build_exe_fixed.bat` - Tkinter executable builder
- `build_exe.bat` - Original build script

## ❌ Files EXCLUDED from Git Repository (Large Files)

### 🐍 Python Environment (Large - 100MB+)
- `.venv/` - Virtual environment directory
- `Lib/` - Python libraries directory
- `Scripts/` - Python scripts directory
- `__pycache__/` - Python cache files

### 📦 Build Outputs (Large - 30-50MB each)
- `dist/` - Built executable files
- `build/` - PyInstaller build artifacts
- `*.exe` - Executable files
- `*.spec` - PyInstaller spec files

### 🖼️ Media Files (Can be Large)
- `*.pdf` - PDF test files
- `*.jpg`, `*.png`, etc. - Image test files
- Any user-generated output files

### 🔧 IDE & System Files
- `.vscode/`, `.idea/` - IDE configuration
- `.DS_Store`, `Thumbs.db` - System files
- `*.log` - Log files

## 📊 Repository Size Comparison

### Without .gitignore:
- **~200-500MB** (includes Python environment, built executables, test files)
- Slow cloning and syncing
- Wastes storage space

### With .gitignore:
- **~50-100KB** (only source code and documentation)
- Fast cloning and syncing
- Efficient storage usage

## 🎯 Best Practices

### ✅ DO Include:
- Source code (`.py` files)
- Documentation (`.md`, `.txt` files)
- Build scripts (`.bat` files)
- Configuration files (`requirements.txt`)
- Small essential files

### ❌ DON'T Include:
- Built executables (`.exe` files)
- Python environments (`venv/`, `Lib/`, `Scripts/`)
- Large test files (`.pdf`, `.jpg`)
- IDE configurations
- Cache and temporary files

## 🚀 Workflow

1. **Clone repository** (fast - only small files)
2. **Run setup:** `.\setup_windows.bat` (installs dependencies locally)
3. **Develop:** Modify `.py` files as needed
4. **Test:** `.\run_app.bat`
5. **Commit:** Only source code changes go to git
6. **Build:** `.\build_pyqt5.bat` (creates local `.exe` file)
7. **Distribute:** Share the `.exe` file separately (not via git)

This approach keeps your git repository clean, fast, and focused on the important source code!

## 🚀 PDF JPG Ntool Repository

Your repository now contains only the essential files needed to build and run the PDF JPG Ntool application, keeping it lightweight and efficient for collaboration and distribution.
