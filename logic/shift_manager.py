# logic/shift_manager.py
from models.shift import Shift

class ShiftManager:
    def assign_shift(self, emp_id, shift_time):
        return Shift(employee_id=emp_id, shift_time=shift_time)
