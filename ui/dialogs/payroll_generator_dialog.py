# restaurant_crm/ui/dialogs/payroll_generator_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore, QtGui # Import QtGui
from PyQt5.QtWidgets import QMessageBox

# Import your PayrollEngine or Employee model if needed
# from logic.payroll_engine import PayrollEngine
# from models.employee import Employee # To fetch employee names

class PayrollGeneratorDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when payroll is successfully generated
    payroll_generated = QtCore.pyqtSignal(dict) # Emits a dictionary with payroll details

    def __init__(self, parent=None):
        """
        Initializes the PayrollGeneratorDialog.
        Loads the UI from 'payroll_generator_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/payroll_generator_dialog.ui", self)
            self.setWindowTitle("Generate Employee Payroll")

            # Initialize your payroll engine here
            # self.payroll_engine = PayrollEngine()

            self.setup_connections()
            self.init_ui_elements()
            self.load_employees() # Populate employee dropdown when dialog opens
            print("PayrollGeneratorDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading payroll_generator_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, consider more robust error handling or logging here.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonGenerate.clicked.connect(self.generate_payroll)
        print("PayrollGeneratorDialog connections established.")

    def init_ui_elements(self):
        """
        Configures UI elements, such as setting date format and input validators.
        """
        # Configure QDateEdit to show only month and year
        self.dateEditMonth.setDisplayFormat("MMMM yyyy") # FIX: "MMMM" for full month name
        self.dateEditMonth.setDate(QtCore.QDate.currentDate()) # Set to current month by default
        self.dateEditMonth.setCalendarPopup(True) # Optional: Allow calendar popup for easy month selection

        # Ensure only numbers (and decimals) can be entered for salary
        self.lineEditSalary.setValidator(QtGui.QDoubleValidator(0.0, 99999999.99, 2)) # FIX: QDoubleValidator is in QtGui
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
            {"id": "EMP001", "name": "Alice Johnson", "base_salary": 50000.00},
            {"id": "EMP002", "name": "Bob Williams", "base_salary": 65000.00},
            {"id": "EMP003", "name": "Charlie Brown", "base_salary": 40000.00},
        ]

        if not employees:
            self.comboBoxEmployee.addItem("No Employees Available")
            self.comboBoxEmployee.setEnabled(False) # Disable if no employees
            self.pushButtonGenerate.setEnabled(False)
            return

        for employee in employees:
            # Store employee ID and base salary as UserRole data for easy retrieval
            self.comboBoxEmployee.addItem(employee["name"],
                                          {"id": employee["id"], "base_salary": employee["base_salary"]})

        # Connect a signal to automatically fill salary when employee is selected
        self.comboBoxEmployee.currentIndexChanged.connect(self.fill_salary_from_employee)

        # Trigger initial fill for the first employee
        self.fill_salary_from_employee(0)

        print(f"Loaded {len(employees)} employees into the dropdown.")

    def fill_salary_from_employee(self, index):
        """
        Automatically fills the salary field based on the selected employee's base salary.
        """
        employee_data = self.comboBoxEmployee.itemData(index)
        if employee_data and "base_salary" in employee_data:
            self.lineEditSalary.setText(f"{employee_data['base_salary']:.2f}")
        else:
            self.lineEditSalary.clear() # Clear if no base salary found

    def generate_payroll(self):
        """
        Collects payroll data, validates it, and attempts to generate the payroll.
        """
        selected_employee_name = self.comboBoxEmployee.currentText()
        employee_data = self.comboBoxEmployee.currentData()
        selected_employee_id = employee_data.get("id") if employee_data else None

        payroll_month = self.dateEditMonth.date().month()
        payroll_year = self.dateEditMonth.date().year()
        salary_str = self.lineEditSalary.text().strip()

        # Basic validation
        if not selected_employee_id:
            QMessageBox.warning(self, "Selection Error", "Please select an employee.")
            return
        if not salary_str:
            QMessageBox.warning(self, "Input Error", "Please enter a Salary amount.")
            return
        try:
            salary = float(salary_str)
            if salary <= 0:
                QMessageBox.warning(self, "Input Error", "Salary must be greater than zero.")
                return
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Please enter a valid numeric salary.")
            return

        payroll_details = {
            "employee_id": selected_employee_id,
            "employee_name": selected_employee_name,
            "month": payroll_month,
            "year": payroll_year,
            "gross_salary": salary,
            "deductions": {}, # This would be calculated by PayrollEngine
            "net_salary": salary, # This would be gross - deductions
            "generation_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate)
        }

        # In a real application, you would interact with your PayrollEngine here:
        # try:
        #     # Example: Calculate deductions (PF, ESI, Tax) and net salary
        #     # calculated_payroll = self.payroll_engine.calculate_payroll(payroll_details)
        #     # payroll_details["deductions"] = calculated_payroll["deductions"]
        #     # payroll_details["net_salary"] = calculated_payroll["net_salary"]
        #
        #     # Example: Save the payroll record
        #     # self.payroll_engine.save_payroll(payroll_details)
        #
        #     QMessageBox.information(self, "Success", f"Payroll for {selected_employee_name} ({payroll_month}/{payroll_year}) generated successfully!")
        #     self.payroll_generated.emit(payroll_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to generate payroll: {e}")
        #     print(f"Error generating payroll: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        # Simulate basic deductions for demo
        pf_deduction = round(salary * 0.12, 2) # Example PF 12%
        esi_deduction = round(salary * 0.0075, 2) # Example ESI 0.75%
        total_deductions = pf_deduction + esi_deduction
        net_salary = round(salary - total_deductions, 2)

        payroll_details["deductions"] = {"PF": pf_deduction, "ESI": esi_deduction}
        payroll_details["net_salary"] = net_salary

        print(f"Attempting to generate payroll: {payroll_details}")
        QMessageBox.information(self, "Success",
                                f"Payroll for {selected_employee_name} ({payroll_month}/{payroll_year}) generated (Dummy Save)!\n"
                                f"Net Salary: ₹{net_salary:.2f}")
        self.payroll_generated.emit(payroll_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = PayrollGeneratorDialog()
    # Connect a slot to the signal for testing
    dialog.payroll_generated.connect(
        lambda details: print(f"Signal received: Payroll Generated: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Payroll Generator Dialog Accepted!")
    else:
        print("Payroll Generator Dialog Rejected.")
    sys.exit(app.exec_())