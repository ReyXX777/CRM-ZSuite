# logic/online_order_manager.py
from models.online_order import OnlineOrder

class OnlineOrderManager:
    def create_order(self, platform, details):
        return OnlineOrder(platform=platform, **details)