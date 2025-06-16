from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class IntegrationsWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Integration Services"))
        layout.addWidget(QPushButton("Sync with Zomato"))
        layout.addWidget(QPushButton("Sync with Swiggy"))
        self.setLayout(layout)
