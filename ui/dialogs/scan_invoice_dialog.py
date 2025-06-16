# restaurant_crm/ui/dialogs/scan_invoice_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox, QFileDialog
import os

# Import your OCR engine if needed
# from utils.ocr_engine import OCREngine
# from logic.invoice_processor import InvoiceProcessor # To process extracted data

class ScanInvoiceDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when an invoice is successfully scanned and data is extracted
    invoice_scanned = QtCore.pyqtSignal(dict) # Emits a dictionary of extracted invoice data

    def __init__(self, parent=None):
        """
        Initializes the ScanInvoiceDialog.
        Loads the UI from 'scan_invoice_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/scan_invoice_dialog.ui", self)
            self.setWindowTitle("Scan Invoice for Digitization")

            # Initialize your OCR engine here
            # self.ocr_engine = OCREngine()
            # self.invoice_processor = InvoiceProcessor()

            self.setup_connections()
            self.init_ui_elements()
            print("ScanInvoiceDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading scan_invoice_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonBrowse.clicked.connect(self.browse_for_file)
        self.pushButtonScan.clicked.connect(self.scan_invoice)
        print("ScanInvoiceDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        self.lineEditFilePath.setReadOnly(True) # Make file path read-only
        self.labelStatus.setText("Status: Ready")
        self.pushButtonScan.setEnabled(False) # Disable scan button initially
        pass

    def browse_for_file(self):
        """
        Opens a file dialog to allow the user to select an invoice file.
        """
        options = QFileDialog.Options()
        # Filter for common document and image formats
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Invoice File",
            "", # Default directory (current directory)
            "Image Files (*.png *.jpg *.jpeg *.bmp);;PDF Files (*.pdf);;All Files (*)",
            options=options
        )

        if file_path:
            self.lineEditFilePath.setText(file_path)
            self.pushButtonScan.setEnabled(True) # Enable scan button once a file is selected
            self.labelStatus.setText("Status: File selected. Ready to scan.")
            print(f"Selected file: {file_path}")
        else:
            self.lineEditFilePath.clear()
            self.pushButtonScan.setEnabled(False)
            self.labelStatus.setText("Status: No file selected.")
            print("File selection cancelled.")

    def scan_invoice(self):
        """
        Initiates the invoice scanning process using the selected file.
        This method will integrate with your OCR engine.
        """
        file_path = self.lineEditFilePath.text()

        if not file_path or not os.path.exists(file_path):
            QMessageBox.warning(self, "No File Selected", "Please select a valid invoice file first.")
            return

        self.labelStatus.setText("Status: Scanning in progress...")
        self.pushButtonScan.setEnabled(False) # Disable button during scan
        self.pushButtonBrowse.setEnabled(False) # Disable browse during scan
        print(f"Scanning initiated for: {file_path}")

        # --- Simulate OCR processing (replace with actual OCR integration) ---
        QtCore.QCoreApplication.processEvents() # Update UI immediately
        try:
            # Example: Call your OCR engine
            # raw_text = self.ocr_engine.extract_text(file_path)
            # extracted_data = self.invoice_processor.parse_invoice_data(raw_text)

            # Dummy extracted data for demonstration
            dummy_extracted_data = {
                "invoice_number": "INV-2023-001",
                "vendor_name": "Supplier ABC",
                "total_amount": 1250.75,
                "date": "2023-05-20",
                "items": [
                    {"name": "Rice (5kg)", "qty": 2, "unit_price": 300.00},
                    {"name": "Vegetables", "qty": 1, "unit_price": 250.75}
                ]
            }

            # Simulate a delay for processing
            QtCore.QThread.sleep(2) # In a real app, use threading or async for long operations

            self.labelStatus.setText("Status: Scan complete. Data extracted.")
            QMessageBox.information(self, "Scan Complete", "Invoice scanned and data extracted successfully!")
            self.invoice_scanned.emit(dummy_extracted_data) # Emit the extracted data
            self.accept() # Close the dialog on success

        except Exception as e:
            self.labelStatus.setText("Status: Scan failed!")
            QMessageBox.critical(self, "Scan Error", f"Failed to scan invoice or extract data: {e}")
            print(f"Error during scan: {e}")
        finally:
            self.pushButtonScan.setEnabled(True) # Re-enable buttons
            self.pushButtonBrowse.setEnabled(True)

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = ScanInvoiceDialog()
    # Connect a slot to the signal for testing
    dialog.invoice_scanned.connect(
        lambda data: print(f"Signal received: Invoice Data: {data}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Scan Invoice Dialog Accepted (Invoice Scanned)!")
    else:
        print("Scan Invoice Dialog Rejected (Scan Cancelled).")
    sys.exit(app.exec_())