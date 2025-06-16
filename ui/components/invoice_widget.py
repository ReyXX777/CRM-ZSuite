from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class InvoiceWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Invoice Manager"))
        self.setLayout(layout)
