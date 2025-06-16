# restaurant_crm/ui/dialogs/financial_overview_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox, QFileDialog

# Import your FinanceTracker or ReportGenerator logic if needed
# from logic.finance_tracker import FinanceTracker
# from logic.report_generator import ReportGenerator
# from utils.export_tools import ExportTools # For handling report exports

class FinancialOverviewDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        """
        Initializes the FinancialOverviewDialog.
        Loads the UI from 'financial_overview_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/financial_overview_dialog.ui", self)
            self.setWindowTitle("Financial Overview")

            # Initialize your finance tracker or report generator here
            # self.finance_tracker = FinanceTracker()
            # self.report_generator = ReportGenerator()

            self.setup_connections()
            self.init_ui_elements()
            self.load_financial_data() # Load data when the dialog opens
            print("FinancialOverviewDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading financial_overview_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling here.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonExport.clicked.connect(self.export_financial_report)
        print("FinancialOverviewDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        Configures LCD Number displays for currency.
        """
        # Configure LCD Numbers to display as many digits as needed for currency
        self.lcdRevenue.setDigitCount(10) # Adjust as needed (e.g., 8 for smaller numbers, 10-12 for larger)
        self.lcdExpenses.setDigitCount(10)
        # self.lcdRevenue.setSegmentStyle(QtWidgets.QLCDNumber.Filled) # Optional: visual style
        # self.lcdExpenses.setSegmentStyle(QtWidgets.QLCDNumber.Filled)
        self.textEditSummary.setReadOnly(True) # Make summary read-only
        pass

    def load_financial_data(self):
        """
        Retrieves financial data and populates the UI elements.
        In a real application, this would fetch data from your FinanceTracker.
        """
        # Dummy data for demonstration. Replace with actual data retrieval.
        total_revenue = 1234567.89
        total_expenses = 789012.34
        financial_summary = (
            "This summary provides an overview of the restaurant's financial performance.\n"
            "It includes total revenue from all sales channels and total operational expenses.\n\n"
            "Further details can be found in the exported report.\n"
            f"Net Profit: {total_revenue - total_expenses:.2f}"
        )

        # try:
        #     # Example: Fetch data from your FinanceTracker
        #     # financial_data = self.finance_tracker.get_current_financial_summary()
        #     # total_revenue = financial_data.get("total_revenue", 0.0)
        #     # total_expenses = financial_data.get("total_expenses", 0.0)
        #     # financial_summary = financial_data.get("summary_text", "No summary available.")
        # except Exception as e:
        #     print(f"Error fetching financial data: {e}")
        #     financial_summary = "Failed to load financial data."
        #     total_revenue = 0.0
        #     total_expenses = 0.0

        self.lcdRevenue.display(total_revenue)
        self.lcdExpenses.display(total_expenses)
        self.textEditSummary.setText(financial_summary)

        print("Financial data loaded into UI.")

    def export_financial_report(self):
        """
        Handles the export button click, prompting the user for a save location
        and generating a report.
        """
        # Get a file name to save the report
        options = QFileDialog.Options()
        # options |= QFileDialog.DontUseNativeDialog # Use this if native dialog causes issues
        file_name, _ = QFileDialog.getSaveFileName(
            self,
            "Export Financial Report",
            "financial_report.txt", # Default filename
            "Text Files (*.txt);;CSV Files (*.csv);;PDF Files (*.pdf)", # Filters
            options=options
        )

        if file_name:
            # In a real application, you would use your ReportGenerator or ExportTools here
            # to actually generate and save the report data.
            # Example: self.report_generator.generate_financial_report(file_name)
            # Example: ExportTools.export_data_to_file(data, file_name)

            # --- Dummy content for the exported file ---
            report_content = (
                f"Financial Report - Generated on {QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate)}\n\n"
                f"Total Revenue: {self.lcdRevenue.value():.2f}\n"
                f"Total Expenses: {self.lcdExpenses.value():.2f}\n"
                f"Net Profit: {self.lcdRevenue.value() - self.lcdExpenses.value():.2f}\n\n"
                "Summary:\n" + self.textEditSummary.toPlainText() + "\n\n"
                "This is a dummy report. In a full implementation, this would contain "
                "detailed transactional data, charts, and more comprehensive analysis."
            )

            try:
                with open(file_name, 'w') as f:
                    f.write(report_content)
                QMessageBox.information(self, "Export Success", f"Report successfully exported to:\n{file_name}")
                print(f"Report exported to: {file_name}")
            except Exception as e:
                QMessageBox.critical(self, "Export Error", f"Failed to export report:\n{e}")
                print(f"Error exporting report: {e}")
        else:
            print("Report export cancelled.")


# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = FinancialOverviewDialog()
    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Financial Overview Dialog closed.")
    else:
        print("Financial Overview Dialog closed.")
    sys.exit(app.exec_())