# restaurant_crm/ui/dialogs/create_template_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your TemplateEngine if you need to interact with backend logic
# from logic.template_engine import TemplateEngine

class CreateTemplateDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when a template is successfully created
    template_created = QtCore.pyqtSignal(dict) # Emits a dictionary of template details

    def __init__(self, parent=None):
        """
        Initializes the CreateTemplateDialog.
        Loads the UI from 'create_template_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/create_template_dialog.ui", self)
            self.setWindowTitle("Create New Template")

            # Initialize your template engine here
            # self.template_engine = TemplateEngine()

            self.setup_connections()
            self.init_ui_elements()
            print("CreateTemplateDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading create_template_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # Log the error or handle it more gracefully in a production environment

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonCreate.clicked.connect(self.create_template)
        print("CreateTemplateDialog connections established.")

    def init_ui_elements(self):
        """
        (Optional) Initializes or sets default states for UI elements.
        """
        # Example: self.lineEditTemplateName.clear()
        # Example: self.textEditContent.clear()
        pass

    def create_template(self):
        """
        Collects template data, validates it, and attempts to create the template.
        """
        template_name = self.lineEditTemplateName.text().strip()
        template_content = self.textEditContent.toPlainText().strip()

        # Basic validation
        if not template_name:
            QMessageBox.warning(self, "Input Error", "Please enter a Template Name.")
            return
        if not template_content:
            QMessageBox.warning(self, "Input Error", "Please enter some Content for the template.")
            return

        template_details = {
            "name": template_name,
            "content": template_content
        }

        # In a real application, you would interact with your TemplateEngine here:
        # try:
        #     # Example: Save the template using your TemplateEngine
        #     # self.template_engine.save_template(template_details)
        #
        #     QMessageBox.information(self, "Success", f"Template '{template_name}' created successfully!")
        #     self.template_created.emit(template_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to create template: {e}")
        #     print(f"Error creating template: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to create template: {template_details}")
        QMessageBox.information(self, "Success", f"Template '{template_name}' created (Dummy Save)!")
        self.template_created.emit(template_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = CreateTemplateDialog()
    # Connect a slot to the signal for testing
    dialog.template_created.connect(
        lambda details: print(f"Signal received: Template Created: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Create Template Dialog Accepted!")
    else:
        print("Create Template Dialog Rejected.")
    sys.exit(app.exec_())