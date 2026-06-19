import os
import shutil
from PIL import Image
from app.repositories import ProductImageRepository, ProductRepository
from app.models import ProductImage

class ImageService:
    def __init__(self, image_repo: ProductImageRepository, product_repo: ProductRepository):
        self.image_repo = image_repo
        self.product_repo = product_repo

    def add_image(self, product_id: int, source_path: str, is_primary: bool = False) -> ProductImage:
        product = self.product_repo.get(product_id)
        if not product:
            raise ValueError("Product not found")

        # Generate thumbnail and store
        target_dir = f"assets/products/{product_id}"
        os.makedirs(target_dir, exist_ok=True)
        filename = os.path.basename(source_path)
        target_path = os.path.join(target_dir, filename)

        # Compress and resize (max 800x800)
        img = Image.open(source_path)
        img.thumbnail((800, 800))
        img.save(target_path, quality=85)

        # Create thumbnail
        thumb_path = os.path.join(target_dir, "thumb_" + filename)
        img.thumbnail((200, 200))
        img.save(thumb_path, quality=85)

        image = ProductImage(
            product_id=product_id,
            file_path=target_path,
            is_primary=is_primary,
            sort_order=len(product.images)
        )
        return self.image_repo.add(image)

    def remove_image(self, image_id: int) -> None:
        image = self.image_repo.get(image_id)
        if image:
            if os.path.exists(image.file_path):
                os.remove(image.file_path)
            self.image_repo.delete(image)
