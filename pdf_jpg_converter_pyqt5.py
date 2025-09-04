"""
PDF <-> JPG Converter Desktop Application (PyQt5 Version)
=========================================================

A professional Windows desktop application for converting between PDF and JPG formats.
This version uses PyQt5 instead of Tkinter for better Windows compatibility.

Required packages (install via pip):
py -m pip install PyMuPDF pillow PyQt5

For packaging to .exe:
py -m pip install pyinstaller

Author: Professional Python Developer
Date: September 2025
"""

import sys
import os
from pathlib import Path
import threading
from typing import List, Optional
import traceback

# Import required libraries with error handling
try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not found. Install with: py -m pip install PyMuPDF")
    sys.exit(1)

try:
    from PIL import Image
except ImportError:
    print("Pillow not found. Install with: py -m pip install pillow")
    sys.exit(1)

try:
    from PyQt5.QtWidgets import (
        QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget,
        QPushButton, QProgressBar, QLabel, QTextEdit, QFileDialog,
        QMessageBox, QGroupBox, QInputDialog, QFrame
    )
    from PyQt5.QtCore import QThread, pyqtSignal, Qt, QTimer
    from PyQt5.QtGui import QFont, QIcon
except ImportError:
    print("PyQt5 not found. Install with: py -m pip install PyQt5")
    sys.exit(1)


class ConversionWorker(QThread):
    """Worker thread for handling file conversions."""
    
    progress_updated = pyqtSignal(int)
    status_updated = pyqtSignal(str)
    log_message = pyqtSignal(str)
    conversion_finished = pyqtSignal(bool, str)  # success, message
    
    def __init__(self, conversion_type, files, output_folder, pdf_name=None):
        super().__init__()
        self.conversion_type = conversion_type
        self.files = files
        self.output_folder = output_folder
        self.pdf_name = pdf_name
        self.cancel_requested = False
        
    def request_cancel(self):
        """Request cancellation of the current operation."""
        self.cancel_requested = True
        
    def run(self):
        """Main worker thread execution."""
        try:
            if self.conversion_type == "pdf_to_jpg":
                self._convert_pdf_to_jpg()
            elif self.conversion_type == "jpg_to_pdf":
                self._convert_jpg_to_pdf()
        except Exception as e:
            self.conversion_finished.emit(False, f"Error: {str(e)}")
            
    def _convert_pdf_to_jpg(self):
        """Convert PDF files to JPG images."""
        try:
            self.status_updated.emit("Converting PDF to JPG...")
            self.log_message.emit(f"📁 Starting conversion of {len(self.files)} PDF file(s)")
            
            total_files = len(self.files)
            
            for file_idx, pdf_path in enumerate(self.files):
                if self.cancel_requested:
                    break
                    
                try:
                    self.log_message.emit(f"📄 Processing: {os.path.basename(pdf_path)}")
                    
                    # Open PDF document
                    doc = fitz.open(pdf_path)
                    total_pages = len(doc)
                    
                    # Create subfolder for this PDF
                    pdf_name = Path(pdf_path).stem
                    pdf_output_folder = os.path.join(self.output_folder, f"{pdf_name}_images")
                    os.makedirs(pdf_output_folder, exist_ok=True)
                    
                    # Convert each page
                    for page_num in range(total_pages):
                        if self.cancel_requested:
                            break
                            
                        page = doc.load_page(page_num)
                        
                        # Render page as image (300 DPI for good quality)
                        mat = fitz.Matrix(300/72, 300/72)  # 300 DPI scaling
                        pix = page.get_pixmap(matrix=mat)
                        
                        # Save as JPG
                        output_path = os.path.join(
                            pdf_output_folder,
                            f"{pdf_name}_page_{page_num + 1:03d}.jpg"
                        )
                        pix.save(output_path)
                        
                        # Update progress
                        overall_progress = int(((file_idx * 100) + ((page_num + 1) / total_pages * 100)) / total_files)
                        self.progress_updated.emit(overall_progress)
                        
                        self.log_message.emit(f"  ✅ Page {page_num + 1}/{total_pages} saved")
                        
                    doc.close()
                    self.log_message.emit(f"✅ Completed: {pdf_name} ({total_pages} pages)")
                    
                except Exception as e:
                    self.log_message.emit(f"❌ Error processing {os.path.basename(pdf_path)}: {str(e)}")
                    continue
                    
            if self.cancel_requested:
                self.log_message.emit("⚠️ Operation cancelled by user")
                self.conversion_finished.emit(False, "Operation cancelled")
            else:
                self.log_message.emit("🎉 PDF to JPG conversion completed successfully!")
                self.conversion_finished.emit(True, "PDF to JPG conversion completed!")
                
        except Exception as e:
            self.conversion_finished.emit(False, f"Failed to convert PDF to JPG: {str(e)}")
            
    def _convert_jpg_to_pdf(self):
        """Convert JPG files to a single PDF."""
        try:
            self.status_updated.emit("Converting JPG to PDF...")
            self.log_message.emit(f"📁 Starting conversion of {len(self.files)} image file(s)")
            
            # Prepare list to store PIL images
            images = []
            total_files = len(self.files)
            
            # Load and process images
            for idx, img_path in enumerate(self.files):
                if self.cancel_requested:
                    break
                    
                try:
                    self.log_message.emit(f"🖼️ Loading: {os.path.basename(img_path)}")
                    
                    # Open and convert image
                    img = Image.open(img_path)
                    
                    # Convert to RGB if necessary (PNG with transparency, etc.)
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                        
                    images.append(img)
                    
                    # Update progress
                    progress = int((idx + 1) / total_files * 100)
                    self.progress_updated.emit(progress)
                    
                    self.log_message.emit(f"  ✅ Loaded: {os.path.basename(img_path)}")
                    
                except Exception as e:
                    self.log_message.emit(f"❌ Error loading {os.path.basename(img_path)}: {str(e)}")
                    continue
                    
            if self.cancel_requested:
                self.conversion_finished.emit(False, "Operation cancelled")
                return
                
            if not images:
                raise Exception("No valid images were loaded")
                
            # Save as PDF
            output_path = os.path.join(self.output_folder, f"{self.pdf_name}.pdf")
            self.log_message.emit(f"💾 Saving PDF: {output_path}")
            
            # Save the first image and append the rest
            if len(images) == 1:
                images[0].save(output_path, "PDF")
            else:
                images[0].save(
                    output_path,
                    "PDF",
                    save_all=True,
                    append_images=images[1:]
                )
                
            self.log_message.emit(f"🎉 JPG to PDF conversion completed successfully!")
            self.log_message.emit(f"📄 Output: {output_path}")
            self.conversion_finished.emit(True, f"JPG to PDF conversion completed!\nSaved: {output_path}")
            
        except Exception as e:
            self.conversion_finished.emit(False, f"Failed to convert JPG to PDF: {str(e)}")


