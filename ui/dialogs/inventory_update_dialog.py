# restaurant_crm/ui/dialogs/inventory_update_dialog.py

import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal

# Import any logic managers or models needed for this dialog
# For example, to interact with your inventory logic:
# from logic.inventory_manager import InventoryManager
# from models.inventory import Inventory # If you have an Inventory data model

class InventoryUpdateDialog(QtWidgets.QDialog):
    # Signal to emit when inventory is updated/added, carrying the item data
    inventory_updated = pyqtSignal(dict)

    def __init__(self, parent=None):
        """
        Initializes the InventoryUpdateDialog.
        Loads the UI from 'inventory_update_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog.
        # The path is relative to where main.py is run from (restaurant_crm/).
        try:
            uic.loadUi("ui/dialogs/inventory_update_dialog.ui", self)
            self.setWindowTitle("Update Inventory")
            # self.inventory_manager = InventoryManager() # Initialize your manager here
            self.setup_connections()
            self.init_ui_elements()
            print("InventoryUpdateDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading inventory_update_dialog.ui: {e}")
            # Consider raising the exception or showing a critical error message
            # rather than silently failing in a real application.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        Assumes a QDialogButtonBox named 'buttonBox' in the UI.
        If you use individual QPushButtons, adjust this accordingly (e.g., self.btnUpdate.clicked.connect(self.accept_data)).
        """
        try:
            # Connect the standard OK/Cancel buttons from a QDialogButtonBox
            self.buttonBox.accepted.connect(self.accept_data)
            self.buttonBox.rejected.connect(self.reject)
            print("InventoryUpdateDialog connections established.")
        except AttributeError:
            print("Warning: 'buttonBox' not found. Ensure your .ui file has a QDialogButtonBox named 'buttonBox' or adjust connections.")
            # If you are using a custom button like 'btnUpdate' as in add_customer_dialog,
            # uncomment and adjust the following line:
            # self.btnUpdate.clicked.connect(self.accept_data)


    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        E.g., pre-filling fields for an edit operation, setting validators.
        """
        # Example: self.lineEditItemName.clear()
        # Example: self.spinBoxQuantity.setValue(0)
        pass

    def accept_data(self):
        """
        Handles the 'accepted' signal.
        Collects, validates, and processes the inventory data.
        """
        inventory_data = self.get_inventory_data()

        if self.validate_data(inventory_data):
            # In a real application, you would interact with your InventoryManager here:
            # try:
            #     self.inventory_manager.update_inventory(inventory_data)
            #     print(f"Inventory updated for: {inventory_data.get('item_name')}")
            #     self.inventory_updated.emit(inventory_data) # Emit signal to inform main window/other widgets
            #     super().accept() # Close the dialog successfully
            # except Exception as e:
            #     QtWidgets.QMessageBox.critical(self, "Error", f"Failed to update inventory: {e}")
            #     # Do not close the dialog if saving fails
            print(f"Inventory data collected: {inventory_data}") # For testing purposes
            self.inventory_updated.emit(inventory_data) # Emit signal
            super().accept() # Close the dialog successfully
        else:
            QtWidgets.QMessageBox.warning(self, "Input Error", "Please fill in all required inventory fields correctly.")

    def get_inventory_data(self):
        """
        Collects data from the UI input fields.
        Assumes QLineEdit for item_name, QSpinBox for quantity, QDoubleSpinBox for unit_cost.
        Adjust widget names (lineEditItemName, spinBoxQuantity, doubleSpinBoxUnitCost)
        to match those in your inventory_update_dialog.ui file.
        """
        data = {}
        if hasattr(self, 'lineEditItemName'):
            data['item_name'] = self.lineEditItemName.text()
        if hasattr(self, 'spinBoxQuantity'): # Or lineEditQuantity, depending on your UI
            data['quantity'] = self.spinBoxQuantity.value()
        if hasattr(self, 'doubleSpinBoxUnitCost'): # Or lineEditUnitCost
            data['unit_cost'] = self.doubleSpinBoxUnitCost.value()
        # Add other fields as per your UI (e.g., category, supplier, minimum_stock)
        print("Collected inventory data:", data)
        return data

    def validate_data(self, data):
        """
        Performs basic validation on the collected inventory data.
        """
        if not data.get("item_name"):
            return False
        if data.get("quantity") is None or data.get("quantity") < 0:
            return False
        if data.get("unit_cost") is None or data.get("unit_cost") < 0:
            return False
        # Add more sophisticated validation if needed
        return True

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # You'll need a dummy .ui file for this to run independently
    # For testing, create a simple ui/dialogs/inventory_update_dialog.ui if you haven't already:
    #
    # <?xml version="1.0" encoding="UTF-8"?>
    # <ui version="4.0">
    #  <class>InventoryUpdateDialog</class>
    #  <widget class="QDialog" name="InventoryUpdateDialog">
    #   <property name="windowTitle">
    #    <string>Update Inventory</string>
    #   </property>
    #   <layout class="QFormLayout" name="formLayout">
    #    <item row="0" column="0"><widget class="QLabel" name="lblItemName"><property name="text"><string>Item Name</string></property></widget></item>
    #    <item row="0" column="1"><widget class="QLineEdit" name="lineEditItemName"/></item>
    #    <item row="1" column="0"><widget class="QLabel" name="lblQuantity"><property name="text"><string>Quantity</string></property></widget></item>
    #    <item row="1" column="1"><widget class="QSpinBox" name="spinBoxQuantity"/></item>
    #    <item row="2" column="0"><widget class="QLabel" name="lblUnitCost"><property name="text"><string>Unit Cost</string></property></widget></item>
    #    <item row="2" column="1"><widget class="QDoubleSpinBox" name="doubleSpinBoxUnitCost"/></item>
    #    <item row="3" column="0" colspan="2"><widget class="QDialogButtonBox" name="buttonBox">
    #     <property name="orientation"><enum>Qt::Horizontal</enum></property>
    #     <property name="standardButtons"><set>QDialogButtonBox::Cancel|QDialogButtonBox::Ok</set></property>
    #    </widget></item>
    #   </layout>
    #  </widget>
    #  <resources/>
    #  <connections/>
    # </ui>

    dialog = InventoryUpdateDialog()
    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Inventory Dialog Accepted!")
        # You could also access the data directly here if dialog was not closing
        # print(dialog.get_inventory_data())
    else:
        print("Inventory Dialog Rejected.")
    sys.exit(app.exec_())