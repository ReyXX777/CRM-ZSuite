from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class AttendanceWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Attendance Tracker"))
        layout.addWidget(QPushButton("Mark Attendance"))
        self.setLayout(layout)
