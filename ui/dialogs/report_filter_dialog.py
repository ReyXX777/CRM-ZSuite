# restaurant_crm/ui/dialogs/report_filter_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

class ReportFilterDialog(QtWidgets.QDialog):
    # Signal to emit the selected filter parameters when "Apply Filters" is clicked
    filters_applied = QtCore.pyqtSignal(dict) 

    def __init__(self, parent=None):
        """
        Initializes the ReportFilterDialog.
        Loads the UI from 'report_filter_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/report_filter_dialog.ui", self)
            self.setWindowTitle("Filter Reports")

            self.setup_connections()
            self.init_ui_elements()
            print("ReportFilterDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading report_filter_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # Consider more robust error logging in a production application.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonApply.clicked.connect(self.apply_filters)
        print("ReportFilterDialog connections established.")

    def init_ui_elements(self):
        """
        Configures initial states for UI elements.
        Sets default date range and ensures calendar popups.
        """
        # Set default dates to a reasonable range, e.g., last 30 days
        self.dateEditTo.setDate(QtCore.QDate.currentDate())
        self.dateEditFrom.setDate(QtCore.QDate.currentDate().addDays(-30))
        
        # Ensure calendar popups are enabled (they are by default in your UI, but good to check)
        self.dateEditFrom.setCalendarPopup(True)
        self.dateEditTo.setCalendarPopup(True)
        
        # You could also programmatically add items to combo boxes if they were dynamic
        # For example, loading departments from a database.
        
        print("ReportFilterDialog UI elements initialized.")

    def apply_filters(self):
        """
        Collects filter parameters, validates them, and emits the filters_applied signal.
        """
        from_date = self.dateEditFrom.date()
        to_date = self.dateEditTo.date()
        report_type = self.comboBoxReportType.currentText()
        department = self.comboBoxDepartment.currentText()

        # Basic validation: Ensure 'From Date' is not after 'To Date'
        if from_date > to_date:
            QMessageBox.warning(self, "Date Error", "'From Date' cannot be after 'To Date'. Please adjust the dates.")
            return

        filter_parameters = {
            "from_date": from_date.toString(QtCore.Qt.ISODate),  # e.g., "YYYY-MM-DD"
            "to_date": to_date.toString(QtCore.Qt.ISODate),      # e.g., "YYYY-MM-DD"
            "report_type": report_type,
            "department": department
        }

        print(f"Applying filters: {filter_parameters}")
        
        # Emit the signal with the collected filter parameters
        self.filters_applied.emit(filter_parameters)
        
        # Close the dialog after applying filters
        self.accept()

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = ReportFilterDialog()
    
    # Connect a slot to the signal for testing purposes
    dialog.filters_applied.connect(
        lambda filters: print(f"Signal received: Filters Applied: {filters}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Report Filter Dialog Accepted (Filters Applied)!")
    else:
        print("Report Filter Dialog Rejected (No Filters Applied).")
    sys.exit(app.exec_())