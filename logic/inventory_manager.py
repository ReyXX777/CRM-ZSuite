# logic/inventory_manager.py
from models.inventory import Inventory

class InventoryManager:
    def update_stock(self, item_id, quantity):
        item = Inventory.get_by_id(item_id)
        if item:
            item.stock += quantity
        return item