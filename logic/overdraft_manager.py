# logic/overdraft_manager.py
from models.overdraft import Overdraft

class OverdraftManager:
    def update_status(self, account_id, status):
        overdraft = Overdraft.query.get(account_id)
        overdraft.status = status
        return overdraft