class PDFJPGConverter(QMainWindow):
    """Main application class for PDF/JPG conversion."""
    
    def __init__(self):
        super().__init__()
        self.worker = None
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("PDF ↔ JPG Converter v2.0")
        self.setGeometry(300, 300, 700, 600)
        self.setMinimumSize(600, 500)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # Title
        title_label = QLabel("PDF ↔ JPG Converter")
        title_font = QFont("Arial", 18, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # Description
        desc_label = QLabel("Convert PDF files to JPG images or combine JPG images into PDF")
        desc_font = QFont("Arial", 11)
        desc_label.setFont(desc_font)
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setStyleSheet("color: #666666; margin-bottom: 10px;")
        main_layout.addWidget(desc_label)
        
        # Button layout
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        # PDF to JPG button
        self.pdf_to_jpg_btn = QPushButton("PDF → JPG")
        self.pdf_to_jpg_btn.setMinimumHeight(50)
        self.pdf_to_jpg_btn.setFont(QFont("Arial", 12, QFont.Bold))
        self.pdf_to_jpg_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)
        self.pdf_to_jpg_btn.clicked.connect(self.pdf_to_jpg_conversion)
        button_layout.addWidget(self.pdf_to_jpg_btn)
        
        # JPG to PDF button
        self.jpg_to_pdf_btn = QPushButton("JPG → PDF")
        self.jpg_to_pdf_btn.setMinimumHeight(50)
        self.jpg_to_pdf_btn.setFont(QFont("Arial", 12, QFont.Bold))
        self.jpg_to_pdf_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #1565C0;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)
        self.jpg_to_pdf_btn.clicked.connect(self.jpg_to_pdf_conversion)
        button_layout.addWidget(self.jpg_to_pdf_btn)
        
        main_layout.addLayout(button_layout)
        
        # Progress group
        progress_group = QGroupBox("Progress")
        progress_group.setFont(QFont("Arial", 10, QFont.Bold))
        progress_layout = QVBoxLayout(progress_group)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimumHeight(25)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #cccccc;
                border-radius: 5px;
                text-align: center;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
                border-radius: 3px;
            }
        """)
        progress_layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setFont(QFont("Arial", 10))
        self.status_label.setAlignment(Qt.AlignCenter)
        progress_layout.addWidget(self.status_label)
        
        # Cancel button
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.setMinimumHeight(35)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #d32f2f;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)
        self.cancel_btn.clicked.connect(self.cancel_operation)
        progress_layout.addWidget(self.cancel_btn)
        
        main_layout.addWidget(progress_group)
        
        # Log group
        log_group = QGroupBox("Log")
        log_group.setFont(QFont("Arial", 10, QFont.Bold))
        log_layout = QVBoxLayout(log_group)
        
        # Log text area
        self.log_text = QTextEdit()
        self.log_text.setMinimumHeight(200)
        self.log_text.setFont(QFont("Consolas", 9))
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background-color: #f5f5f5;
                border: 1px solid #cccccc;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        log_layout.addWidget(self.log_text)
        
        main_layout.addWidget(log_group)
        
        # Exit button
        exit_btn = QPushButton("Exit")
        exit_btn.setMinimumHeight(40)
        exit_btn.setFont(QFont("Arial", 11))
        exit_btn.setStyleSheet("""
            QPushButton {
                background-color: #666666;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #555555;
            }
        """)
        exit_btn.clicked.connect(self.close)
        main_layout.addWidget(exit_btn)
        
        # Initialize log
        self.log_message("🚀 PDF ↔ JPG Converter started")
        self.log_message("📖 Ready to convert files...")
        
    def log_message(self, message):
        """Add a message to the log area."""
        self.log_text.append(message)
        # Auto-scroll to bottom
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
    def update_status(self, status):
        """Update the status label."""
        self.status_label.setText(status)
        
    def update_progress(self, value):
        """Update the progress bar."""
        self.progress_bar.setValue(value)
        
    def set_buttons_enabled(self, enabled):
        """Enable or disable main buttons."""
        self.pdf_to_jpg_btn.setEnabled(enabled)
        self.jpg_to_pdf_btn.setEnabled(enabled)
        self.cancel_btn.setEnabled(not enabled)
        
    def pdf_to_jpg_conversion(self):
        """Handle PDF to JPG conversion."""
        try:
            # Select PDF files
            pdf_files, _ = QFileDialog.getOpenFileNames(
                self,
                "Select PDF Files",
                "",
                "PDF files (*.pdf);;All files (*.*)"
            )
            
            if not pdf_files:
                return
                
            # Select output folder
            output_folder = QFileDialog.getExistingDirectory(
                self,
                "Select Output Folder"
            )
            
            if not output_folder:
                return
                
            # Start conversion
            self.start_conversion("pdf_to_jpg", pdf_files, output_folder)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to start PDF to JPG conversion: {str(e)}")
            self.log_message(f"❌ Error: {str(e)}")
            
    def jpg_to_pdf_conversion(self):
        """Handle JPG to PDF conversion."""
        try:
            # Select JPG files
            jpg_files, _ = QFileDialog.getOpenFileNames(
                self,
                "Select Image Files",
                "",
                "Image files (*.jpg *.jpeg *.png *.bmp *.tiff);;JPG files (*.jpg *.jpeg);;All files (*.*)"
            )
            
            if not jpg_files:
                return
                
            # Select output folder
            output_folder = QFileDialog.getExistingDirectory(
                self,
                "Select Output Folder"
            )
            
            if not output_folder:
                return
                
            # Get PDF name
            pdf_name, ok = QInputDialog.getText(
                self,
                "PDF Name",
                "Enter name for the output PDF (without .pdf extension):",
                text="converted_images"
            )
            
            if not ok or not pdf_name:
                return
                
            # Start conversion
            self.start_conversion("jpg_to_pdf", jpg_files, output_folder, pdf_name)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to start JPG to PDF conversion: {str(e)}")
            self.log_message(f"❌ Error: {str(e)}")
            
    def start_conversion(self, conversion_type, files, output_folder, pdf_name=None):
        """Start the conversion process in a worker thread."""
        self.set_buttons_enabled(False)
        self.progress_bar.setValue(0)
        
        # Create and start worker thread
        self.worker = ConversionWorker(conversion_type, files, output_folder, pdf_name)
        self.worker.progress_updated.connect(self.update_progress)
        self.worker.status_updated.connect(self.update_status)
        self.worker.log_message.connect(self.log_message)
        self.worker.conversion_finished.connect(self.conversion_finished)
        self.worker.start()
        
    def cancel_operation(self):
        """Cancel the current operation."""
        if self.worker and self.worker.isRunning():
            self.worker.request_cancel()
            self.log_message("⚠️ Cancellation requested...")
            self.update_status("Cancelling...")
            
    def conversion_finished(self, success, message):
        """Handle conversion completion."""
        self.set_buttons_enabled(True)
        self.progress_bar.setValue(0)
        
        if success:
            self.update_status("Completed")
            QMessageBox.information(self, "Success", message)
        else:
            self.update_status("Failed")
            if "cancelled" not in message.lower():
                QMessageBox.critical(self, "Error", message)
                
        self.worker = None
        
    def closeEvent(self, event):
        """Handle window close event."""
        if self.worker and self.worker.isRunning():
            reply = QMessageBox.question(
                self,
                "Confirm Exit",
                "An operation is in progress. Are you sure you want to exit?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.worker.request_cancel()
                self.worker.wait(3000)  # Wait up to 3 seconds
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()


def main():
    """Main entry point for the application."""
    try:
        app = QApplication(sys.argv)
        app.setApplicationName("PDF JPG Converter")
        app.setApplicationVersion("2.0")
        
        # Set application style
        app.setStyle('Fusion')
        
        # Create and show the main window
        window = PDFJPGConverter()
        window.show()
        
        # Start the application event loop
        sys.exit(app.exec_())
        
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        sys.exit(0)
        
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        print(traceback.format_exc())
        sys.exit(1)


if __name__ == "__main__":
    main()
