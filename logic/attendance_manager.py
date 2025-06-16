# logic/attendance_manager.py
from models.attendance import Attendance

class AttendanceManager:
    def mark_attendance(self, emp_id, date):
        return Attendance(employee_id=emp_id, date=date)