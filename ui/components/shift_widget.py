from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class ShiftWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Shift Scheduler"))
        self.setLayout(layout)
