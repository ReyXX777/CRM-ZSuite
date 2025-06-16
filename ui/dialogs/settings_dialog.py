# restaurant_crm/ui/dialogs/settings_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your config utility for loading and saving settings
from utils.config import load_config, save_config

class SettingsDialog(QtWidgets.QDialog):
    # Signal to emit when settings are successfully saved, carrying the new settings
    settings_saved = QtCore.pyqtSignal(dict)

    def __init__(self, parent=None):
        """
        Initializes the SettingsDialog.
        Loads the UI from 'settings_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/settings_dialog.ui", self)
            self.setWindowTitle("Application Settings")

            self.setup_connections()
            self.load_current_settings() # Load existing settings when the dialog opens
            print("SettingsDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading settings_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging here.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonSave.clicked.connect(self.save_settings)
        print("SettingsDialog connections established.")

    def load_current_settings(self):
        """
        Loads the current application settings from config.py and populates the UI fields.
        """
        try:
            current_settings = load_config() # Use your actual config loader

            # Populate checkboxes
            self.checkBoxDarkMode.setChecked(current_settings.get("dark_mode", False))
            self.checkBoxNotifications.setChecked(current_settings.get("notifications_enabled", True))

            # Populate language combo box
            language = current_settings.get("language", "English")
            index = self.comboBoxLanguage.findText(language, QtCore.Qt.MatchFixedString)
            if index >= 0:
                self.comboBoxLanguage.setCurrentIndex(index)
            else:
                self.comboBoxLanguage.setCurrentText("English") # Default to English if not found

            print("Current settings loaded into UI.")
        except Exception as e:
            print(f"Error loading settings from config: {e}")
            QMessageBox.warning(self, "Load Error", "Could not load existing settings. Using defaults.")
            # Set default values if loading fails
            self.checkBoxDarkMode.setChecked(False)
            self.checkBoxNotifications.setChecked(True)
            self.comboBoxLanguage.setCurrentText("English")


    def save_settings(self):
        """
        Collects settings from the UI, validates them, and attempts to save them to config.py.
        """
        new_settings = {
            "dark_mode": self.checkBoxDarkMode.isChecked(),
            "notifications_enabled": self.checkBoxNotifications.isChecked(),
            "language": self.comboBoxLanguage.currentText()
        }

        # No extensive validation needed for these simple settings

        try:
            save_config(new_settings) # Use your actual config saver
            QMessageBox.information(self, "Settings Saved", "Application settings saved successfully!")
            self.settings_saved.emit(new_settings) # Emit signal with new settings
            self.accept() # Close the dialog on success
            print(f"Settings saved: {new_settings}")
        except Exception as e:
            QMessageBox.critical(self, "Save Error", f"Failed to save settings: {e}")
            print(f"Error saving settings: {e}")

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # For testing, ensure you have a dummy utils/config.py:
    # # utils/config.py
    # import json
    # CONFIG_FILE = "app_config.json"
    # def load_config():
    #     try:
    #         with open(CONFIG_FILE, 'r') as f:
    #             return json.load(f)
    #     except (FileNotFoundError, json.JSONDecodeError):
    #         return {} # Return empty dict if file not found or invalid
    # def save_config(settings):
    #     with open(CONFIG_FILE, 'w') as f:
    #         json.dump(settings, f, indent=4)

    dialog = SettingsDialog()
    # Connect a slot to the signal for testing
    dialog.settings_saved.connect(
        lambda settings: print(f"Signal received: Settings Saved: {settings}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Settings Dialog Accepted (Settings Saved)!")
    else:
        print("Settings Dialog Rejected (Settings Not Saved).")
    sys.exit(app.exec_())