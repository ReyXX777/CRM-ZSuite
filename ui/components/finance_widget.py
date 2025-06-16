from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class FinanceWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Finance Overview"))
        self.setLayout(layout)
