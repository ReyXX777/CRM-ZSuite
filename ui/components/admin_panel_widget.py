from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class AdminPanelWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Admin Panel"))
        self.setLayout(layout)
