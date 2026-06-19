from datetime import datetime
import uuid
from typing import Optional, List
from app.repositories import OrderRepository, OrderItemRepository, InvoiceRepository
from app.services.cart_service import CartService
from app.services.inventory_service import InventoryService
from app.models.order import Order, OrderItem

class OrderService:
    def __init__(self, order_repo: OrderRepository, order_item_repo: OrderItemRepository,
                 cart_service: CartService, inventory_service: InventoryService,
                 invoice_repo: InvoiceRepository):
        self.order_repo = order_repo
        self.order_item_repo = order_item_repo
        self.cart_service = cart_service
        self.inventory_service = inventory_service
        self.invoice_repo = invoice_repo

    def create_order_from_cart(self, user_id: int, shipping_address: str, payment_method: str) -> Order:
        cart = self.cart_service.get_or_create_cart(user_id)
        if not cart.items:
            raise ValueError("Cart is empty")

        total = self.cart_service.get_cart_total(user_id)

        order = Order(
            user_id=user_id,
            order_number=f"ORD-{uuid.uuid4().hex[:8].upper()}",
            status="pending",
            total_amount=total,
            shipping_address=shipping_address,
            payment_method=payment_method,
        )
        order = self.order_repo.add(order)

        for cart_item in cart.items:
            order_item = OrderItem(
                order_id=order.id,
                product_id=cart_item.product_id,
                quantity=cart_item.quantity,
                price=cart_item.product.price
            )
            self.order_item_repo.add(order_item)
            self.inventory_service.deduct_stock(cart_item.product_id, cart_item.quantity, "order_placed")

        self.cart_service.clear_cart(user_id)
        return order

    def get_orders_for_user(self, user_id: int) -> List[Order]:
        return self.order_repo.list(user_id=user_id)

    def get_order_by_number(self, order_number: str) -> Optional[Order]:
        orders = self.order_repo.list(order_number=order_number)
        return orders[0] if orders else None