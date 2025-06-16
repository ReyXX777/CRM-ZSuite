# restaurant_crm/ui/dialogs/overdraft_status_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your OverdraftManager or Customer model if needed
# from logic.overdraft_manager import OverdraftManager
# from models.customer import Customer # To fetch customer details

class OverdraftStatusDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when overdraft status is successfully updated
    overdraft_updated = QtCore.pyqtSignal(dict) # Emits a dictionary of updated overdraft details

    def __init__(self, parent=None, customer_id=None):
        """
        Initializes the OverdraftStatusDialog.
        Loads the UI from 'overdraft_status_dialog.ui'.
        Can optionally be initialized with a customer_id to load specific data.
        """
        super().__init__(parent)
        self.customer_id = customer_id # Store customer_id if provided

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/overdraft_status_dialog.ui", self)
            self.setWindowTitle("Manage Overdraft Status")

            # Initialize your overdraft manager here
            # self.overdraft_manager = OverdraftManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_customer_data() # Load data when the dialog opens
            print("OverdraftStatusDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading overdraft_status_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonUpdate.clicked.connect(self.update_overdraft_status)
        print("OverdraftStatusDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        # Configure doubleSpinBoxLimit to display two decimal places
        self.doubleSpinBoxLimit.setDecimals(2)
        # Set a minimum value for the limit, e.g., 0.00
        self.doubleSpinBoxLimit.setMinimum(0.00)

        # Make customer name editable only if no customer_id is provided,
        # otherwise, it might be read-only if passed for an existing customer.
        if self.customer_id:
            self.lineEditCustomer.setReadOnly(True)
        # You could also add a validator to lineEditCustomer if it's meant for inputting customer ID

        pass

    def load_customer_data(self):
        """
        Retrieves existing customer overdraft data and populates the UI fields.
        In a real application, this would fetch data from your OverdraftManager
        or Customer model based on self.customer_id.
        """
        if self.customer_id:
            # Dummy data for demonstration. Replace with actual data retrieval.
            # Example: Fetch data based on self.customer_id
            # customer_overdraft_info = self.overdraft_manager.get_overdraft_info(self.customer_id)

            # For now, use a hardcoded dummy customer
            dummy_customer_data = {
                "name": "Dummy Customer A",
                "overdraft_limit": 5000.00,
                "status": "Active"
            }
            # Simulate a specific customer for demonstration
            if self.customer_id == "CUST001":
                 dummy_customer_data = {
                    "name": "John Doe",
                    "overdraft_limit": 2500.00,
                    "status": "Active"
                }
            elif self.customer_id == "CUST002":
                 dummy_customer_data = {
                    "name": "Jane Smith",
                    "overdraft_limit": 0.00,
                    "status": "Inactive"
                }

            self.lineEditCustomer.setText(dummy_customer_data["name"])
            self.doubleSpinBoxLimit.setValue(dummy_customer_data["overdraft_limit"])
            self.comboBoxStatus.setCurrentText(dummy_customer_data["status"])
            print(f"Loaded overdraft data for customer ID: {self.customer_id}")
        else:
            self.lineEditCustomer.setText("") # Clear if no customer specified
            self.doubleSpinBoxLimit.setValue(0.00)
            self.comboBoxStatus.setCurrentText("Inactive")
            print("No specific customer ID provided. Displaying default values.")

    def update_overdraft_status(self):
        """
        Collects overdraft data, validates it, and attempts to update the status.
        """
        customer_name = self.lineEditCustomer.text().strip()
        overdraft_limit = self.doubleSpinBoxLimit.value()
        status = self.comboBoxStatus.currentText()

        # Basic validation
        if not customer_name:
            QMessageBox.warning(self, "Input Error", "Please enter Customer Name.")
            return
        # No validation for limit or status needed beyond widget's built-in, as they have defaults/ranges.

        # If a customer_id was not passed during init, we might be adding a new one
        # or linking by name. For now, we'll use name for dummy updates.
        overdraft_details = {
            "customer_id": self.customer_id if self.customer_id else customer_name, # Use ID if present, else name
            "customer_name": customer_name,
            "overdraft_limit": overdraft_limit,
            "status": status,
            "last_updated": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate)
        }

        # In a real application, you would interact with your OverdraftManager here:
        # try:
        #     # self.overdraft_manager.update_overdraft(overdraft_details)
        #
        #     QMessageBox.information(self, "Success", f"Overdraft status for {customer_name} updated successfully!")
        #     self.overdraft_updated.emit(overdraft_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to update overdraft status: {e}")
        #     print(f"Error updating overdraft: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to update overdraft status: {overdraft_details}")
        QMessageBox.information(self, "Success", f"Overdraft status for {customer_name} updated (Dummy Save)!")
        self.overdraft_updated.emit(overdraft_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # Example 1: Open dialog for a specific customer ID
    print("\n--- Testing with specific customer ID (CUST001) ---")
    dialog_cust1 = OverdraftStatusDialog(customer_id="CUST001")
    dialog_cust1.overdraft_updated.connect(
        lambda details: print(f"Signal received (CUST001): Overdraft Updated: {details}")
    )
    if dialog_cust1.exec_() == QtWidgets.QDialog.Accepted:
        print("Overdraft Status Dialog (CUST001) Accepted!")
    else:
        print("Overdraft Status Dialog (CUST001) Rejected.")

    # Example 2: Open dialog without a specific customer (for new entry or search)
    print("\n--- Testing without specific customer ID ---")
    dialog_new = OverdraftStatusDialog()
    dialog_new.overdraft_updated.connect(
        lambda details: print(f"Signal received (New): Overdraft Updated: {details}")
    )
    if dialog_new.exec_() == QtWidgets.QDialog.Accepted:
        print("Overdraft Status Dialog (New) Accepted!")
    else:
        print("Overdraft Status Dialog (New) Rejected.")

    sys.exit(app.exec_())