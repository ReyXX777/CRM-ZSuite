from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class GSTSummaryWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("GST Summary"))
        self.setLayout(layout)
