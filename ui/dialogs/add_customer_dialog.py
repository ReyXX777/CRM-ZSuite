# restaurant_crm/ui/dialogs/add_customer_dialog.py

from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal

# Import any logic managers or models needed for this dialog
# from logic.crm_manager import CRMManager
# from models.customer import Customer

class AddCustomerDialog(QtWidgets.QDialog):
    customer_added = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        uic.loadUi("ui/dialogs/add_customer_dialog.ui", self)
        self.setWindowTitle("Add New Customer")
        # self.crm_manager = CRMManager() # Initialize manager if needed
        self.setup_connections()
        self.init_ui_elements()

    def setup_connections(self):
        # CORRECTED: Connect the btnSubmit's clicked signal
        self.btnSubmit.clicked.connect(self.accept_data)

        # Removed the problematic line:
        # self.buttonBox.accepted.connect(self.accept_data)

    def init_ui_elements(self):
        pass

    def accept_data(self):
        """
        Handles the 'clicked' signal from the Submit button.
        Extracts data, validates it, and potentially saves it.
        """
        customer_data = self.get_customer_data()

        if self.validate_data(customer_data):
            # Example: Save data using your CRMManager
            # try:
            #     self.crm_manager.add_customer(customer_data)
            #     print(f"Customer added: {customer_data['name']}")
            #     self.customer_added.emit(customer_data) # Emit signal
            #     super().accept() # Close the dialog as accepted
            # except Exception as e:
            #     QtWidgets.QMessageBox.critical(self, "Error", f"Failed to add customer: {e}")
            print(f"Customer data collected: {customer_data}") # For testing
            self.customer_added.emit(customer_data) # Emit signal
            super().accept() # Close the dialog as accepted
        else:
            QtWidgets.QMessageBox.warning(self, "Input Error", "Please fill in all required fields correctly.")

    def get_customer_data(self):
        """Collects data from the UI fields."""
        return {
            "name": self.lineEditName.text(),
            "phone": self.lineEditPhone.text(),
        }

    def validate_data(self, data):
        """Basic validation for required fields."""
        if not data.get("name"):
            return False
        if not data.get("phone"):
            return False
        return True

# Example of how to run this dialog independently for testing (optional)
if __name__ == '__main__':
    import sys
    app = QtWidgets.QApplication([])
    dialog = AddCustomerDialog()
    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Dialog accepted!")
    else:
        print("Dialog rejected.")
    sys.exit(app.exec_())