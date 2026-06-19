from typing import List, Optional
from rapidfuzz import fuzz
from app.repositories import ProductRepository, CategoryRepository, ProductImageRepository
from app.services.inventory_service import InventoryService
from app.models import Product, Category

class ProductService:
    def __init__(self, product_repo: ProductRepository, category_repo: CategoryRepository,
                 image_repo: ProductImageRepository, inventory_service: InventoryService):
        self.product_repo = product_repo
        self.category_repo = category_repo
        self.image_repo = image_repo
        self.inventory_service = inventory_service

    def get_all(self) -> List[Product]:
        return self.product_repo.list()

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self.product_repo.get(product_id)

    def search(self, query: str, category_id: Optional[int] = None,
               min_price: Optional[float] = None, max_price: Optional[float] = None) -> List[Product]:
        products = self.product_repo.list()
        if category_id:
            products = [p for p in products if p.category_id == category_id]
        if min_price is not None:
            products = [p for p in products if p.price >= min_price]
        if max_price is not None:
            products = [p for p in products if p.price <= max_price]
        if query:
            products = sorted(products, key=lambda p: fuzz.ratio(query.lower(), p.name.lower()), reverse=True)
        return products

    def create_product(self, data: dict) -> Product:
        product = Product(**data)
        product = self.product_repo.add(product)
        self.inventory_service.create_inventory(product.id, 0)
        return product

    def update_product(self, product_id: int, data: dict) -> Product:
        product = self.product_repo.get(product_id)
        if not product:
            raise ValueError("Product not found")
        for key, value in data.items():
            setattr(product, key, value)
        return self.product_repo.update(product)

    def delete_product(self, product_id: int) -> None:
        product = self.product_repo.get(product_id)
        if not product:
            raise ValueError("Product not found")
        # delete associated images via image service or repo
        # repository will handle cascade deletes if configured
        self.product_repo.delete(product)