from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class HRMSWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("HRMS Dashboard"))
        self.setLayout(layout)
