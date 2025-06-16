# logic/leave_tracker.py
from models.leave import Leave

class LeaveTracker:
    def apply_leave(self, emp_id, leave_type, start, end):
        return Leave(employee_id=emp_id, type=leave_type, start_date=start, end_date=end)