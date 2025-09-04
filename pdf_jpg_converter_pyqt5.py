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
        self.setup_animation()
        self.setup_styling()
        
    def setup_animation(self):
        """Set up button animations."""
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setDuration(150)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        
        # Shadow effect
        self.shadow = QGraphicsDropShadowEffect()
        self.shadow.setBlurRadius(15)
        self.shadow.setColor(QColor(0, 0, 0, 80))
        self.shadow.setOffset(0, 3)
        self.setGraphicsEffect(self.shadow)
        
    def setup_styling(self):
        """Set up modern button styling."""
        color_schemes = {
            "blue": {
                "bg": "#4A90E2",
                "hover": "#357ABD",
                "pressed": "#2E6DA4",
                "shadow": "rgba(74, 144, 226, 0.3)"
            },
            "green": {
                "bg": "#5CB85C",
                "hover": "#4CAE4C",
                "pressed": "#449D44",
                "shadow": "rgba(92, 184, 92, 0.3)"
            },
            "red": {
                "bg": "#D9534F",
                "hover": "#C9302C",
                "pressed": "#AC2925",
                "shadow": "rgba(217, 83, 79, 0.3)"
            },
            "purple": {
                "bg": "#8E44AD",
                "hover": "#7D3C98",
                "pressed": "#6C3483",
                "shadow": "rgba(142, 68, 173, 0.3)"
            },
            "orange": {
                "bg": "#F39C12",
                "hover": "#E67E22",
                "pressed": "#D68910",
                "shadow": "rgba(243, 156, 18, 0.3)"
            },
            "dark": {
                "bg": "#34495E",
                "hover": "#2C3E50",
                "pressed": "#1B2631",
                "shadow": "rgba(52, 73, 94, 0.3)"
            }
        }
        
        scheme = color_schemes.get(self.color_scheme, color_schemes["blue"])
        
        self.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {scheme['bg']}, stop:1 {scheme['hover']});
                color: white;
                border: none;
                border-radius: 12px;
                padding: 15px 25px;
                font-size: 14px;
                font-weight: bold;
                font-family: 'Segoe UI', Arial, sans-serif;
                min-height: 20px;
                transition: all 0.3s ease;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {scheme['hover']}, stop:1 {scheme['pressed']});
                transform: translateY(-2px);
                box-shadow: 0 8px 25px {scheme['shadow']};
            }}
            QPushButton:pressed {{
                background: {scheme['pressed']};
                transform: translateY(0px);
                box-shadow: 0 4px 15px {scheme['shadow']};
            }}
            QPushButton:disabled {{
                background: #BDC3C7;
                color: #7F8C8D;
                box-shadow: none;
            }}
        """)
        
    def enterEvent(self, event):
        """Animation when mouse enters button."""
        self.shadow.setBlurRadius(20)
        self.shadow.setOffset(0, 5)
        super().enterEvent(event)
        
    def leaveEvent(self, event):
        """Animation when mouse leaves button."""
        self.shadow.setBlurRadius(15)
        self.shadow.setOffset(0, 3)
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
                border: 2px solid #E1E8ED;
                border-radius: 8px;
                text-align: center;
                font-weight: bold;
                font-size: 12px;
                color: #2C3E50;
                background-color: #F8F9FA;
                min-height: 25px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4A90E2, stop:0.5 #5DADE2, stop:1 #85C1E9);
                border-radius: 6px;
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
        """Set up window animations."""
        # Fade-in animation for the window
        self.setWindowOpacity(0.0)
        self.fade_in = QPropertyAnimation(self, b"windowOpacity")
        self.fade_in.setDuration(800)
        self.fade_in.setStartValue(0.0)
        self.fade_in.setEndValue(1.0)
        self.fade_in.setEasingCurve(QEasingCurve.OutCubic)
        
    def showEvent(self, event):
        """Override show event to add fade-in animation."""
        super().showEvent(event)
        self.fade_in.start()
        
    def init_ui(self):
        """Initialize the modern user interface."""
        self.setWindowTitle("PDF JPG Ntool v2.0 - Modern Edition")
        self.setGeometry(300, 300, 800, 700)
        self.setMinimumSize(700, 600)
        
        # Set modern window style
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #F8F9FA, stop:1 #E9ECEF);
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(25)
        main_layout.setContentsMargins(40, 40, 40, 40)
        
        # Header section
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 15px;
                padding: 20px;
            }
        """)
        header_layout = QVBoxLayout(header_frame)
        
        # Title with modern font and shadow
        title_label = QLabel("PDF JPG Ntool")
        title_font = QFont("Segoe UI Light", 28, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                background: transparent;
                padding: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
        """)
        
        # Add shadow effect to title
        title_shadow = QGraphicsDropShadowEffect()
        title_shadow.setBlurRadius(10)
        title_shadow.setColor(QColor(0, 0, 0, 60))
        title_shadow.setOffset(2, 2)
        title_label.setGraphicsEffect(title_shadow)
        header_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Professional PDF ↔ JPG Conversion Tool")
        subtitle_font = QFont("Segoe UI", 12)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.9);
                background: transparent;
                padding: 5px;
            }
        """)
        header_layout.addWidget(subtitle_label)
        
        main_layout.addWidget(header_frame)
        
        # Feature highlights
        features_frame = QFrame()
        features_frame.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(0, 0, 0, 0.1);
            }
        """)
        features_layout = QHBoxLayout(features_frame)
        features_layout.setSpacing(20)
        
        features = [
            "🚀 High Quality Conversion",
            "⚡ Batch Processing",
            "🎯 Easy to Use",
            "💎 Professional Results"
        ]
        
        for feature in features:
            feature_label = QLabel(feature)
            feature_label.setFont(QFont("Segoe UI", 10))
            feature_label.setAlignment(Qt.AlignCenter)
            feature_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    color: #2C3E50;
                    background: transparent;
                }
            """)
            features_layout.addWidget(feature_label)
            
        main_layout.addWidget(features_frame)
        
        # Button section with modern cards
        button_section = QFrame()
        button_section.setStyleSheet("""
            QFrame {
                background: transparent;
            }
        """)
        button_layout = QHBoxLayout(button_section)
        button_layout.setSpacing(30)
        
        # PDF to JPG card
        pdf_card = self.create_conversion_card(
            "PDF → JPG",
            "Convert PDF files to\nhigh-quality JPG images",
            "📄➡️🖼️",
            "green",
            self.pdf_to_jpg_conversion
        )
        button_layout.addWidget(pdf_card)
        
        # JPG to PDF card
        jpg_card = self.create_conversion_card(
            "JPG → PDF",
            "Combine multiple images\ninto a single PDF file",
            "🖼️➡️📄",
            "blue",
            self.jpg_to_pdf_conversion
        )
        button_layout.addWidget(jpg_card)
        
        main_layout.addWidget(button_section)
        
        # Progress section
        progress_group = QGroupBox("Conversion Progress")
        progress_group.setFont(QFont("Segoe UI", 11, QFont.Bold))
        progress_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #E1E8ED;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 10px;
                background: rgba(255, 255, 255, 0.8);
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 10px 0 10px;
                color: #2C3E50;
            }
        """)
        progress_layout = QVBoxLayout(progress_group)
        progress_layout.setSpacing(15)
        
        # Modern progress bar
        self.progress_bar = ModernProgressBar()
        progress_layout.addWidget(self.progress_bar)
        
        # Status label with modern styling
        self.status_label = QLabel("Ready to convert files")
        self.status_label.setFont(QFont("Segoe UI", 11))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #2C3E50;
                background: transparent;
                padding: 8px;
                border-radius: 5px;
            }
        """)
        progress_layout.addWidget(self.status_label)
        
        # Cancel button with modern styling
        self.cancel_btn = AnimatedButton("Cancel Operation", "red")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.clicked.connect(self.cancel_operation)
        progress_layout.addWidget(self.cancel_btn)
        
        main_layout.addWidget(progress_group)
        
        # Log section
        log_group = QGroupBox("Activity Log")
        log_group.setFont(QFont("Segoe UI", 11, QFont.Bold))
        log_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #E1E8ED;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 10px;
                background: rgba(255, 255, 255, 0.8);
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 10px 0 10px;
                color: #2C3E50;
            }
        """)
        log_layout = QVBoxLayout(log_group)
        
        # Modern log text area
        self.log_text = QTextEdit()
        self.log_text.setMinimumHeight(150)
        self.log_text.setFont(QFont("Consolas", 9))
        self.log_text.setReadOnly(True)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #FAFBFC, stop:1 #F8F9FA);
                border: 1px solid #E1E8ED;
                border-radius: 8px;
                padding: 12px;
                color: #2C3E50;
                selection-background-color: #4A90E2;
            }
        """)
        log_layout.addWidget(self.log_text)
        
        main_layout.addWidget(log_group)
        
        # Footer with exit button
        footer_layout = QHBoxLayout()
        footer_layout.addStretch()
        
        exit_btn = AnimatedButton("Exit Application", "dark")
        exit_btn.clicked.connect(self.close)
        footer_layout.addWidget(exit_btn)
        footer_layout.addStretch()
        
        main_layout.addLayout(footer_layout)
        
        # Initialize log with welcome message
        self.log_message("🚀 PDF JPG Ntool v2.0 - Modern Edition started")
        self.log_message("✨ Enhanced with beautiful animations and modern UI")
        self.log_message("📖 Ready to convert your files with style!")
        
    def create_conversion_card(self, title, description, icon, color, callback):
        """Create a modern conversion card."""
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.95);
                border-radius: 15px;
                border: 1px solid rgba(0, 0, 0, 0.1);
            }
            QFrame:hover {
                background: rgba(255, 255, 255, 1.0);
                border: 1px solid rgba(74, 144, 226, 0.3);
            }
        """)
        
        # Add shadow effect
        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(20)
        card_shadow.setColor(QColor(0, 0, 0, 30))
        card_shadow.setOffset(0, 5)
        card.setGraphicsEffect(card_shadow)
        
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(15)
        card_layout.setContentsMargins(25, 25, 25, 25)
        
        # Icon
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI Emoji", 32))
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("background: transparent;")
        card_layout.addWidget(icon_label)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: #2C3E50;
                background: transparent;
                padding: 5px;
            }
        """)
        card_layout.addWidget(title_label)
        
        # Description
        desc_label = QLabel(description)
        desc_label.setFont(QFont("Segoe UI", 10))
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("""
            QLabel {
                color: #7F8C8D;
                background: transparent;
                padding: 5px;
                line-height: 1.4;
            }
        """)
        card_layout.addWidget(desc_label)
        
        # Action button
        action_btn = AnimatedButton(f"Start {title}", color)
        action_btn.clicked.connect(callback)
        card_layout.addWidget(action_btn)
        
        return card
        
    def update_progress(self, value):
        """Update the progress bar with smooth animation."""
        # Animate progress bar changes
        self.progress_animation = QPropertyAnimation(self.progress_bar, b"value")
        self.progress_animation.setDuration(300)
        self.progress_animation.setStartValue(self.progress_bar.value())
        self.progress_animation.setEndValue(value)
        self.progress_animation.setEasingCurve(QEasingCurve.OutCubic)
        self.progress_animation.start()
        
        # Change progress bar color based on completion
        if value >= 100:
            self.progress_bar.setStyleSheet("""
                QProgressBar {
                    border: 2px solid #27AE60;
                    border-radius: 8px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 12px;
                    color: #2C3E50;
                    background-color: #F8F9FA;
                    min-height: 25px;
                }
                QProgressBar::chunk {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #27AE60, stop:0.5 #2ECC71, stop:1 #58D68D);
                    border-radius: 6px;
                    margin: 1px;
                }
            """)
        elif value >= 75:
            self.progress_bar.setStyleSheet("""
                QProgressBar {
                    border: 2px solid #F39C12;
                    border-radius: 8px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 12px;
                    color: #2C3E50;
                    background-color: #F8F9FA;
                    min-height: 25px;
                }
                QProgressBar::chunk {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #F39C12, stop:0.5 #F4D03F, stop:1 #F7DC6F);
                    border-radius: 6px;
                    margin: 1px;
                }
            """)
        else:
            # Default blue theme
            self.progress_bar.setStyleSheet("""
                QProgressBar {
                    border: 2px solid #E1E8ED;
                    border-radius: 8px;
                    text-align: center;
                    font-weight: bold;
                    font-size: 12px;
                    color: #2C3E50;
                    background-color: #F8F9FA;
                    min-height: 25px;
                }
                QProgressBar::chunk {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #4A90E2, stop:0.5 #5DADE2, stop:1 #85C1E9);
                    border-radius: 6px;
                    margin: 1px;
                }
            """)
            
    def log_message(self, message):
        """Add a message to the log area with timestamp and styling."""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Color coding for different message types
        if "🚀" in message or "✨" in message:
            color = "#4A90E2"  # Blue for startup
        elif "✅" in message:
            color = "#27AE60"  # Green for success
        elif "❌" in message:
            color = "#E74C3C"  # Red for errors
        elif "⚠️" in message:
            color = "#F39C12"  # Orange for warnings
        elif "📁" in message or "📄" in message or "🖼️" in message:
            color = "#8E44AD"  # Purple for file operations
        else:
            color = "#2C3E50"  # Default dark gray
            
        formatted_message = f'<span style="color: #7F8C8D;">[{timestamp}]</span> <span style="color: {color};">{message}</span>'
        
        self.log_text.append(formatted_message)
        
        # Auto-scroll to bottom with smooth animation
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
        
        # Add a subtle highlight effect for new messages
        self.highlight_new_message()
        
    def highlight_new_message(self):
        """Add a subtle highlight effect for new log messages."""
        original_style = self.log_text.styleSheet()
        
        highlight_style = """
            QTextEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #EBF3FD, stop:1 #F8F9FA);
                border: 1px solid #4A90E2;
                border-radius: 8px;
                padding: 12px;
                color: #2C3E50;
                selection-background-color: #4A90E2;
            }
        """
        
        def reset_style():
            self.log_text.setStyleSheet(original_style)
            
        self.log_text.setStyleSheet(highlight_style)
        QTimer.singleShot(200, reset_style)
        
    def update_status(self, status):
        """Update the status label with animations."""
        self.status_label.setText(status)
        
        # Add status-specific styling
        if "converting" in status.lower() or "processing" in status.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #4A90E2;
                    background: rgba(74, 144, 226, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(74, 144, 226, 0.3);
                }
            """)
        elif "completed" in status.lower() or "success" in status.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #27AE60;
                    background: rgba(39, 174, 96, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(39, 174, 96, 0.3);
                }
            """)
        elif "error" in status.lower() or "failed" in status.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #E74C3C;
                    background: rgba(231, 76, 60, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(231, 76, 60, 0.3);
                }
            """)
        elif "cancel" in status.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #F39C12;
                    background: rgba(243, 156, 18, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(243, 156, 18, 0.3);
                }
            """)
        else:
            # Default ready state
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #2C3E50;
                    background: rgba(44, 62, 80, 0.05);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(44, 62, 80, 0.1);
                }
            """)
            
    def conversion_finished(self, success, message):
        """Handle conversion completion with celebration effects."""
        self.set_buttons_enabled(True)
        
        if success:
            self.update_status("Conversion completed successfully!")
            self.update_progress(100)
            
            # Add celebration effect
            self.celebrate_success()
            
            # Show success message with custom styling
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("🎉 Success!")
            msg_box.setText(message)
            msg_box.setIcon(QMessageBox.Information)
            msg_box.setStyleSheet("""
                QMessageBox {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #F8F9FA, stop:1 #E9ECEF);
                }
                QMessageBox QPushButton {
                    background: #27AE60;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 8px 15px;
                    font-weight: bold;
                    min-width: 80px;
                }
                QMessageBox QPushButton:hover {
                    background: #229954;
                }
            """)
            msg_box.exec_()
        else:
            self.update_status("Conversion failed")
            self.update_progress(0)
            if "cancelled" not in message.lower():
                QMessageBox.critical(self, "❌ Error", message)
                
        # Reset progress bar color
        QTimer.singleShot(3000, self.reset_progress_bar)
        self.worker = None
        
    def celebrate_success(self):
        """Add a celebration animation when conversion is successful."""
        # Create a temporary celebration overlay
        celebration_label = QLabel("🎉 SUCCESS! 🎉", self)
        celebration_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        celebration_label.setAlignment(Qt.AlignCenter)
        celebration_label.setStyleSheet("""
            QLabel {
                background: rgba(39, 174, 96, 0.9);
                color: white;
                border-radius: 10px;
                padding: 20px;
                border: 3px solid #27AE60;
            }
        """)
        
        # Position in center of window
        celebration_label.resize(200, 80)
        celebration_label.move(
            self.width() // 2 - 100,
            self.height() // 2 - 40
        )
        celebration_label.show()
        
        # Fade out after 2 seconds
        fade_out = QPropertyAnimation(celebration_label, b"windowOpacity")
        fade_out.setDuration(2000)
        fade_out.setStartValue(1.0)
        fade_out.setEndValue(0.0)
        fade_out.setEasingCurve(QEasingCurve.OutCubic)
        fade_out.finished.connect(celebration_label.deleteLater)
        fade_out.start()
        
    def reset_progress_bar(self):
        """Reset progress bar to default state."""
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #E1E8ED;
                border-radius: 8px;
                text-align: center;
                font-weight: bold;
                font-size: 12px;
                color: #2C3E50;
                background-color: #F8F9FA;
                min-height: 25px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4A90E2, stop:0.5 #5DADE2, stop:1 #85C1E9);
                border-radius: 6px;
                margin: 1px;
            }
        """)
        
    def set_buttons_enabled(self, enabled):
        """Enable or disable main buttons with animation."""
        # Find all conversion buttons
        for widget in self.findChildren(AnimatedButton):
            if "Start" in widget.text():
                widget.setEnabled(enabled)
                if enabled:
                    # Add a subtle pulse animation when re-enabled
                    self.pulse_button(widget)
        
        self.cancel_btn.setEnabled(not enabled)
        
        # Update status with color coding
        if not enabled:
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #E74C3C;
                    background: rgba(231, 76, 60, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(231, 76, 60, 0.3);
                }
            """)
        else:
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #27AE60;
                    background: rgba(39, 174, 96, 0.1);
                    padding: 8px;
                    border-radius: 5px;
                    border: 1px solid rgba(39, 174, 96, 0.3);
                }
            """)
            
    def pulse_button(self, button):
        """Add a pulse animation to a button."""
        original_style = button.styleSheet()
        
        def reset_style():
            button.setStyleSheet(original_style)
            
        # Create a temporary glow effect
        pulse_style = original_style + """
            QPushButton {
                box-shadow: 0 0 20px rgba(74, 144, 226, 0.6);
            }
        """
        button.setStyleSheet(pulse_style)
        
        # Reset after 500ms
        QTimer.singleShot(500, reset_style)
        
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
