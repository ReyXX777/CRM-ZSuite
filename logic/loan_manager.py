# logic/loan_manager.py
from models.loan import Loan

class LoanManager:
    def approve_loan(self, emp_id, amount):
        return Loan(employee_id=emp_id, amount=amount)