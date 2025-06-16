from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class InventoryWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Inventory Management"))
        layout.addWidget(QPushButton("Update Stock"))
        self.setLayout(layout)
