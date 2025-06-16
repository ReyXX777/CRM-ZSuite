from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class TaskManagerWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Task Management"))
        self.setLayout(layout)
