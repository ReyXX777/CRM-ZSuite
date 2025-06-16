# restaurant_crm/ui/dialogs/task_progress_dialog.py

import sys
from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtWidgets import QMessageBox

# Import your TaskFlowManager if needed
# from logic.task_flow_manager import TaskFlowManager

class TaskProgressDialog(QtWidgets.QDialog):
    # Optional: Signal to emit when task progress is successfully updated
    task_progress_updated = QtCore.pyqtSignal(dict) # Emits a dictionary with task and new progress

    def __init__(self, parent=None):
        """
        Initializes the TaskProgressDialog.
        Loads the UI from 'task_progress_dialog.ui'.
        """
        super().__init__(parent)

        # Load the UI file for this dialog
        try:
            uic.loadUi("ui/dialogs/task_progress_dialog.ui", self)
            self.setWindowTitle("Update Task Progress")

            # Initialize your task manager here
            # self.task_manager = TaskFlowManager()

            self.setup_connections()
            self.init_ui_elements()
            self.load_tasks() # Populate task dropdown when dialog opens
            print("TaskProgressDialog UI loaded successfully.")
        except Exception as e:
            print(f"Error loading task_progress_dialog.ui: {e}")
            QMessageBox.critical(self, "UI Load Error", f"Could not load dialog UI: {e}")
            # In a production app, you might want more robust error handling or logging.

    def setup_connections(self):
        """
        Connects UI elements to their corresponding methods.
        """
        self.pushButtonUpdate.clicked.connect(self.update_task_progress)
        # Optional: Connect slider value change to a label to show current percentage
        self.sliderProgress.valueChanged.connect(self._update_progress_label)
        print("TaskProgressDialog connections established.")

    def init_ui_elements(self):
        """
        Configures the QSlider and other UI elements.
        """
        self.sliderProgress.setMinimum(0)
        self.sliderProgress.setMaximum(100)
        self.sliderProgress.setValue(0) # Default to 0%
        self.sliderProgress.setTickInterval(10)
        self.sliderProgress.setTickPosition(QtWidgets.QSlider.TicksBelow)

        # Add a QLabel to display the current slider value
        self.labelProgressValue = QtWidgets.QLabel("0%", self)
        # Find the layout the slider is in and insert the new label below it
        # Assuming sliderProgress is in verticalLayout:
        if isinstance(self.verticalLayout, QtWidgets.QVBoxLayout):
            slider_index = self.verticalLayout.indexOf(self.sliderProgress)
            self.verticalLayout.insertWidget(slider_index + 1, self.labelProgressValue, alignment=QtCore.Qt.AlignCenter)
        else:
            # Fallback if layout structure is different or complex
            print("Warning: Could not insert labelProgressValue dynamically. Place it manually in UI if needed.")
            # If dynamic insertion fails, you might just update the existing labelProgress's text
            # self.labelProgress.setText(f"Progress ({self.sliderProgress.value()}%):")

        self.labelProgress.setText(f"Progress ({self.sliderProgress.value()}%):") # Update initial text
        print("TaskProgressDialog UI elements initialized.")

    def _update_progress_label(self, value):
        """Updates the label to show the current slider value."""
        self.labelProgressValue.setText(f"{value}%")
        self.labelProgress.setText(f"Progress ({value}%):")


    def load_tasks(self):
        """
        Loads outstanding tasks into the comboBoxTask.
        In a real application, this would fetch data from your database or TaskFlowManager.
        """
        # Clear existing items
        self.comboBoxTask.clear()

        # Dummy task data for demonstration
        # Replace this with actual data fetched from your database/TaskFlowManager
        tasks = [
            {"id": "TASK001", "description": "Clean kitchen exhaust", "assigned_to": "Chef Emily", "progress": 20},
            {"id": "TASK002", "description": "Order new supplies", "assigned_to": "Manager Sarah", "progress": 75},
            {"id": "TASK003", "description": "Update menu board", "assigned_to": "Server Mark", "progress": 0},
        ]

        if not tasks:
            self.comboBoxTask.addItem("No Outstanding Tasks")
            self.comboBoxTask.setEnabled(False) # Disable if no tasks
            self.pushButtonUpdate.setEnabled(False)
            self.sliderProgress.setEnabled(False)
            return

        for task in tasks:
            display_text = f"{task['description']} (Assigned to: {task['assigned_to']})"
            self.comboBoxTask.addItem(display_text, {"id": task['id'], "progress": task['progress']}) # Store ID and current progress as UserRole data

        # Connect a signal to automatically set slider when task is selected
        self.comboBoxTask.currentIndexChanged.connect(self.set_slider_from_task)

        # Trigger initial set for the first task
        self.set_slider_from_task(0)

        print(f"Loaded {len(tasks)} tasks into the dropdown.")

    def set_slider_from_task(self, index):
        """
        Sets the slider's value based on the selected task's current progress.
        """
        task_data = self.comboBoxTask.itemData(index)
        if task_data and "progress" in task_data:
            self.sliderProgress.setValue(task_data["progress"])
            # Update the progress labels immediately
            self._update_progress_label(task_data["progress"])
        else:
            self.sliderProgress.setValue(0) # Default to 0 if no progress found
            self._update_progress_label(0)


    def update_task_progress(self):
        """
        Collects task and progress data, validates it, and attempts to update the task record.
        """
        selected_task_data = self.comboBoxTask.currentData()
        if not selected_task_data:
            QMessageBox.warning(self, "Selection Error", "Please select a task to update.")
            return

        task_id = selected_task_data["id"]
        task_description_full = self.comboBoxTask.currentText()
        new_progress = self.sliderProgress.value()

        # Update task status based on progress
        status = "Pending"
        if new_progress == 100:
            status = "Completed"
        elif new_progress > 0:
            status = "In Progress"

        updated_task_details = {
            "task_id": task_id,
            "description": task_description_full.split(' (Assigned to:')[0], # Get just the description part
            "new_progress": new_progress,
            "status": status,
            "last_updated": QtCore.QDate.currentDate().toString(QtCore.Qt.ISODate)
        }

        # In a real application, you would interact with your TaskFlowManager here:
        # try:
        #     # self.task_manager.update_task_progress(task_id, new_progress, status)
        #
        #     QMessageBox.information(self, "Success", f"Task '{updated_task_details['description']}' progress updated to {new_progress}% ({status})!")
        #     self.task_progress_updated.emit(updated_task_details) # Emit signal
        #     self.accept() # Close the dialog on success
        # except Exception as e:
        #     QMessageBox.critical(self, "Error", f"Failed to update task progress: {e}")
        #     print(f"Error updating task progress: {e}")

        # --- For demonstration purposes (replace with actual logic) ---
        print(f"Attempting to update task progress: {updated_task_details}")
        QMessageBox.information(self, "Success",
                                f"Task '{updated_task_details['description']}' progress updated to {new_progress}% ({status}) (Dummy Save)!")
        self.task_progress_updated.emit(updated_task_details) # Emit signal
        self.accept() # Close the dialog after dummy processing

# --- For standalone testing of the dialog (optional) ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    dialog = TaskProgressDialog()
    # Connect a slot to the signal for testing
    dialog.task_progress_updated.connect(
        lambda details: print(f"Signal received: Task Progress Updated: {details}")
    )

    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        print("Task Progress Dialog Accepted!")
    else:
        print("Task Progress Dialog Rejected.")
    sys.exit(app.exec_())