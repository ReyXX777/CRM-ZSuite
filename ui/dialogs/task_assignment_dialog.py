# restaurant_crm/ui/dialogs/task_assignment_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your TaskFlowManager or Employee model if needed
# from logic.task_flow_manager import TaskFlowManager
# from models.employee import Employee # To fetch employee names for assignment

class TaskAssignmentDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a task is successfully assigned
    task_assigned = QtCore.pyqtSignal(dict) # Emits a dictionary with assigned task details

    def __init__(self, parent=None):
        """
        Initializes the TaskAssignmentDialog.
        Loads the UI from 'task_assignment_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/task_assignment_dialog.ui", self)
            self.setWindowTitle("Assign New Task")

            # Initialize your task manager here
            # self.task_manager = TaskFlowManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_employees() # Populate employee dropdown when dialog opens
            print("TaskAssignmentDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading task_assignment_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonAssign.clicked.connect(self.assign_task)
        print("TaskAssignmentDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        self.dateEditDeadline.setDate(QtCore.QDate.currentDate().addDays(7)) # Default deadline to 1 week from now
        self.dateEditDeadline.setCalendarPopup(True) # Enable calendar popup for easy date selection
        self.textEditTask.setPlaceholderText("Enter a clear description of the task...")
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
            {"id": "EMP001", "name": "Chef Emily"},
            {"id": "EMP002", "name": "Server Mark"},
            {"id": "EMP003", "name": "Manager Sarah"},
            {"id": "EMP004", "name": "Cleaner David"}
        ]

        if not employees:
            self.comboBoxEmployee.addItem("No Employees Available")
            self.comboBoxEmployee.setEnabled(False) # Disable if no employees
            self.pushButtonAssign.setEnabled(False)
            return

        for employee in employees:
            self.comboBoxEmployee.addItem(employee["name"], employee["id"]) # Store ID as UserRole data

        print(f"Loaded {len(employees)} employees into the dropdown.")

    def assign_task(self):
        """
        Collects task data, validates it, and attempts to assign the task.
        """
        selected_employee_name = self.comboBoxEmployee.currentText()
        selected_employee_id = self.comboBoxEmployee.currentData() # Retrieve the ID stored earlier

        task_description = self.textEditTask.toPlainText().strip()
        deadline_date = self.dateEditDeadline.date().toString(QtCore.Qt.ISODate) # "YYYY-MM-DD"

        # Basic validation
        if not selected_employee_id:
            QMessageBox.warning(self, "Selection Error", "Please select an employee to assign the task to.")
            return
        if not task_description:
            QMessageBox.warning(self, "Input Error", "Please enter a Task Description.")
            return

        task_details = {
            "assigned_to_id": selected_employee_id,
            "assigned_to_name": selected_employee_name,
            "description": task_description,
            "deadline": deadline_date,
            "assigned_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate),
            "status": "Pending" # Initial status
        }

        # In a real application, you would interact with your TaskFlowManager here:
        # try:
        #     # self.task_manager.assign_new_task(task_details)
        #
        #     QMessageBox.information(self, "Success", f"Task assigned to {selected_employee_name} successfully!")
        #     self.task_assigned.emit(task_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to assign task: {e}")
        #     print(f"Error assigning task: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to assign task: {task_details}")
        QMessageBox.information(self, "Success", f"Task assigned to {selected_employee_name} (Dummy Save)!")
        self.task_assigned.emit(task_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = TaskAssignmentDialog()
    # Connect a slot to the signal for testing
    dialog.task_assigned.connect(
        lambda details: print(f"Signal received: Task Assigned: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Task Assignment Dialog Accepted!")
    else:
        print("Task Assignment Dialog Rejected.")
    sys.exit(app.exec_())