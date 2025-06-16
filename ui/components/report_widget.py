from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class ReportWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Reports"))
        layout.addWidget(QPushButton("Generate Sales Report"))
        self.setLayout(layout)
