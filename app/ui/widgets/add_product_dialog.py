from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QTextEdit, QComboBox, QDoubleSpinBox, QSpinBox, QPushButton, QLabel, QFileDialog, QListWidget, QListWidgetItem, QMessageBox
from PySide6.QtCore import Qt
import os

class AddProductDialog(QDialog):
    def __init__(self, product_service, image_service, category_repo, parent=None, product=None):
        super().__init__(parent)
        self.product_service = product_service
        self.image_service = image_service
        self.category_repo = category_repo
        self.product = product
        self.setWindowTitle("Add / Edit Product")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Product Name")
        layout.addWidget(self.name)

        self.desc = QTextEdit()
        self.desc.setPlaceholderText("Description")
        layout.addWidget(self.desc)

        self.price = QDoubleSpinBox()
        self.price.setRange(0, 1000000)
        self.price.setPrefix("$")
        layout.addWidget(QLabel("Price"))
        layout.addWidget(self.price)

        self.cost = QDoubleSpinBox()
        self.cost.setRange(0, 1000000)
        self.cost.setPrefix("$")
        layout.addWidget(QLabel("Cost Price"))
        layout.addWidget(self.cost)

        self.category = QComboBox()
        cats = self.category_repo.list()
        self.category.addItem("-- None --", None)
        for c in cats:
            self.category.addItem(c.name, c.id)
        layout.addWidget(self.category)

        self.sku = QLineEdit()
        self.sku.setPlaceholderText("SKU")
        layout.addWidget(self.sku)

        self.barcode = QLineEdit()
        self.barcode.setPlaceholderText("Barcode")
        layout.addWidget(self.barcode)

        self.stock = QSpinBox()
        self.stock.setRange(0, 1000000)
        layout.addWidget(QLabel("Initial Stock"))
        layout.addWidget(self.stock)

        # Images list and upload
        self.images_list = QListWidget()
        layout.addWidget(self.images_list)

        upload_btn = QPushButton("Add Image")
        upload_btn.clicked.connect(self._add_image)
        layout.addWidget(upload_btn)

        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self._save)
        layout.addWidget(save_btn)

        if self.product:
            self._load_product()

    def _add_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select image", os.path.expanduser("~"), "Images (*.png *.jpg *.jpeg)")
        if path:
            item = QListWidgetItem(path)
            self.images_list.addItem(item)

    def _load_product(self):
        p = self.product
        self.name.setText(p.name)
        self.desc.setPlainText(p.description or "")
        self.price.setValue(p.price or 0)
        self.cost.setValue(getattr(p, 'cost_price', 0) or 0)
        if p.category_id:
            idx = self.category.findData(p.category_id)
            if idx >= 0:
                self.category.setCurrentIndex(idx)
        self.sku.setText(p.sku or "")
        self.barcode.setText(getattr(p, 'barcode', '') or '')
        inv = getattr(p, 'inventory', None)
        if inv:
            self.stock.setValue(inv.quantity)
        for img in getattr(p, 'images', []):
            self.images_list.addItem(img.file_path)

    def _save(self):
        data = {
            'name': self.name.text().strip(),
            'description': self.desc.toPlainText().strip(),
            'price': float(self.price.value()),
            'cost_price': float(self.cost.value()),
            'category_id': self.category.currentData(),
            'sku': self.sku.text().strip() or None,
            'barcode': self.barcode.text().strip() or None,
        }
        if not data['name']:
            QMessageBox.warning(self, "Validation", "Product name is required")
            return
        try:
            if self.product:
                prod = self.product_service.update_product(self.product.id, data)
            else:
                prod = self.product_service.create_product({**data, 'stock_quantity': int(self.stock.value())})
            # images
            for i in range(self.images_list.count()):
                path = self.images_list.item(i).text()
                try:
                    self.image_service.add_image(prod.id, path)
                except Exception:
                    pass
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
        