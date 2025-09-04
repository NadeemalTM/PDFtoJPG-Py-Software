"""
PDF JPG Ntool - Minimal Test Version
=====================================
Testing basic PyQt5 functionality
"""

import sys
import os

# Test PyQt5 import
try:
    from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QLabel
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QFont
    print("✅ PyQt5 imported successfully")
except ImportError as e:
    print(f"❌ PyQt5 import failed: {e}")
    sys.exit(1)

class TestWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF JPG Ntool - Test Window")
        self.setGeometry(300, 300, 400, 300)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Add title
        title = QLabel("PDF JPG Ntool Test")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #2C3E50; padding: 20px;")
        layout.addWidget(title)
        
        # Add status
        status = QLabel("✅ GUI is working correctly!")
        status.setAlignment(Qt.AlignCenter)
        status.setStyleSheet("color: #27AE60; font-size: 14px; padding: 10px;")
        layout.addWidget(status)
        
        # Add test button
        test_btn = QPushButton("Test Button")
        test_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498DB;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px 20px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980B9;
            }
        """)
        test_btn.clicked.connect(self.test_button_clicked)
        layout.addWidget(test_btn)
        
        # Add close button
        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #E74C3C;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px 20px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #C0392B;
            }
        """)
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)
        
    def test_button_clicked(self):
        print("✅ Button clicked - UI is responsive!")

def main():
    try:
        print("🚀 Starting PDF JPG Ntool test...")
        
        app = QApplication(sys.argv)
        app.setStyle('Fusion')
        
        window = TestWindow()
        window.show()
        
        print("✅ GUI window created and displayed")
        print("💡 Close the window to exit")
        
        sys.exit(app.exec_())
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
