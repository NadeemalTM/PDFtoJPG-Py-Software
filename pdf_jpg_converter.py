"""
PDF <-> JPG Converter Desktop Application
=========================================

A professional Windows desktop application for converting between PDF and JPG formats.

Required packages (install via pip):
pip install PyMuPDF pillow tkinter

For packaging to .exe:
pip install pyinstaller

Author: Professional Python Developer
Date: September 2025
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
from pathlib import Path
import threading
from typing import List, Optional

# Import required libraries with error handling
try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not found. Install with: pip install PyMuPDF")
    sys.exit(1)

try:
    from PIL import Image
except ImportError:
    print("Pillow not found. Install with: pip install pillow")
    sys.exit(1)


class PDFJPGConverter:
    """Main application class for PDF/JPG conversion."""
    
    def __init__(self):
        """Initialize the application."""
        self.root = tk.Tk()
        self.root.title("PDF ↔ JPG Converter v1.0")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Center the window
        self.center_window()
        
        # Set up the GUI
        self.setup_gui()
        
        # Variables for tracking operations
        self.current_operation = None
        self.cancel_operation = False
        
    def center_window(self):
        """Center the application window on the screen."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def setup_gui(self):
        """Set up the graphical user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="PDF ↔ JPG Converter", 
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, pady=(0, 20))
        
        # Description
        desc_label = ttk.Label(
            main_frame,
            text="Convert PDF files to JPG images or combine JPG images into PDF",
            font=("Arial", 10)
        )
        desc_label.grid(row=1, column=0, pady=(0, 30))
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, pady=(0, 20), sticky=(tk.W, tk.E))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        # PDF to JPG button
        self.pdf_to_jpg_btn = ttk.Button(
            button_frame,
            text="PDF → JPG",
            command=self.pdf_to_jpg_conversion,
            style="Action.TButton"
        )
        self.pdf_to_jpg_btn.grid(row=0, column=0, padx=(0, 10), pady=10, sticky=(tk.W, tk.E))
        
        # JPG to PDF button
        self.jpg_to_pdf_btn = ttk.Button(
            button_frame,
            text="JPG → PDF",
            command=self.jpg_to_pdf_conversion,
            style="Action.TButton"
        )
        self.jpg_to_pdf_btn.grid(row=0, column=1, padx=(10, 0), pady=10, sticky=(tk.W, tk.E))
        
        # Progress frame
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.grid(row=3, column=0, pady=(0, 20), sticky=(tk.W, tk.E), columnspan=2)
        progress_frame.columnconfigure(0, weight=1)
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100,
            style="TProgressbar"
        )
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Status label
        self.status_label = ttk.Label(progress_frame, text="Ready")
        self.status_label.grid(row=1, column=0)
        
        # Cancel button
        self.cancel_btn = ttk.Button(
            progress_frame,
            text="Cancel",
            command=self.cancel_current_operation,
            state="disabled"
        )
        self.cancel_btn.grid(row=2, column=0, pady=(10, 0))
        
        # Log frame
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding="10")
        log_frame.grid(row=4, column=0, pady=(0, 20), sticky=(tk.W, tk.E, tk.N, tk.S))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Log text area with scrollbar
        log_text_frame = ttk.Frame(log_frame)
        log_text_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_text_frame.columnconfigure(0, weight=1)
        log_text_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(
            log_text_frame,
            height=8,
            width=60,
            wrap=tk.WORD,
            state="disabled"
        )
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for log
        log_scrollbar = ttk.Scrollbar(log_text_frame, orient="vertical", command=self.log_text.yview)
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        # Exit button
        exit_btn = ttk.Button(
            main_frame,
            text="Exit",
            command=self.exit_application,
            style="Exit.TButton"
        )
        exit_btn.grid(row=5, column=0, pady=(10, 0))
        
        # Configure button styles
        self.setup_styles()
        
    def setup_styles(self):
        """Configure custom styles for buttons."""
        style = ttk.Style()
        
        # Action button style
        style.configure("Action.TButton", font=("Arial", 11, "bold"))
        
        # Exit button style
        style.configure("Exit.TButton", font=("Arial", 10))
        
    def log_message(self, message: str):
        """Add a message to the log area."""
        self.log_text.config(state="normal")
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state="disabled")
        self.root.update_idletasks()
        
    def update_status(self, status: str):
        """Update the status label."""
        self.status_label.config(text=status)
        self.root.update_idletasks()
        
    def update_progress(self, value: float):
        """Update the progress bar."""
        self.progress_var.set(value)
        self.root.update_idletasks()
        
    def set_buttons_state(self, state: str):
        """Enable or disable all main buttons."""
        self.pdf_to_jpg_btn.config(state=state)
        self.jpg_to_pdf_btn.config(state=state)
        
        # Enable/disable cancel button inversely
        cancel_state = "normal" if state == "disabled" else "disabled"
        self.cancel_btn.config(state=cancel_state)
        
    def cancel_current_operation(self):
        """Cancel the current operation."""
        self.cancel_operation = True
        self.log_message("⚠️ Cancellation requested...")
        self.update_status("Cancelling...")
        
    def select_output_folder(self) -> Optional[str]:
        """Let user select output folder."""
        folder = filedialog.askdirectory(
            title="Select Output Folder",
            initialdir=os.path.expanduser("~")
        )
        return folder if folder else None
        
    def pdf_to_jpg_conversion(self):
        """Handle PDF to JPG conversion."""
        try:
            # Select PDF files
            pdf_files = filedialog.askopenfilenames(
                title="Select PDF Files",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
                initialdir=os.path.expanduser("~")
            )
            
            if not pdf_files:
                return
                
            # Select output folder
            output_folder = self.select_output_folder()
            if not output_folder:
                return
                
            # Start conversion in separate thread
            self.current_operation = "pdf_to_jpg"
            self.cancel_operation = False
            
            thread = threading.Thread(
                target=self._convert_pdf_to_jpg,
                args=(pdf_files, output_folder),
                daemon=True
            )
            thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start PDF to JPG conversion: {str(e)}")
            self.log_message(f"❌ Error: {str(e)}")
            
    def _convert_pdf_to_jpg(self, pdf_files: List[str], output_folder: str):
        """Convert PDF files to JPG images."""
        try:
            self.set_buttons_state("disabled")
            self.update_status("Converting PDF to JPG...")
            self.log_message(f"📁 Starting conversion of {len(pdf_files)} PDF file(s)")
            
            total_files = len(pdf_files)
            
            for file_idx, pdf_path in enumerate(pdf_files):
                if self.cancel_operation:
                    break
                    
                try:
                    self.log_message(f"📄 Processing: {os.path.basename(pdf_path)}")
                    
                    # Open PDF document
                    doc = fitz.open(pdf_path)
                    total_pages = len(doc)
                    
                    # Create subfolder for this PDF
                    pdf_name = Path(pdf_path).stem
                    pdf_output_folder = os.path.join(output_folder, f"{pdf_name}_images")
                    os.makedirs(pdf_output_folder, exist_ok=True)
                    
                    # Convert each page
                    for page_num in range(total_pages):
                        if self.cancel_operation:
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
                        overall_progress = ((file_idx * 100) + ((page_num + 1) / total_pages * 100)) / total_files
                        self.update_progress(overall_progress)
                        
                        self.log_message(f"  ✅ Page {page_num + 1}/{total_pages} saved")
                        
                    doc.close()
                    self.log_message(f"✅ Completed: {pdf_name} ({total_pages} pages)")
                    
                except Exception as e:
                    self.log_message(f"❌ Error processing {os.path.basename(pdf_path)}: {str(e)}")
                    continue
                    
            if self.cancel_operation:
                self.log_message("⚠️ Operation cancelled by user")
                self.update_status("Cancelled")
            else:
                self.log_message("🎉 PDF to JPG conversion completed successfully!")
                self.update_status("Completed")
                messagebox.showinfo("Success", "PDF to JPG conversion completed!")
                
        except Exception as e:
            error_msg = f"Failed to convert PDF to JPG: {str(e)}"
            self.log_message(f"❌ {error_msg}")
            messagebox.showerror("Error", error_msg)
            
        finally:
            self.set_buttons_state("normal")
            self.update_progress(0)
            self.current_operation = None
            
    def jpg_to_pdf_conversion(self):
        """Handle JPG to PDF conversion."""
        try:
            # Select JPG files
            jpg_files = filedialog.askopenfilenames(
                title="Select JPG Files",
                filetypes=[
                    ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                    ("JPG files", "*.jpg *.jpeg"),
                    ("All files", "*.*")
                ],
                initialdir=os.path.expanduser("~")
            )
            
            if not jpg_files:
                return
                
            # Select output folder
            output_folder = self.select_output_folder()
            if not output_folder:
                return
                
            # Get output PDF name
            pdf_name = tk.simpledialog.askstring(
                "PDF Name",
                "Enter name for the output PDF (without .pdf extension):",
                initialvalue="converted_images"
            )
            
            if not pdf_name:
                return
                
            # Start conversion in separate thread
            self.current_operation = "jpg_to_pdf"
            self.cancel_operation = False
            
            thread = threading.Thread(
                target=self._convert_jpg_to_pdf,
                args=(jpg_files, output_folder, pdf_name),
                daemon=True
            )
            thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start JPG to PDF conversion: {str(e)}")
            self.log_message(f"❌ Error: {str(e)}")
            
    def _convert_jpg_to_pdf(self, jpg_files: List[str], output_folder: str, pdf_name: str):
        """Convert JPG files to a single PDF."""
        try:
            self.set_buttons_state("disabled")
            self.update_status("Converting JPG to PDF...")
            self.log_message(f"📁 Starting conversion of {len(jpg_files)} image file(s)")
            
            # Prepare list to store PIL images
            images = []
            total_files = len(jpg_files)
            
            # Load and process images
            for idx, img_path in enumerate(jpg_files):
                if self.cancel_operation:
                    break
                    
                try:
                    self.log_message(f"🖼️ Loading: {os.path.basename(img_path)}")
                    
                    # Open and convert image
                    img = Image.open(img_path)
                    
                    # Convert to RGB if necessary (PNG with transparency, etc.)
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                        
                    images.append(img)
                    
                    # Update progress
                    progress = (idx + 1) / total_files * 100
                    self.update_progress(progress)
                    
                    self.log_message(f"  ✅ Loaded: {os.path.basename(img_path)}")
                    
                except Exception as e:
                    self.log_message(f"❌ Error loading {os.path.basename(img_path)}: {str(e)}")
                    continue
                    
            if self.cancel_operation:
                self.log_message("⚠️ Operation cancelled by user")
                self.update_status("Cancelled")
                return
                
            if not images:
                raise Exception("No valid images were loaded")
                
            # Save as PDF
            output_path = os.path.join(output_folder, f"{pdf_name}.pdf")
            self.log_message(f"💾 Saving PDF: {output_path}")
            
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
                
            self.log_message(f"🎉 JPG to PDF conversion completed successfully!")
            self.log_message(f"📄 Output: {output_path}")
            self.update_status("Completed")
            messagebox.showinfo("Success", f"JPG to PDF conversion completed!\nSaved: {output_path}")
            
        except Exception as e:
            error_msg = f"Failed to convert JPG to PDF: {str(e)}"
            self.log_message(f"❌ {error_msg}")
            messagebox.showerror("Error", error_msg)
            
        finally:
            self.set_buttons_state("normal")
            self.update_progress(0)
            self.current_operation = None
            
    def exit_application(self):
        """Exit the application."""
        if self.current_operation:
            if messagebox.askyesno("Confirm Exit", "An operation is in progress. Are you sure you want to exit?"):
                self.cancel_operation = True
                self.root.quit()
        else:
            self.root.quit()
            
    def run(self):
        """Start the application."""
        self.log_message("🚀 PDF ↔ JPG Converter started")
        self.log_message("📖 Ready to convert files...")
        
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.exit_application)
        
        # Start the GUI event loop
        self.root.mainloop()


# Add missing import for simpledialog
import tkinter.simpledialog


def main():
    """Main entry point for the application."""
    try:
        # Create and run the application
        app = PDFJPGConverter()
        app.run()
        
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        sys.exit(0)
        
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        messagebox.showerror("Fatal Error", f"Application failed to start: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
