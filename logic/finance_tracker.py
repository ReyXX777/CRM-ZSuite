# logic/finance_tracker.py
class FinanceTracker:
    def track_income(self, transactions):
        return sum(txn.amount for txn in transactions if txn.type == 'income')