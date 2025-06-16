# restaurant_crm/ui/dialogs/online_order_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your OnlineOrderManager or relevant services if needed
# from logic.online_order_manager import OnlineOrderManager
# from models.online_order import OnlineOrder # If you have an OnlineOrder data model
# from services.zomato_service import ZomatoService # Example for external integration
# from services.swiggy_service import SwiggyService # Example for external integration

class OnlineOrderDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when an online order is successfully submitted
    order_submitted = QtCore.pyqtSignal(dict) # Emits a dictionary of order details

    def __init__(self, parent=None):
        """
        Initializes the OnlineOrderDialog.
        Loads the UI from 'online_order_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/online_order_dialog.ui", self)
            self.setWindowTitle("Process Online Order")

            # Initialize your online order manager or relevant services here
            # self.online_order_manager = OnlineOrderManager()
            # self.zomato_service = ZomatoService() # If you plan to fetch/sync
            # self.swiggy_service = SwiggyService() # If you plan to fetch/sync

            self.setup_connections()
            self.init_ui_elements()
            print("OnlineOrderDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading online_order_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements (like the Submit button) to their corresponding methods.
        """
        self.pushButtonSubmit.clicked.connect(self.submit_order)
        print("OnlineOrderDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        For example, clearing fields or setting default combobox selection.
        """
        # Set default delivery mode to Home Delivery
        self.comboBoxDeliveryMode.setCurrentText("Home Delivery")
        # Ensure textEditOrderItems is ready for multi-line input
        self.textEditOrderItems.setPlaceholderText("Enter items and quantities (e.g., 2x Pizza, 1x Cola)")
        pass

    def submit_order(self):
        """
        Collects online order data from the form fields, validates it, and attempts to submit it.
        """
        customer_name = self.lineEditCustomerName.text().strip()
        order_items = self.textEditOrderItems.toPlainText().strip()
        delivery_mode = self.comboBoxDeliveryMode.currentText()
        payment_received = self.checkBoxPaymentReceived.isChecked()

        # Basic validation for required fields
        if not customer_name:
            QMessageBox.warning(self, "Input Error", "Please enter Customer Name.")
            return
        if not order_items:
            QMessageBox.warning(self, "Input Error", "Please enter Order Items.")
            return

        order_details = {
            "customer_name": customer_name,
            "order_items": order_items, # You might parse this into a list of dicts later
            "delivery_mode": delivery_mode,
            "payment_received": payment_received,
            "order_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate),
            "order_time": QtCore.QTime.currentTime().toString(QtCore.Qt.ISODate),
            "status": "Pending" # Initial status
        }

        # In a real application, you would interact with your OnlineOrderManager here:
        # try:
        #     # self.online_order_manager.record_online_order(order_details)
        #
        #     QMessageBox.information(self, "Success", f"Online Order for {customer_name} submitted successfully!")
        #     self.order_submitted.emit(order_details) # Emit signal to notify other parts of the app
        #     self.accept() # Close the dialog on successful submission
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to submit online order: {e}")
        #     print(f"Error submitting order: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to submit online order: {order_details}")
        QMessageBox.information(self, "Success", f"Online Order for {customer_name} submitted (Dummy Save)!")
        self.order_submitted.emit(order_details) # Emit signal even for dummy save
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = OnlineOrderDialog()
    # Connect a slot to the signal for testing
    dialog.order_submitted.connect(
        lambda details: print(f"Signal received: Online Order Submitted: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Online Order Dialog Accepted!")
    else:
        print("Online Order Dialog Rejected.")
    sys.exit(app.exec_())