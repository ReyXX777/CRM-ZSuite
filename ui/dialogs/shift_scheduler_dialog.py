# restaurant_crm/ui/dialogs/shift_scheduler_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your ShiftManager or Employee model if needed
# from logic.hrms_features.shift_manager import ShiftManager
# from models.employee import Employee # To fetch employee names

class ShiftSchedulerDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a shift is successfully scheduled
    shift_scheduled = QtCore.pyqtSignal(dict) # Emits a dictionary with scheduled shift details

    def __init__(self, parent=None):
        """
        Initializes the ShiftSchedulerDialog.
        Loads the UI from 'shift_scheduler_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/shift_scheduler_dialog.ui", self)
            self.setWindowTitle("Schedule Employee Shifts")

            # Initialize your shift manager here
            # self.shift_manager = ShiftManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_employees() # Populate employee dropdown when dialog opens
            print("ShiftSchedulerDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading shift_scheduler_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, consider more robust error handling or logging here.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonSchedule.clicked.connect(self.schedule_shift)
        print("ShiftSchedulerDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        self.dateEditDate.setDate(QtCore.QDate.currentDate()) # Set default date to today
        self.dateEditDate.setCalendarPopup(True) # Enable calendar popup for date selection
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
            {"id": "EMP004", "name": "Diana Prince"}
        ]

        if not employees:
            self.comboBoxEmployee.addItem("No Employees Available")
            self.comboBoxEmployee.setEnabled(False) # Disable if no employees
            self.pushButtonSchedule.setEnabled(False)
            return

        for employee in employees:
            self.comboBoxEmployee.addItem(employee["name"], employee["id"]) # Store ID as UserRole data

        print(f"Loaded {len(employees)} employees into the dropdown.")

    def schedule_shift(self):
        """
        Collects shift data, validates it, and attempts to schedule the shift.
        """
        selected_date = self.dateEditDate.date().toString(QtCore.Qt.ISODate) # "YYYY-MM-DD"
        selected_employee_name = self.comboBoxEmployee.currentText()
        selected_employee_id = self.comboBoxEmployee.currentData() # Retrieve the ID stored earlier
        selected_shift = self.comboBoxShift.currentText()

        # Basic validation
        if not selected_employee_id:
            QMessageBox.warning(self, "Selection Error", "Please select an employee.")
            return

        shift_details = {
            "date": selected_date,
            "employee_id": selected_employee_id,
            "employee_name": selected_employee_name,
            "shift_type": selected_shift
            # You might add start/end times if shifts aren't fixed Morning/Afternoon/Night
        }

        # In a real application, you would interact with your ShiftManager here:
        # try:
        #     # self.shift_manager.assign_shift(shift_details)
        #
        #     QMessageBox.information(self, "Success", f"Shift for {selected_employee_name} on {selected_date} scheduled as {selected_shift}!")
        #     self.shift_scheduled.emit(shift_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to schedule shift: {e}")
        #     print(f"Error scheduling shift: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to schedule shift: {shift_details}")
        QMessageBox.information(self, "Success", f"Shift for {selected_employee_name} on {selected_date} scheduled as {selected_shift} (Dummy Save)!")
        self.shift_scheduled.emit(shift_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = ShiftSchedulerDialog()
    # Connect a slot to the signal for testing
    dialog.shift_scheduled.connect(
        lambda details: print(f"Signal received: Shift Scheduled: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Shift Scheduler Dialog Accepted!")
    else:
        print("Shift Scheduler Dialog Rejected.")
    sys.exit(app.exec_())