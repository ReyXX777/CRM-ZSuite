from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel

class BillingWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Billing Section"))
        layout.addWidget(QPushButton("Generate Bill"))
        self.setLayout(layout)
