# restaurant_crm/ui/dialogs/bill_payment_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore, QtGui # Import QtGui
from PyQt5.QtWidgets import QMessageBox

# Import your PaymentManager or Order model if needed
# from logic.billing_features.payment_manager import PaymentManager
# from models.order import Order # To fetch order details

class BillPaymentDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a bill payment is successfully processed
    payment_processed = QtCore.pyqtSignal(dict) # Emits a dictionary of payment details

    def __init__(self, parent=None, order_id=None):
        """
        Initializes the BillPaymentDialog.
        Loads the UI from 'bill_payment_dialog.ui'.
        Can optionally be initialized with an order_id to pre-fill details.
        """
        super().__init__(parent)
        self.order_id = order_id # Store order_id if provided

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/bill_payment_dialog.ui", self)
            self.setWindowTitle("Process Bill Payment")

            # Initialize your payment manager here
            # self.payment_manager = PaymentManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_order_data() # Load order data if order_id is provided
            print("BillPaymentDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading bill_payment_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonProcess.clicked.connect(self.process_payment)
        print("BillPaymentDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        # Set default amount to 0.00
        self.doubleSpinBoxAmount.setDecimals(2)
        self.doubleSpinBoxAmount.setMinimum(0.00)
        self.doubleSpinBoxAmount.setMaximum(999999.99)

        # Make order ID editable only if no order_id is provided,
        # otherwise, it might be read-only if passed for an existing order.
        if self.order_id:
            self.lineEditOrderID.setReadOnly(True)
        # Ensure only numbers can be entered for Order ID if it's purely numeric
        self.lineEditOrderID.setValidator(QtGui.QIntValidator()) # FIX: QIntValidator is in QtGui
        pass

    def load_order_data(self):
        """
        Retrieves existing order data and populates the UI fields.
        In a real application, this would fetch data from your PaymentManager
        or Order model based on self.order_id.
        """
        if self.order_id:
            # Dummy data for demonstration. Replace with actual data retrieval.
            # Example: Fetch data based on self.order_id
            # order_info = self.payment_manager.get_order_details(self.order_id)

            # For now, use a hardcoded dummy order
            dummy_order_data = {
                "order_id": self.order_id,
                "total_amount": 1250.75,
                "status": "Pending Payment"
            }
            # Simulate specific orders for demonstration
            if self.order_id == "12345":
                 dummy_order_data = {
                    "order_id": "12345",
                    "total_amount": 850.50,
                    "status": "Pending Payment"
                }
            elif self.order_id == "67890":
                 dummy_order_data = {
                    "order_id": "67890",
                    "total_amount": 250.00,
                    "status": "Paid"
                }

            self.lineEditOrderID.setText(dummy_order_data["order_id"])
            self.doubleSpinBoxAmount.setValue(dummy_order_data["total_amount"])
            # self.labelStatus.setText(f"Order Status: {dummy_order_data['status']}")
            print(f"Loaded order data for Order ID: {self.order_id}")
        else:
            self.lineEditOrderID.setText("") # Clear if no order specified
            self.doubleSpinBoxAmount.setValue(0.00)
            # self.labelStatus.setText("Order Status: N/A")
            print("No specific order ID provided. Displaying default values.")

    def process_payment(self):
        """
        Collects payment data, validates it, and attempts to process the payment.
        """
        order_id = self.lineEditOrderID.text().strip()
        amount = self.doubleSpinBoxAmount.value()
        payment_method = self.comboBoxPaymentMethod.currentText()

        # Basic validation
        if not order_id:
            QMessageBox.warning(self, "Input Error", "Please enter an Order ID.")
            return
        if amount <= 0:
            QMessageBox.warning(self, "Input Error", "Amount must be greater than zero.")
            return

        payment_details = {
            "order_id": order_id,
            "amount": amount,
            "payment_method": payment_method,
            "transaction_date": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate),
            "transaction_time": QtCore.QTime.currentTime().toString(QtCore.Qt.ISODate)
        }

        # In a real application, you would interact with your PaymentManager here:
        # try:
        #     # self.payment_manager.process_payment(payment_details)
        #
        #     QMessageBox.information(self, "Success", f"Payment for Order ID {order_id} processed successfully!")
        #     self.payment_processed.emit(payment_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to process payment: {e}")
        #     print(f"Error processing payment: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to process payment: {payment_details}")
        QMessageBox.information(self, "Success", f"Payment for Order ID {order_id} processed (Dummy Save)!")
        self.payment_processed.emit(payment_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # Example 1: Open dialog for a specific order ID
    print("\n--- Testing with specific Order ID (12345) ---")
    dialog_order1 = BillPaymentDialog(order_id="12345")
    dialog_order1.payment_processed.connect(
        lambda details: print(f"Signal received (Order 12345): Payment Processed: {details}")
    )
    if dialog_order1.exec_() == QtWidgets.QDialog.Accepted:
        print("Bill Payment Dialog (Order 12345) Accepted!")
    else:
        print("Bill Payment Dialog (Order 12345) Rejected.")

    # Example 2: Open dialog without a specific order (for new entry or search)
    print("\n--- Testing without specific Order ID ---")
    dialog_new = BillPaymentDialog()
    dialog_new.payment_processed.connect(
        lambda details: print(f"Signal received (New): Payment Processed: {details}")
    )
    if dialog_new.exec_() == QtWidgets.QDialog.Accepted:
        print("Bill Payment Dialog (New) Accepted!")
    else:
        print("Bill Payment Dialog (New) Rejected.")

    sys.exit(app.exec_())