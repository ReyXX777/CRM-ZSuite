# logic/billing_manager.py
from models.billing import Billing

class BillingManager:
    def generate_bill(self, order_id, amount, payment_method):
        bill = Billing(order_id=order_id, amount=amount, payment_method=payment_method)
        return bill
