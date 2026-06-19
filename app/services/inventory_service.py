from typing import Optional, List
from app.repositories import InventoryRepository, InventoryHistoryRepository, ProductRepository
from app.models import Inventory, InventoryHistory
from typing import Callable
from app.notifications.desktop_notifier import send_desktop_notification

class InventoryService:
    def __init__(self, inventory_repo: InventoryRepository,
                 history_repo: InventoryHistoryRepository,
                 product_repo: ProductRepository):
        self.inventory_repo = inventory_repo
        self.history_repo = history_repo
        self.product_repo = product_repo
        self.notification_service = None

    def get_inventory(self, product_id: int) -> Inventory:
        inv = self.inventory_repo.get_by_product(product_id)
        if not inv:
            inv = self.create_inventory(product_id, 0)
        return inv

    def create_inventory(self, product_id: int, initial_quantity: int) -> Inventory:
        inv = Inventory(product_id=product_id, quantity=initial_quantity)
        return self.inventory_repo.add(inv)

    def update_quantity(self, product_id: int, new_quantity: int, reason: str = "manual", user_id: Optional[int] = None) -> Inventory:
        inv = self.get_inventory(product_id)
        old_qty = inv.quantity
        if new_quantity == old_qty:
            return inv
        inv.quantity = new_quantity
        self.inventory_repo.update(inv)
        history = InventoryHistory(
            product_id=product_id,
            previous_quantity=old_qty,
            new_quantity=new_quantity,
            change_reason=reason,
            changed_by_user_id=user_id
        )
        self.history_repo.add(history)
        # If hitting low stock threshold, create notification and desktop alert
        if new_quantity <= inv.low_stock_threshold and old_qty > inv.low_stock_threshold:
            title = f"Low stock: {inv.product.name if inv.product else product_id}"
            message = f"Product {inv.product.name if inv.product else product_id} is low on stock ({new_quantity})"
            try:
                # send DB notification to admin/system user (user_id=1) if available
                if self.notification_service:
                    # send to system user id 1 by default
                    self.notification_service.send(1, title, message)
                # send desktop notification
                send_desktop_notification(title, message)
            except Exception:
                pass
        return inv

    def deduct_stock(self, product_id: int, quantity: int, reason: str = "sale", user_id: Optional[int] = None) -> Inventory:
        inv = self.get_inventory(product_id)
        if inv.quantity < quantity:
            raise ValueError("Not enough stock")
        return self.update_quantity(product_id, inv.quantity - quantity, reason, user_id)

    def add_stock(self, product_id: int, quantity: int, reason: str = "restock", user_id: Optional[int] = None) -> Inventory:
        inv = self.get_inventory(product_id)
        return self.update_quantity(product_id, inv.quantity + quantity, reason, user_id)

    def set_notification_service(self, notification_service) -> None:
        self.notification_service = notification_service

    def get_low_stock_products(self) -> List[Inventory]:
        all_inv = self.inventory_repo.list()
        return [inv for inv in all_inv if inv.quantity <= inv.low_stock_threshold]