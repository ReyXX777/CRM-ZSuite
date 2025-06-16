from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class PayrollWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Payroll Generator"))
        layout.addWidget(QPushButton("Generate Payslip"))
        self.setLayout(layout)
