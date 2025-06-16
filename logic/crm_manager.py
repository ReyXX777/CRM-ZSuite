# logic/crm_manager.py
from models.customer import Customer

class CRMManager:
    def get_customer_profile(self, customer_id):
        return Customer.query.get(customer_id)