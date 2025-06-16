# logic/vendor_payout_manager.py
from models.vendor import Vendor

class VendorPayoutManager:
    def payout(self, vendor_id, amount):
        vendor = Vendor.query.get(vendor_id)
        vendor.balance -= amount
        return vendor