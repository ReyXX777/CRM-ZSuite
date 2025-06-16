from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class CRMWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Customer Relationship Management"))
        self.setLayout(layout)
