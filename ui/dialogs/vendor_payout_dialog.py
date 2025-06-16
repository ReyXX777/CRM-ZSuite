# restaurant_crm/ui/dialogs/vendor_payout_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your VendorManager or PayoutProcessor if needed
# from logic.inventory_features.vendor_manager import VendorManager
# from logic.accounts_features.payout_processor import PayoutProcessor

class VendorPayoutDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a vendor payout is successfully submitted
    payout_submitted = QtCore.pyqtSignal(dict) # Emits a dictionary with payout details

    def __init__(self, parent=None):
        """
        Initializes the VendorPayoutDialog.
        Loads the UI from 'vendor_payout_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/vendor_payout_dialog.ui", self)
            self.setWindowTitle("Record Vendor Payout")

            # Initialize your vendor manager or payout processor here
            # self.vendor_manager = VendorManager()
            # self.payout_processor = PayoutProcessor()

            self.setup_connections()
            self.init_ui_elements()
            print("VendorPayoutDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading vendor_payout_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, consider more robust error handling or logging here.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonSubmit.clicked.connect(self.submit_payout)
        print("VendorPayoutDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        # Set default due date to today
        self.dateEditDue.setDate(QtCore.QDate.currentDate())
        self.dateEditDue.setCalendarPopup(True) # Ensure calendar popup is enabled

        # Configure doubleSpinBoxAmount to display two decimal places
        self.doubleSpinBoxAmount.setDecimals(2)
        self.doubleSpinBoxAmount.setMinimum(0.00) # Payout cannot be negative
        pass

    def submit_payout(self):
        """
        Collects payout data, validates it, and attempts to submit the payout record.
        """
        vendor_name = self.lineEditVendorName.text().strip()
        amount = self.doubleSpinBoxAmount.value()
        due_date = self.dateEditDue.date().toString(QtCore.Qt.ISODate) # e.g., "YYYY-MM-DD"

        # Basic validation
        if not vendor_name:
            QMessageBox.warning(self, "Input Error", "Please enter Vendor Name.")
            return
        if amount <= 0:
            QMessageBox.warning(self, "Input Error", "Amount must be greater than zero.")
            return

        payout_details = {
            "vendor_name": vendor_name,
            "amount": amount,
            "due_date": due_date,
            "payout_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate), # Date when recorded
            "status": "Pending" # Or "Paid" if processed immediately
        }

        # In a real application, you would interact with your PayoutProcessor here:
        # try:
        #     # self.payout_processor.record_payout(payout_details)
        #
        #     QMessageBox.information(self, "Success", f"Payout for {vendor_name} submitted successfully!")
        #     self.payout_submitted.emit(payout_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to submit payout: {e}")
        #     print(f"Error submitting payout: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to submit payout: {payout_details}")
        QMessageBox.information(self, "Success", f"Payout for {vendor_name} submitted (Dummy Save)!")
        self.payout_submitted.emit(payout_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = VendorPayoutDialog()
    # Connect a slot to the signal for testing
    dialog.payout_submitted.connect(
        lambda details: print(f"Signal received: Payout Submitted: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Vendor Payout Dialog Accepted!")
    else:
        print("Vendor Payout Dialog Rejected.")
    sys.exit(app.exec_())