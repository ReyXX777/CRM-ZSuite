# restaurant_crm/ui/dialogs/loan_record_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore, QtGui
from PyQt5.QtWidgets import QMessageBox
import os # Import os for path manipulation

# Import your LoanManager or Employee model if needed
# from logic.accounts_features.loan_manager import LoanManager
# from models.employee import Employee # To fetch employee names

class LoanRecordDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a loan is successfully recorded
    loan_recorded = QtCore.pyqtSignal(dict) # Emits a dictionary with loan details

    def __init__(self, parent=None):
        """
        Initializes the LoanRecordDialog.
        Loads the UI from 'loan_record_dialog.ui'.
        """
        super().__init__(parent)

        # Construct the path to the UI file relative to this script's directory
        ui_file_path = os.path.join(os.path.dirname(__file__), "loan_record_dialog.ui")

        # Check if the UI file exists
        if not os.path.exists(ui_file_path):
            QMessageBox.critical(self, "UI File Missing",
                                 f"The UI file was not found: {ui_file_path}\n"
                                 "Please ensure 'loan_record_dialog.ui' is in the same directory as this script.")
            print(f"CRITICAL ERROR: UI file not found at {ui_file_path}")
            # Exit initialization if UI file is missing to prevent further errors
            return

        try:
            uic.loadUi(ui_file_path, self)
            self.setWindowTitle("Record Employee Loan")

            # --- DEBUGGING: Verify if pushButtonRecord exists immediately after loading UI ---
            if not hasattr(self, 'pushButtonRecord'):
                raise AttributeError("The UI file 'loan_record_dialog.ui' does not contain a widget named 'pushButtonRecord'. Please check the .ui file.")
            # -----------------------------------------------------------------------------

            # Initialize your loan manager here
            # self.loan_manager = LoanManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_employees() # Populate employee dropdown when dialog opens
            print("LoanRecordDialog UI loaded successfully.")
        except Exception as e:
            # The original error message format suggested it was caught here
            print(f"Error loading {os.path.basename(ui_file_path)}: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # If the UI didn't load properly, self might not have all widgets, prevent further errors
            # self.deleteLater() # Can close the dialog if it failed to load

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        # This line will now only be called if pushButtonRecord is confirmed to exist
        self.pushButtonRecord.clicked.connect(self.record_loan)
        print("LoanRecordDialog connections established.")

    def init_ui_elements(self):
        """
        Configures UI elements, such as setting default dates and input validators.
        """
        self.dateEditLoanDate.setDate(QtCore.QDate.currentDate()) # Default loan date to today
        self.dateEditLoanDate.setCalendarPopup(True)

        # Configure doubleSpinBoxAmount to display two decimal places
        self.doubleSpinBoxAmount.setDecimals(2)
        self.doubleSpinBoxAmount.setMinimum(0.00) # Loan amount cannot be negative
        self.doubleSpinBoxAmount.setMaximum(999999.99)

        # Configure doubleSpinBoxInterest to display two decimal places and percentage
        self.doubleSpinBoxInterest.setDecimals(2)
        self.doubleSpinBoxInterest.setMinimum(0.00)
        self.doubleSpinBoxInterest.setMaximum(100.00)
        self.doubleSpinBoxInterest.setSuffix(" %")

        # Ensure only numbers can be entered for duration
        self.lineEditDuration.setValidator(QtGui.QIntValidator(1, 120)) # Assuming duration in months up to 10 years
        self.lineEditDuration.setPlaceholderText("in months")
        pass

    def load_employees(self):
        """
        Loads employee names into the comboBoxEmployee.
        In a real application, this would fetch data from your database or Employee model.
        """
        # Clear existing items
        self.comboBoxEmployee.clear()

        # Dummy employee data for demonstration
        # Replace this with actual data fetched from your database/EmployeeManager
        employees = [
            {"id": "EMP001", "name": "Alice Johnson"},
            {"id": "EMP002", "name": "Bob Williams"},
            {"id": "EMP003", "name": "Charlie Brown"},
        ]

        if not employees:
            self.comboBoxEmployee.addItem("No Employees Available")
            self.comboBoxEmployee.setEnabled(False) # Disable if no employees
            # Ensure the button is disabled if no employees to select
            if hasattr(self, 'pushButtonRecord'):
                self.pushButtonRecord.setEnabled(False)
            return

        for employee in employees:
            self.comboBoxEmployee.addItem(employee["name"], employee["id"]) # Store ID as UserRole data

        print(f"Loaded {len(employees)} employees into the dropdown.")

    def record_loan(self):
        """
        Collects loan data, validates it, and attempts to record the loan.
        """
        selected_employee_name = self.comboBoxEmployee.currentText()
        selected_employee_id = self.comboBoxEmployee.currentData()

        loan_amount = self.doubleSpinBoxAmount.value()
        loan_date = self.dateEditLoanDate.date().toString(QtCore.Qt.ISODate)
        interest_rate = self.doubleSpinBoxInterest.value()
        duration_str = self.lineEditDuration.text().strip()
        loan_type = self.comboBoxLoanType.currentText()
        reason = self.textEditReason.toPlainText().strip()

        # Basic validation
        if not selected_employee_id:
            QMessageBox.warning(self, "Selection Error", "Please select an employee.")
            return
        if loan_amount <= 0:
            QMessageBox.warning(self, "Input Error", "Loan Amount must be greater than zero.")
            return
        if not duration_str:
            QMessageBox.warning(self, "Input Error", "Please enter Loan Duration.")
            return
        try:
            duration_months = int(duration_str)
            if duration_months <= 0:
                QMessageBox.warning(self, "Input Error", "Loan Duration must be a positive number of months.")
                return
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Please enter a valid numeric duration.")
            return

        loan_details = {
            "employee_id": selected_employee_id,
            "employee_name": selected_employee_name,
            "loan_amount": loan_amount,
            "loan_date": loan_date,
            "interest_rate": interest_rate, # as percentage, e.g., 5.0 for 5%
            "duration_months": duration_months,
            "loan_type": loan_type,
            "reason": reason,
            "status": "Active" # Initial status
        }

        # In a real application, you would interact with your LoanManager here:
        # try:
        #     # self.loan_manager.record_loan(loan_details)
        #
        #     QMessageBox.information(self, "Success", f"Loan of ₹{loan_amount:.2f} for {selected_employee_name} recorded successfully!")
        #     self.loan_recorded.emit(loan_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to record loan: {e}")
        #     print(f"Error recording loan: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to record loan: {loan_details}")
        QMessageBox.information(self, "Success", f"Loan of ₹{loan_amount:.2f} for {selected_employee_name} recorded (Dummy Save)!")
        self.loan_recorded.emit(loan_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = LoanRecordDialog()
    # Connect a slot to the signal for testing
    dialog.loan_recorded.connect(
        lambda details: print(f"Signal received: Loan Recorded: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Loan Record Dialog Accepted!")
    else:
        print("Loan Record Dialog Rejected.")
    sys.exit(app.exec_())