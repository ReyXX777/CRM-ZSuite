from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class DashboardWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dashboard")
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Welcome to Restaurant CRM Dashboard"))
        self.setLayout(layout)
