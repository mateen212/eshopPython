from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QFrame
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QPixmap, QFont
import os

class ProductCard(QWidget):
    def __init__(self, product, cart_service, parent=None):
        super().__init__(parent)
        self.product = product
        self.cart_service = cart_service
        self.setObjectName("productCard")
        self.setFixedSize(280, 320)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # Image placeholder
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setFixedSize(240, 160)
        self.image_label.setStyleSheet("background-color: #f0f0f0; border-radius: 8px;")
        # Try to load first image
        if product.images:
            img_path = product.images[0].file_path
            if os.path.exists(img_path):
                pix = QPixmap(img_path).scaled(240, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.image_label.setPixmap(pix)
        else:
            self.image_label.setText("🖼️ No Image")
        layout.addWidget(self.image_label, alignment=Qt.AlignCenter)

        # Name
        name_label = QLabel(product.name)
        name_label.setObjectName("productName")
        name_label.setWordWrap(True)
        layout.addWidget(name_label)

        # Price
        price_label = QLabel(f"${product.price:.2f}")
        price_label.setObjectName("productPrice")
        layout.addWidget(price_label)

        # Add to cart button
        add_btn = QPushButton("Add to Cart")
        add_btn.setObjectName("addToCartBtn")
        add_btn.clicked.connect(self.add_to_cart)
        layout.addWidget(add_btn)

    def add_to_cart(self):
        # In a real app, we'd need the current user id – we'll pass 1 for demo
        # For now, we'll just add with quantity 1
        from app.models import CartItem
        try:
            self.cart_service.add_item(1, self.product.id, 1)
            # Show feedback
            self.parent().parent().parent().parent().statusBar().showMessage(f"Added {self.product.name} to cart", 3000)
        except Exception as e:
            # Show error
            pass