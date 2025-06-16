# logic/task_flow_manager.py
from models.task import Task

class TaskFlowManager:
    def assign_task(self, employee_id, task_details):
        return Task(employee_id=employee_id, **task_details)