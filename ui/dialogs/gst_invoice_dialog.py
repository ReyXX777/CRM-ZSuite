# restaurant_crm/ui/dialogs/gst_invoice_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your GSTCalculator or GSTInvoice model if needed
# from logic.gst_calculator import GSTCalculator
# from models.gst_invoice import GSTInvoice # If you have a GSTInvoice data model

class GstInvoiceDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a GST invoice is successfully generated
    invoice_generated = QtCore.pyqtSignal(dict) # Emits a dictionary of invoice details

    def __init__(self, parent=None):
        """
        Initializes the GstInvoiceDialog.
        Loads the UI from 'gst_invoice_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/gst_invoice_dialog.ui", self)
            self.setWindowTitle("Generate GST Invoice")

            # Initialize your GST calculator or invoice manager here
            # self.gst_calculator = GSTCalculator()
            # self.gst_invoice_model = GSTInvoice()

            self.setup_connections()
            self.init_ui_elements()
            print("GstInvoiceDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading gst_invoice_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you'd want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonGenerate.clicked.connect(self.generate_gst_invoice)
        print("GstInvoiceDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        # Set the doubleSpinBoxAmount to display two decimal places by default
        self.doubleSpinBoxAmount.setDecimals(2)
        # You can also set a prefix like '₹ ' if needed:
        # self.doubleSpinBoxAmount.setPrefix("₹ ")

        # Optional: Add a validator for GSTIN format (e.g., regex for 15 chars alphanumeric)
        # gst_validator = QRegExpValidator(QRegExp("[A-Za-z0-9]{15}"), self.lineEditGSTIN)
        # self.lineEditGSTIN.setValidator(gst_validator)
        pass

    def generate_gst_invoice(self):
        """
        Collects invoice data, validates it, and attempts to generate the GST invoice.
        """
        invoice_number = self.lineEditInvoiceNumber.text().strip()
        customer_gstin = self.lineEditGSTIN.text().strip()
        amount = self.doubleSpinBoxAmount.value() # Gets the float value directly

        # Basic validation
        if not invoice_number:
            QMessageBox.warning(self, "Input Error", "Please enter an Invoice Number.")
            return
        if not customer_gstin:
            QMessageBox.warning(self, "Input Error", "Please enter Customer GSTIN.")
            return
        if len(customer_gstin) != 15: # Basic check for Indian GSTIN length
             QMessageBox.warning(self, "Input Error", "GSTIN should be 15 characters long.")
             return
        if amount <= 0:
            QMessageBox.warning(self, "Input Error", "Amount must be greater than zero.")
            return

        invoice_details = {
            "invoice_number": invoice_number,
            "customer_gstin": customer_gstin,
            "amount": amount,
            "gst_amount": 0.0, # This would be calculated by GSTCalculator
            "total_amount": amount # This would be amount + gst_amount
        }

        # In a real application, you would interact with your GSTCalculator here:
        # try:
        #     # Example: Calculate GST and final total
        #     # calculated_gst_details = self.gst_calculator.calculate_gst(amount, customer_gstin)
        #     # invoice_details["gst_amount"] = calculated_gst_details["gst_amount"]
        #     # invoice_details["total_amount"] = calculated_gst_details["total_amount"]
        #
        #     # Example: Save the invoice using your GSTInvoice model
        #     # self.gst_invoice_model.save_invoice(invoice_details)
        #
        #     QMessageBox.information(self, "Success", f"GST Invoice {invoice_number} generated successfully!")
        #     self.invoice_generated.emit(invoice_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to generate GST invoice: {e}")
        #     print(f"Error generating GST invoice: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        # Simulate GST calculation
        gst_rate = 0.18 # Example 18% GST
        invoice_details["gst_amount"] = round(amount * gst_rate, 2)
        invoice_details["total_amount"] = round(amount + invoice_details["gst_amount"], 2)

        print(f"Attempting to generate GST invoice: {invoice_details}")
        QMessageBox.information(self, "Success",
                                f"GST Invoice {invoice_number} generated (Dummy Save)!\n"
                                f"Total Amount (incl. GST): ₹{invoice_details['total_amount']:.2f}")
        self.invoice_generated.emit(invoice_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = GstInvoiceDialog()
    # Connect a slot to the signal for testing
    dialog.invoice_generated.connect(
        lambda details: print(f"Signal received: GST Invoice Generated: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("GST Invoice Dialog Accepted!")
    else:
        print("GST Invoice Dialog Rejected.")
    sys.exit(app.exec_())