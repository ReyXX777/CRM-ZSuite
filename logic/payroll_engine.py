# logic/payroll_engine.py
from models.payroll import Payroll

class PayrollEngine:
    def generate_payroll(self, emp_id, base_salary):
        return Payroll(employee_id=emp_id, gross_pay=base_salary)