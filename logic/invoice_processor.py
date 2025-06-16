
class InvoiceProcessor:
    def create_invoice(self, customer_id, amount):
        return Invoice(customer_id=customer_id, amount=amount)