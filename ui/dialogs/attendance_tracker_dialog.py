# restaurant_crm/ui/dialogs/attendance_tracker_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QTableWidgetItem, QComboBox, QMessageBox

# Import your AttendanceManager if you need to interact with backend logic
# from logic.attendance_manager import AttendanceManager
# from models.employee import Employee # If you have an Employee data model

class AttendanceTrackerDialog(QtWidgets.QDialog):
    # Optional: Signal to notify other parts of the app when attendance is marked
    attendance_marked = QtCore.pyqtSignal(str, dict) # Emits (date_str, attendance_data_dict)

    def __init__(self, parent=None):
        """
        Initializes the AttendanceTrackerDialog.
        Loads the UI from 'attendance_tracker_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog.
        # The path is relative to where main.py is run from (restaurant_crm/).
        try:
            uic.loadUi("ui/dialogs/attendance_tracker_dialog.ui", self)
            self.setWindowTitle("Attendance Tracker")
            # self.attendance_manager = AttendanceManager() # Initialize your manager here
            self.setup_connections()
            self.init_ui_elements()
            self.load_employees_into_table()
            print("AttendanceTrackerDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading attendance_tracker_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a real app, you might want to log this and exit or disable functionality.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonMark.clicked.connect(self.mark_attendance)
        # You might want to connect dateEditSelectDate.dateChanged to refresh the table
        # self.dateEditSelectDate.dateChanged.connect(self.refresh_attendance_for_date)
        print("AttendanceTrackerDialog connections established.")

    def init_ui_elements(self):
        """
        Initializes the QDateEdit and QTableWidget properties.
        """
        # Set QDateEdit to show current date by default
        self.dateEditSelectDate.setDate(QtCore.QDate.currentDate())
        self.dateEditSelectDate.setCalendarPopup(True) # Allow calendar popup for easy date selection

        # Configure the QTableWidget
        self.tableWidgetAttendance.setColumnCount(3)
        self.tableWidgetAttendance.setHorizontalHeaderLabels(["Employee Name", "Employee ID", "Status"])
        self.tableWidgetAttendance.setColumnWidth(0, 150) # Set column widths
        self.tableWidgetAttendance.setColumnWidth(1, 100)
        self.tableWidgetAttendance.setColumnWidth(2, 120)
        # Allow sorting by clicking headers
        self.tableWidgetAttendance.setSortingEnabled(True)
        # Set selection behavior
        self.tableWidgetAttendance.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)

        print("AttendanceTrackerDialog UI elements initialized.")

    def load_employees_into_table(self):
        """
        Loads employee data into the QTableWidget.
        In a real application, this would fetch data from your database
        via the AttendanceManager or Employee model.
        """
        # Clear existing rows
        self.tableWidgetAttendance.setRowCount(0)

        # Dummy employee data for demonstration
        # Replace this with actual data fetched from your database
        employees = [
            {"id": "EMP001", "name": "Alice Johnson"},
            {"id": "EMP002", "name": "Bob Williams"},
            {"id": "EMP003", "name": "Charlie Brown"},
            {"id": "EMP004", "name": "Diana Miller"},
            {"id": "EMP005", "name": "Eve Davis"},
        ]

        self.tableWidgetAttendance.setRowCount(len(employees))

        for row, employee in enumerate(employees):
            # Column 0: Employee Name
            item_name = QTableWidgetItem(employee["name"])
            item_name.setFlags(item_name.flags() & ~QtCore.Qt.ItemIsEditable) # Make non-editable
            self.tableWidgetAttendance.setItem(row, 0, item_name)

            # Column 1: Employee ID
            item_id = QTableWidgetItem(employee["id"])
            item_id.setFlags(item_id.flags() & ~QtCore.Qt.ItemIsEditable) # Make non-editable
            self.tableWidgetAttendance.setItem(row, 1, item_id)

            # Column 2: Status (using QComboBox for selection)
            status_combo = QComboBox(self)
            status_combo.addItem("Present")
            status_combo.addItem("Absent")
            status_combo.addItem("On Leave")
            status_combo.addItem("Holiday")
            # Set default status if known, or based on previous records for the date
            # For new entry, default to Present or N/A
            status_combo.setCurrentText("Present") # Default status
            self.tableWidgetAttendance.setCellWidget(row, 2, status_combo)

        print(f"Loaded {len(employees)} employees into the attendance table.")

    def mark_attendance(self):
        """
        Collects attendance data from the table and processes it.
        """
        selected_date = self.dateEditSelectDate.date().toString(QtCore.Qt.ISODate) # Format as YYYY-MM-DD
        attendance_records = {}

        for row in range(self.tableWidgetAttendance.rowCount()):
            employee_name = self.tableWidgetAttendance.item(row, 0).text()
            employee_id = self.tableWidgetAttendance.item(row, 1).text()
            status_combo = self.tableWidgetAttendance.cellWidget(row, 2)

            if status_combo:
                status = status_combo.currentText()
                attendance_records[employee_id] = {
                    "name": employee_name,
                    "status": status
                    # Add timestamp, marked by, etc., if needed
                }
            else:
                print(f"Warning: No status combobox found for employee {employee_id}")

        if not attendance_records:
            QMessageBox.warning(self, "No Data", "No attendance records to mark.")
            return

        # In a real application, send this data to your AttendanceManager
        # try:
        #     self.attendance_manager.save_attendance(selected_date, attendance_records)
        #     QMessageBox.information(self, "Success", f"Attendance marked for {selected_date}!")
        #     self.attendance_marked.emit(selected_date, attendance_records) # Emit signal
        #     self.accept() # Close the dialog if marking is complete
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to mark attendance: {e}")
        #     print(f"Error marking attendance: {e}")

        # For demonstration:
        print(f"Marking attendance for {selected_date}:")
        for emp_id, data in attendance_records.items():
            print(f"  {data['name']} ({emp_id}): {data['status']}")

        QMessageBox.information(self, "Success", f"Attendance marked for {selected_date} (Dummy Save)!")
        self.attendance_marked.emit(selected_date, attendance_records)
        self.accept() # Close the dialog after marking

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = AttendanceTrackerDialog()
    # Connect a slot to the signal for testing
    dialog.attendance_marked.connect(
        lambda date, records: print(f"Signal received: Attendance for {date}: {records}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Attendance Tracker Dialog Accepted!")
    else:
        print("Attendance Tracker Dialog Rejected.")
    sys.exit(app.exec_())