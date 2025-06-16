import sys
import os


from PyQt5 import QtCore
from PyQt5.QtGui import QIcon


from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox  # Explicitly import QMessageBox for critical messages

from utils.logger import setup_logger
from utils.config import load_config
from database.db_manager import initialize_database

# Set up logging
logger = setup_logger()


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # Construct the path to the main_window.ui file
        ui_file_path = os.path.join(os.path.dirname(__file__), "ui", "main_window.ui")

        # Load main UI from the .ui file
        try:
            if not os.path.exists(ui_file_path):
                logger.critical(f"main_window.ui not found at: {ui_file_path}")
                raise FileNotFoundError(f"UI file not found: {ui_file_path}")
            uic.loadUi(ui_file_path, self)
            logger.info("main_window.ui loaded successfully.")
        except Exception as e:
            logger.critical(f"Error loading main_window.ui: {e}")
            QMessageBox.critical(
                self, "UI Load Error",
                f"Could not load main application UI: {e}\n"
                "Please ensure 'main_window.ui' is in the 'ui' subdirectory."
            )
            sys.exit(1)
        self.setWindowTitle("SGLang Desktop Playground")
        self.setWindowIcon(QIcon("assets/icons/app_icon.jpg"))    
        self.snake_title_base = "Restaurant CRM System"
        self.snake_index = 0
        self.snake_timer = QtCore.QTimer(self)
        self.snake_timer.timeout.connect(self.animate_snake_title)
        self.snake_timer.start(150)  # update every 150ms
    

        self.setup_connections()

    def setup_connections(self):
        """Connects UI signals (button clicks) to their respective slots (methods)."""
        self.connect_button("btnOpenCustomerDialog", self.open_add_customer_dialog)
        self.connect_button("btnOpenInventoryDialog", self.open_inventory_update_dialog)
        self.connect_button("btnOpenBillingDialog", self.open_bill_payment_dialog)
        self.connect_button("btnOpenReportsDialog", self.open_report_filter_dialog)

        self.connect_button("btnManageEmployees", self.open_employee_form_dialog)
        self.connect_button("btnTrackAttendance", self.open_attendance_tracker_dialog)
        self.connect_button("btnGeneratePayroll", self.open_payroll_generator_dialog)
        self.connect_button("btnScheduleShifts", self.open_shift_scheduler_dialog)
        self.connect_button("btnManageLeave", self.open_leave_manager_dialog)
        self.connect_button("btnRecordLoans", self.open_loan_record_dialog)

        self.connect_button("btnSettings", self.open_settings_dialog)

    def connect_button(self, button_name, handler_function):
        """Helper to connect buttons and log warnings if not found."""
        try:
            button = getattr(self, button_name)
            button.clicked.connect(handler_function)
            logger.debug(f"Connected {button_name} to {handler_function.__name__}")
        except AttributeError:
            logger.warning(f"Button '{button_name}' not found in the UI. Check .ui file consistency.")
        except Exception as e:
            logger.error(f"Error connecting {button_name}: {e}")

    # --- CRM Dialog Openers ---
    def open_add_customer_dialog(self):
        from ui.dialogs.add_customer_dialog import AddCustomerDialog
        dialog = AddCustomerDialog(self)
        dialog.exec_()
        logger.info("Opened Add Customer Dialog.")

    def open_inventory_update_dialog(self):
        from ui.dialogs.inventory_update_dialog import InventoryUpdateDialog
        dialog = InventoryUpdateDialog(self)
        dialog.exec_()
        logger.info("Opened Inventory Update Dialog.")

    def open_bill_payment_dialog(self):
        from ui.dialogs.bill_payment_dialog import BillPaymentDialog
        dialog = BillPaymentDialog(self)
        dialog.exec_()
        logger.info("Opened Bill Payment Dialog.")

    def open_report_filter_dialog(self):
        from ui.dialogs.report_filter_dialog import ReportFilterDialog
        dialog = ReportFilterDialog(self)
        dialog.exec_()
        logger.info("Opened Report Filter Dialog.")

    # --- HRMS Dialog Openers ---
    def open_employee_form_dialog(self):
        from ui.dialogs.employee_form_dialog import EmployeeFormDialog
        dialog = EmployeeFormDialog(self)
        dialog.exec_()
        logger.info("Opened Employee Form Dialog.")

    def open_attendance_tracker_dialog(self):
        from ui.dialogs.attendance_tracker_dialog import AttendanceTrackerDialog
        dialog = AttendanceTrackerDialog(self)
        dialog.exec_()
        logger.info("Opened Attendance Tracker Dialog.")

    def open_payroll_generator_dialog(self):
        from ui.dialogs.payroll_generator_dialog import PayrollGeneratorDialog
        dialog = PayrollGeneratorDialog(self)
        dialog.exec_()
        logger.info("Opened Payroll Generator Dialog.")

    def open_shift_scheduler_dialog(self):
        from ui.dialogs.shift_scheduler_dialog import ShiftSchedulerDialog
        dialog = ShiftSchedulerDialog(self)
        dialog.exec_()
        logger.info("Opened Shift Scheduler Dialog.")

    def open_leave_manager_dialog(self):
        from ui.dialogs.leave_manager_dialog import LeaveManagerDialog
        dialog = LeaveManagerDialog(self)
        dialog.exec_()
        logger.info("Opened Leave Manager Dialog.")

    def open_loan_record_dialog(self):
        from ui.dialogs.loan_record_dialog import LoanRecordDialog
        dialog = LoanRecordDialog(self)
        dialog.exec_()
        logger.info("Opened Loan Record Dialog.")

    # --- General Dialog Openers ---
    def open_settings_dialog(self):
        from ui.dialogs.settings_dialog import SettingsDialog
        dialog = SettingsDialog(self)
        dialog.exec_()
        logger.info("Opened Settings Dialog.")
    def animate_snake_title(self):
        snake_head = "🐍"
        snake_body = ["🟩", "🟨", "⬛"]
        snake_length = 60  # smaller to avoid overflow

        base = self.snake_title_base
        padding = " " * 10
        full_space = list(padding + base + padding)
        pos = self.snake_index % len(full_space)

        full_space[pos] = snake_head

        for i in range(1, snake_length):
            trail_pos = pos - i
            if 0 <= trail_pos < len(full_space):
                full_space[trail_pos] = snake_body[i % len(snake_body)]

        animated = "".join(full_space)
        self.setWindowTitle(animated.strip())
        self.snake_index += 1
    


# --- Main Application Logic ---
def main():
    app = QtWidgets.QApplication(sys.argv)

    try:
        config = load_config()
        logger.info("Configuration loaded.")
    except Exception as e:
        logger.critical(f"Failed to load configuration: {e}")
        QMessageBox.critical(
            None, "Configuration Error",
            f"Failed to load application configuration: {e}\n"
            "Please check 'utils/config.py' and its configuration files."
        )
        sys.exit(1)

    try:
        initialize_database()
        logger.info("Database initialized successfully.")
    except Exception as e:
        logger.critical(f"Failed to initialize database: {e}")
        QMessageBox.critical(
            None, "Database Error",
            f"Failed to initialize database: {e}\n"
            "Please check your database connection and 'database/db_manager.py'."
        )
        sys.exit(1)

    window = MainWindow()
    window.show()
    logger.info("Restaurant CRM application started.")

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
