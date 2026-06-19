from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
    QPushButton, QGridLayout, QScrollArea, QLabel,
    QComboBox, QSpinBox, QFrame
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QPixmap, QFont
from app.ui.widgets.product_card import ProductCard

class CatalogView(QWidget):
    def __init__(self, product_service, cart_service, session_manager=None):
        super().__init__()
        self.product_service = product_service
        self.cart_service = cart_service
        self.session_manager = session_manager
        self.setObjectName("catalogView")
        self._setup_ui()
        self.load_products()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Search & filter bar
        filter_bar = QHBoxLayout()
        filter_bar.setSpacing(10)

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍 Search products...")
        self.search_box.setObjectName("searchBox")
        self.search_box.textChanged.connect(self.load_products)
        filter_bar.addWidget(self.search_box, 1)

        self.category_filter = QComboBox()
        self.category_filter.setObjectName("categoryFilter")
        self.category_filter.addItem("All Categories")
        # Will be populated later
        filter_bar.addWidget(self.category_filter)

        self.price_min = QSpinBox()
        self.price_min.setRange(0, 99999)
        self.price_min.setPrefix("$")
        self.price_min.setObjectName("priceSpin")
        filter_bar.addWidget(QLabel("Min"))
        filter_bar.addWidget(self.price_min)

        self.price_max = QSpinBox()
        self.price_max.setRange(0, 99999)
        self.price_max.setPrefix("$")
        self.price_max.setObjectName("priceSpin")
        filter_bar.addWidget(QLabel("Max"))
        filter_bar.addWidget(self.price_max)

        self.price_min.valueChanged.connect(self.load_products)
        self.price_max.valueChanged.connect(self.load_products)

        layout.addLayout(filter_bar)

        # Product grid scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setObjectName("scrollArea")
        scroll.setFrameShape(QFrame.NoFrame)

        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(20)
        self.grid_layout.setContentsMargins(10, 10, 10, 10)

        scroll.setWidget(self.grid_widget)
        layout.addWidget(scroll)

    def load_products(self):
        # Clear grid
        for i in reversed(range(self.grid_layout.count())):
            self.grid_layout.itemAt(i).widget().deleteLater()

        # Get filters
        query = self.search_box.text()
        cat_idx = self.category_filter.currentIndex()
        cat_id = None
        if cat_idx > 0:
            # Assume categories loaded with id in data
            cat_id = self.category_filter.itemData(cat_idx)
        min_p = self.price_min.value() if self.price_min.value() > 0 else None
        max_p = self.price_max.value() if self.price_max.value() > 0 else None

        products = self.product_service.search(query, cat_id, min_p, max_p)

        # Get current user_id from session
        user_id = 1
        if self.session_manager and hasattr(self.session_manager, 'get_current_user'):
            current_user = self.session_manager.get_current_user()
            if current_user:
                user_id = current_user.id

        # Populate grid (4 columns)
        col = 0
        row = 0
        for product in products:
            card = ProductCard(product, self.cart_service, user_id)
            self.grid_layout.addWidget(card, row, col)
            col += 1
            if col >= 4:
                col = 0
                row += 1

        # Update category filter if empty
        if self.category_filter.count() == 1:
            categories = self.product_service.category_repo.list()
            for cat in categories:
                self.category_filter.addItem(cat.name, cat.id)