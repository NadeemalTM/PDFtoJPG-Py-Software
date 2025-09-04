"""
PDF JPG Ntool - Desktop Application (PyQt5 Version)
==================================================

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
        QMessageBox, QGroupBox, QInputDialog, QFrame, QGraphicsDropShadowEffect,
        QSpacerItem, QSizePolicy
    )
    from PyQt5.QtCore import QThread, pyqtSignal, Qt, QTimer, QPropertyAnimation, QEasingCurve, QRect, pyqtProperty
    from PyQt5.QtGui import QFont, QIcon, QPalette, QColor, QLinearGradient, QPainter, QBrush
except ImportError:
    print("PyQt5 not found. Install with: py -m pip install PyQt5")
    sys.exit(1)


class AnimatedButton(QPushButton):
    """Custom animated button with modern styling and hover effects."""
    
    def __init__(self, text, color_scheme="blue", parent=None):
        super().__init__(text, parent)
        self.color_scheme = color_scheme
        self.is_animated = False
        self.setup_styling()
        self.setup_shadow()
        
    def setup_shadow(self):
        """Set up button shadow effect."""
        try:
            self.shadow = QGraphicsDropShadowEffect()
            self.shadow.setBlurRadius(10)
            self.shadow.setColor(QColor(0, 0, 0, 60))
            self.shadow.setOffset(0, 2)
            self.setGraphicsEffect(self.shadow)
        except:
            pass  # Skip shadow if it causes issues
        
    def setup_styling(self):
        """Set up modern button styling."""
        color_schemes = {
            "blue": {
                "bg": "#4A90E2",
                "hover": "#357ABD",
                "pressed": "#2E6DA4"
            },
            "green": {
                "bg": "#5CB85C",
                "hover": "#4CAE4C",
                "pressed": "#449D44"
            },
            "red": {
                "bg": "#D9534F",
                "hover": "#C9302C",
                "pressed": "#AC2925"
            },
            "dark": {
                "bg": "#34495E",
                "hover": "#2C3E50",
                "pressed": "#1B2631"
            }
        }
        
        scheme = color_schemes.get(self.color_scheme, color_schemes["blue"])
        
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {scheme['bg']};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 13px;
                font-weight: bold;
                font-family: 'Segoe UI', Arial, sans-serif;
                min-height: 16px;
                min-width: 120px;
            }}
            QPushButton:hover {{
                background-color: {scheme['hover']};
            }}
            QPushButton:pressed {{
                background-color: {scheme['pressed']};
            }}
            QPushButton:disabled {{
                background-color: #BDC3C7;
                color: #7F8C8D;
            }}
        """)
        
    def enterEvent(self, event):
        """Enhanced hover effect."""
        if hasattr(self, 'shadow') and self.shadow:
            self.shadow.setBlurRadius(15)
            self.shadow.setOffset(0, 4)
        super().enterEvent(event)
        
    def leaveEvent(self, event):
        """Reset hover effect."""
        if hasattr(self, 'shadow') and self.shadow:
            self.shadow.setBlurRadius(10)
            self.shadow.setOffset(0, 2)
        super().leaveEvent(event)


