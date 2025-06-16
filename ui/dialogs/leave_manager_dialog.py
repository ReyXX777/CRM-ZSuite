# restaurant_crm/ui/dialogs/leave_manager_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox
import os # Import os for path manipulation

# Import your LeaveManager or Employee model if needed
# from logic.hrms_features.leave_manager import LeaveManager
# from models.employee import Employee # To fetch employee names

class LeaveManagerDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when leave is successfully applied/managed
    leave_managed = QtCore.pyqtSignal(dict) # Emits a dictionary with leave details

    def __init__(self, parent=None):
        """
        Initializes the LeaveManagerDialog.
        Loads the UI from 'leave_manager_dialog.ui'.
        """
        super().__init__(parent)

        # Construct the path to the UI file relative to this script's directory
        ui_file_path = os.path.join(os.path.dirname(__file__), "leave_manager_dialog.ui")

        # Check if the UI file exists
        if not os.path.exists(ui_file_path):
            QMessageBox.critical(self, "UI File Missing",
                                 f"The UI file was not found: {ui_file_path}\n"
                                 "Please ensure 'leave_manager_dialog.ui' is in the same directory as this script.")
            print(f"CRITICAL ERROR: UI file not found at {ui_file_path}")
            # Exit initialization if UI file is missing to prevent further errors
            return

        try:
            uic.loadUi(ui_file_path, self)
            self.setWindowTitle("Manage Employee Leave")

            # --- DEBUGGING: Verify if pushButtonApply exists immediately after loading UI ---
            if not hasattr(self, 'pushButtonApply'):
                raise AttributeError("The UI file 'leave_manager_dialog.ui' does not contain a widget named 'pushButtonApply'. Please check the .ui file.")
            # -----------------------------------------------------------------------------

            # Initialize your leave manager here
            # self.leave_manager = LeaveManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_employees() # Populate employee dropdown
            print("LeaveManagerDialog UI loaded successfully.")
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
        # This line will now only be called if pushButtonApply is confirmed to exist
        self.pushButtonApply.clicked.connect(self.apply_leave)
        # Assuming you have a 'pushButtonApprove' and 'pushButtonReject' for management features
        # self.pushButtonApprove.clicked.connect(self.approve_leave)
        # self.pushButtonReject.clicked.connect(self.reject_leave)
        print("LeaveManagerDialog connections established.")

    def init_ui_elements(self):
        """
        Configures UI elements, such as setting default dates and calendar properties.
        """
        self.dateEditStartDate.setDate(QtCore.QDate.currentDate())
        self.dateEditEndDate.setDate(QtCore.QDate.currentDate())
        self.dateEditStartDate.setCalendarPopup(True)
        self.dateEditEndDate.setCalendarPopup(True)

        # FIX: Removed the line that accessed the non-existent calendarWidget
        # self.calendarWidget.setSelectionMode(QtWidgets.QCalendarWidget.SingleSelection)

        # You might want to pre-select a leave type, e.g., 'Sick Leave'
        self.comboBoxLeaveType.setCurrentText("Sick Leave")
        # Set default status
        self.comboBoxStatus.setCurrentText("Pending")
        pass

    def load_employees(self):
        """
        Loads employee names into the comboBoxEmployee.
        """
        self.comboBoxEmployee.clear()
        employees = [
            {"id": "EMP001", "name": "Alice Johnson"},
            {"id": "EMP002", "name": "Bob Williams"},
            {"id": "EMP003", "name": "Charlie Brown"},
        ]
        if not employees:
            self.comboBoxEmployee.addItem("No Employees Available")
            self.comboBoxEmployee.setEnabled(False)
            # Ensure the button is disabled if no employees to select
            if hasattr(self, 'pushButtonApply'):
                self.pushButtonApply.setEnabled(False)
            return
        for employee in employees:
            self.comboBoxEmployee.addItem(employee["name"], employee["id"])
        print(f"Loaded {len(employees)} employees for leave management.")

    def apply_leave(self):
        """
        Collects leave application data, validates it, and attempts to apply for leave.
        """
        selected_employee_name = self.comboBoxEmployee.currentText()
        selected_employee_id = self.comboBoxEmployee.currentData()

        leave_type = self.comboBoxLeaveType.currentText()
        start_date = self.dateEditStartDate.date().toString(QtCore.Qt.ISODate)
        end_date = self.dateEditEndDate.date().toString(QtCore.Qt.ISODate)
        reason = self.textEditReason.toPlainText().strip()
        status = self.comboBoxStatus.currentText() # Status as selected by user

        if not selected_employee_id:
            QMessageBox.warning(self, "Selection Error", "Please select an employee.")
            return
        if not reason:
            QMessageBox.warning(self, "Input Error", "Please provide a reason for leave.")
            return
        if self.dateEditStartDate.date() > self.dateEditEndDate.date():
            QMessageBox.warning(self, "Date Error", "Start Date cannot be after End Date.")
            return

        leave_details = {
            "employee_id": selected_employee_id,
            "employee_name": selected_employee_name,
            "leave_type": leave_type,
            "start_date": start_date,
            "end_date": end_date,
            "reason": reason,
            "status": status,
            "application_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate)
        }

        # In a real application, you would interact with your LeaveManager here:
        # try:
        #     # self.leave_manager.apply_leave(leave_details)
        #     QMessageBox.information(self, "Success", f"Leave for {selected_employee_name} applied successfully!")
        #     self.leave_managed.emit(leave_details)
        #     self.accept()
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to apply leave: {e}")
        #     print(f"Error applying leave: {e}")

        # --- For demonstration purposes ---
        print(f"Attempting to apply leave: {leave_details}")
        QMessageBox.information(self, "Success", f"Leave for {selected_employee_name} applied (Dummy Save)!")
        self.leave_managed.emit(leave_details)
        self.accept()

    # Add methods for approve_leave and reject_leave if you add those buttons
    # def approve_leave(self):
    #     QMessageBox.information(self, "Approve", "Leave Approved (Dummy)!")
    # def reject_leave(self, leave_id): # Add leave_id to parameters if needed
    #     QMessageBox.warning(self, "Reject", "Leave Rejected (Dummy)!")


# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    dialog = LeaveManagerDialog()
    dialog.leave_managed.connect(
        lambda details: print(f"Signal received: Leave Managed: {details}")
    )
    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Leave Manager Dialog Accepted!")
    else:
        print("Leave Manager Dialog Rejected.")
    sys.exit(app.exec_())