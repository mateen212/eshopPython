from typing import Optional
from app.repositories import CartRepository, CartItemRepository, ProductRepository
from app.services.inventory_service import InventoryService
from app.models import Cart, CartItem

class CartService:
    def __init__(self, cart_repo: CartRepository, cart_item_repo: CartItemRepository,
                 product_repo: ProductRepository, inventory_service: InventoryService):
        self.cart_repo = cart_repo
        self.cart_item_repo = cart_item_repo
        self.product_repo = product_repo
        self.inventory_service = inventory_service

    def get_or_create_cart(self, user_id: int) -> Cart:
        cart = self.cart_repo.get_by_user(user_id)
        if not cart:
            cart = self.cart_repo.add(Cart(user_id=user_id))
        return cart

    def add_item(self, user_id: int, product_id: int, quantity: int = 1) -> CartItem:
        product = self.product_repo.get(product_id)
        if not product:
            raise ValueError("Product not found")
        inventory = self.inventory_service.get_inventory(product_id)
        if inventory.quantity < quantity:
            raise ValueError("Insufficient stock")

        cart = self.get_or_create_cart(user_id)
        existing = self.cart_item_repo.list(cart_id=cart.id, product_id=product_id)
        if existing:
            item = existing[0]
            item.quantity += quantity
            self.cart_item_repo.update(item)
            return item
        else:
            item = CartItem(cart_id=cart.id, product_id=product_id, quantity=quantity)
            return self.cart_item_repo.add(item)

    def remove_item(self, user_id: int, product_id: int) -> None:
        cart = self.cart_repo.get_by_user(user_id)
        if not cart:
            return
        item = self.cart_item_repo.list(cart_id=cart.id, product_id=product_id)
        if item:
            self.cart_item_repo.delete(item[0])

    def update_quantity(self, user_id: int, product_id: int, quantity: int) -> Optional[CartItem]:
        cart = self.cart_repo.get_by_user(user_id)
        if not cart:
            raise ValueError("Cart not found")
        item = self.cart_item_repo.list(cart_id=cart.id, product_id=product_id)
        if not item:
            raise ValueError("Item not in cart")
        if quantity <= 0:
            self.cart_item_repo.delete(item[0])
            return None
        item[0].quantity = quantity
        return self.cart_item_repo.update(item[0])

    def clear_cart(self, user_id: int) -> None:
        cart = self.cart_repo.get_by_user(user_id)
        if cart:
            for item in cart.items:
                self.cart_item_repo.delete(item)

    def get_cart_total(self, user_id: int) -> float:
        """Get total price for all items in cart."""
        cart = self.cart_repo.get_by_user(user_id)
        if not cart:
            return 0.0
        total = 0.0
        for item in cart.items:
            total += item.product.price * item.quantity
        return total

    def get_cart_items(self, user_id: int):
        """Get all items in user's cart."""
        cart = self.cart_repo.get_by_user(user_id)
        if not cart:
            return []
        return cart.items

    def calculate_cart_summary(self, user_id: int) -> dict:
        """Calculate complete cart summary with taxes and totals."""
        items = self.get_cart_items(user_id)
        subtotal = sum(item.product.price * item.quantity for item in items)
        tax_rate = 0.10  # 10% tax
        tax = subtotal * tax_rate
        discount = 0.0
        total = subtotal + tax - discount
        
        return {
            'items': items,
            'subtotal': subtotal,
            'tax': tax,
            'tax_rate': tax_rate,
            'discount': discount,
            'total': total,
            'item_count': len(items)
        }