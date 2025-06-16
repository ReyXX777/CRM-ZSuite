# restaurant_crm/ui/dialogs/employee_form_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your Employee model or HR-related logic manager if needed
# from models.employee import Employee
# from logic.hrms_features.employee_manager import EmployeeManager # Example path

class EmployeeFormDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when employee data is successfully saved
    employee_saved = QtCore.pyqtSignal(dict) # Emits a dictionary of employee details

    def __init__(self, parent=None):
        """
        Initializes the EmployeeFormDialog.
        Loads the UI from 'employee_form_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/employee_form_dialog.ui", self)
            self.setWindowTitle("Employee Details")

            # Initialize your employee manager here if you're saving directly
            # self.employee_manager = EmployeeManager()

            self.setup_connections()
            self.init_ui_elements()
            print("EmployeeFormDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading employee_form_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging here.

    def setup_connections(self):
        """
        Connects UI elements (like the Save button) to their corresponding methods.
        """
        # Connect the 'Save' button's clicked signal to the save_employee_data method
        self.pushButtonSave.clicked.connect(self.save_employee_data)
        print("EmployeeFormDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        For example, clearing fields or setting input masks.
        """
        # Example: self.lineEditName.clear()
        # Example: self.lineEditContact.setInputMask("0000000000") # For a 10-digit phone number
        pass

    def save_employee_data(self):
        """
        Collects employee data from the form fields, validates it, and attempts to save it.
        """
        name = self.lineEditName.text().strip()
        role = self.lineEditRole.text().strip()
        contact = self.lineEditContact.text().strip()
        email = self.lineEditEmail.text().strip()

        # Basic validation for required fields
        if not name:
            QMessageBox.warning(self, "Input Error", "Employee Name cannot be empty.")
            return
        if not role:
            QMessageBox.warning(self, "Input Error", "Employee Role cannot be empty.")
            return
        if not contact:
            QMessageBox.warning(self, "Input Error", "Employee Contact cannot be empty.")
            return
        # Add more advanced validation (e.g., email format, contact number length)
        if email and "@" not in email:
            QMessageBox.warning(self, "Input Error", "Please enter a valid email address.")
            return

        employee_details = {
            "name": name,
            "role": role,
            "contact": contact,
            "email": email
        }

        # In a real application, you would interact with your backend logic here:
        # For example, using an EmployeeManager to add or update employee records in a database.
        # try:
        #     # self.employee_manager.add_employee(employee_details) # Or update_employee
        #
        #     QMessageBox.information(self, "Success", f"Employee '{name}' saved successfully!")
        #     self.employee_saved.emit(employee_details) # Emit signal to notify other parts of the app
        #     self.accept() # Close the dialog on successful save
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to save employee data: {e}")
        #     print(f"Error saving employee: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to save employee: {employee_details}")
        QMessageBox.information(self, "Success", f"Employee '{name}' saved (Dummy Save)!")
        self.employee_saved.emit(employee_details) # Emit signal even for dummy save
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = EmployeeFormDialog()
    # Connect a slot to the signal for testing
    dialog.employee_saved.connect(
        lambda details: print(f"Signal received: Employee Saved: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Employee Form Dialog Accepted!")
    else:
        print("Employee Form Dialog Rejected.")
    sys.exit(app.exec_())