class ModernProgressBar(QProgressBar):
    """Custom progress bar with modern styling."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_styling()
        
    def setup_styling(self):
        """Set up modern progress bar styling."""
        self.setStyleSheet("""
            QProgressBar {
                border: 1px solid #DDD;
                border-radius: 6px;
                text-align: center;
                font-weight: bold;
                font-size: 11px;
                color: #333;
                background-color: #F5F5F5;
                min-height: 20px;
                max-height: 20px;
            }
            QProgressBar::chunk {
                background-color: #4A90E2;
                border-radius: 5px;
                margin: 1px;
            }
        """)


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
        
class PDFJPGConverter(QMainWindow):
    """Main application class for PDF/JPG conversion with modern UI."""
    
    def __init__(self):
        super().__init__()
        self.worker = None
        self.init_ui()
        self.setup_animations()
        
    def setup_animations(self):
        """Set up window animations safely."""
        try:
            # Simplified fade-in animation
            self.setWindowOpacity(0.8)
            QTimer.singleShot(100, lambda: self.setWindowOpacity(1.0))
        except:
            pass  # Skip animations if they cause issues
        
    def showEvent(self, event):
        """Override show event safely."""
        super().showEvent(event)
        
    def init_ui(self):
        """Initialize the modern user interface."""
        self.setWindowTitle("PDF JPG Ntool v2.0 - Modern Edition")
        self.setGeometry(300, 300, 750, 650)
        self.setMinimumSize(650, 550)
        
        # Simplified window styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F8F9FA;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout with proper spacing
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # Simplified header
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #4A90E2;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        header_frame.setFixedHeight(120)
        header_layout = QVBoxLayout(header_frame)
        
        # Title
        title_label = QLabel("PDF JPG Ntool")
        title_font = QFont("Segoe UI", 24, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: white; background: transparent;")
        header_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Professional PDF ↔ JPG Conversion Tool")
        subtitle_font = QFont("Segoe UI", 11)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setStyleSheet("color: rgba(255, 255, 255, 0.9); background: transparent;")
        header_layout.addWidget(subtitle_label)
        
        main_layout.addWidget(header_frame)
        
        # Button section
        button_frame = QFrame()
        button_frame.setStyleSheet("QFrame { background: transparent; }")
        button_layout = QHBoxLayout(button_frame)
        button_layout.setSpacing(20)
        
        # PDF to JPG button
        self.pdf_btn = AnimatedButton("PDF → JPG", "green")
        self.pdf_btn.clicked.connect(self.pdf_to_jpg_conversion)
        button_layout.addWidget(self.pdf_btn)
        
        # JPG to PDF button  
        self.jpg_btn = AnimatedButton("JPG → PDF", "blue")
        self.jpg_btn.clicked.connect(self.jpg_to_pdf_conversion)
        button_layout.addWidget(self.jpg_btn)
        
        main_layout.addWidget(button_frame)
        
        # Progress section
        progress_group = QGroupBox("Progress")
        progress_group.setFont(QFont("Segoe UI", 10, QFont.Bold))
        progress_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #DDD;
                border-radius: 8px;
                margin-top: 8px;
                padding-top: 8px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 8px 0 8px;
                color: #333;
            }
        """)
        progress_layout = QVBoxLayout(progress_group)
        progress_layout.setSpacing(10)
        
        # Progress bar
        self.progress_bar = ModernProgressBar()
        progress_layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Ready to convert files")
        self.status_label.setFont(QFont("Segoe UI", 10))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #333;
                background-color: #F8F9FA;
                padding: 8px;
                border-radius: 4px;
                border: 1px solid #E1E1E1;
            }
        """)
        progress_layout.addWidget(self.status_label)
        
        # Cancel button
        self.cancel_btn = AnimatedButton("Cancel", "red")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.clicked.connect(self.cancel_operation)
        progress_layout.addWidget(self.cancel_btn)
        
        main_layout.addWidget(progress_group)
        
        # Log section
        log_group = QGroupBox("Activity Log")
        log_group.setFont(QFont("Segoe UI", 10, QFont.Bold))
        log_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #DDD;
                border-radius: 8px;
                margin-top: 8px;
                padding-top: 8px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 8px 0 8px;
                color: #333;
            }
        """)
        log_layout = QVBoxLayout(log_group)
        
        # Log text area
        self.log_text = QTextEdit()
        self.log_text.setMinimumHeight(120)
        self.log_text.setMaximumHeight(150)
        self.log_text.setFont(QFont("Consolas", 9))
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background-color: #FAFAFA;
                border: 1px solid #DDD;
                border-radius: 6px;
                padding: 8px;
                color: #333;
            }
        """)
        log_layout.addWidget(self.log_text)
        
        main_layout.addWidget(log_group)
        
        # Exit button
        exit_btn = AnimatedButton("Exit Application", "dark")
        exit_btn.clicked.connect(self.close)
        main_layout.addWidget(exit_btn)
        
        # Initialize log
        self.log_message("🚀 PDF JPG Ntool v2.0 - Modern Edition started")
        self.log_message("📖 Ready to convert your files!")
        
    def create_conversion_card(self, title, description, icon, color, callback):
        """Simplified conversion card creation."""
        # This method is no longer used in the simplified UI
        pass
        
    def update_progress(self, value):
        """Update the progress bar smoothly."""
        try:
            self.progress_bar.setValue(value)
            
            # Simple color change based on progress
            if value >= 100:
                self.progress_bar.setStyleSheet("""
                    QProgressBar {
                        border: 1px solid #27AE60;
                        border-radius: 6px;
                        text-align: center;
                        font-weight: bold;
                        font-size: 11px;
                        color: #333;
                        background-color: #F5F5F5;
                        min-height: 20px;
                        max-height: 20px;
                    }
                    QProgressBar::chunk {
                        background-color: #27AE60;
                        border-radius: 5px;
                        margin: 1px;
                    }
                """)
            else:
                self.progress_bar.setStyleSheet("""
                    QProgressBar {
                        border: 1px solid #DDD;
                        border-radius: 6px;
                        text-align: center;
                        font-weight: bold;
                        font-size: 11px;
                        color: #333;
                        background-color: #F5F5F5;
                        min-height: 20px;
                        max-height: 20px;
                    }
                    QProgressBar::chunk {
                        background-color: #4A90E2;
                        border-radius: 5px;
                        margin: 1px;
                    }
                """)
        except:
            pass  # Ignore progress update errors
            
    def log_message(self, message):
        """Add a message to the log area with simple formatting."""
        try:
            from datetime import datetime
            timestamp = datetime.now().strftime("%H:%M:%S")
            formatted_message = f"[{timestamp}] {message}"
            self.log_text.append(formatted_message)
            
            # Auto-scroll to bottom
            scrollbar = self.log_text.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())
        except:
            pass  # Ignore log errors
        
    def update_status(self, status):
        """Update the status label simply."""
        try:
            self.status_label.setText(status)
            
            # Simple color coding
            if "convert" in status.lower() or "process" in status.lower():
                self.status_label.setStyleSheet("""
                    QLabel {
                        color: #4A90E2;
                        background-color: #EBF3FD;
                        padding: 8px;
                        border-radius: 4px;
                        border: 1px solid #4A90E2;
                    }
                """)
            elif "completed" in status.lower() or "success" in status.lower():
                self.status_label.setStyleSheet("""
                    QLabel {
                        color: #27AE60;
                        background-color: #E8F5E8;
                        padding: 8px;
                        border-radius: 4px;
                        border: 1px solid #27AE60;
                    }
                """)
            elif "error" in status.lower() or "failed" in status.lower():
                self.status_label.setStyleSheet("""
                    QLabel {
                        color: #E74C3C;
                        background-color: #FDEAEA;
                        padding: 8px;
                        border-radius: 4px;
                        border: 1px solid #E74C3C;
                    }
                """)
            else:
                self.status_label.setStyleSheet("""
                    QLabel {
                        color: #333;
                        background-color: #F8F9FA;
                        padding: 8px;
                        border-radius: 4px;
                        border: 1px solid #E1E1E1;
                    }
                """)
        except:
            pass  # Ignore status update errors
            
    def conversion_finished(self, success, message):
        """Handle conversion completion simply."""
        try:
            self.set_buttons_enabled(True)
            
            if success:
                self.update_status("Conversion completed successfully!")
                self.update_progress(100)
                QMessageBox.information(self, "Success", message)
            else:
                self.update_status("Conversion failed")
                self.update_progress(0)
                if "cancelled" not in message.lower():
                    QMessageBox.critical(self, "Error", message)
                    
            # Reset progress bar after 3 seconds
            QTimer.singleShot(3000, self.reset_progress_bar)
            self.worker = None
        except:
            pass  # Ignore completion errors
            
    def reset_progress_bar(self):
        """Reset progress bar to default state."""
        try:
            self.progress_bar.setValue(0)
            self.progress_bar.setStyleSheet("""
                QProgressBar {
                    border: 1px solid #DDD;
                    border-radius: 6px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 11px;
                    color: #333;
                    background-color: #F5F5F5;
                    min-height: 20px;
                    max-height: 20px;
                }
                QProgressBar::chunk {
                    background-color: #4A90E2;
                    border-radius: 5px;
                    margin: 1px;
                }
            """)
            self.update_status("Ready to convert files")
        except:
            pass
        
    def set_buttons_enabled(self, enabled):
        """Enable or disable main buttons safely."""
        try:
            self.pdf_btn.setEnabled(enabled)
            self.jpg_btn.setEnabled(enabled)
            self.cancel_btn.setEnabled(not enabled)
        except:
            pass  # Ignore errors if buttons don't exist yet
        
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
        app.setApplicationName("PDF JPG Ntool")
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
