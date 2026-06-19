from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QLabel, QHeaderView, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from app.ui.widgets.add_product_dialog import AddProductDialog
from app.ui.utils.table_utils import setup_table_header, create_action_widget

class ProductsView(QWidget):
    def __init__(self, product_service, image_service, category_repo):
        super().__init__()
        self.product_service = product_service
        self.image_service = image_service
        self.category_repo = category_repo
        self._setup_ui()
        self.load_products()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("📦 Products")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Toolbar
        toolbar = QHBoxLayout()
        toolbar.setSpacing(10)
        add_btn = QPushButton("+ Add Product")
        add_btn.setObjectName("primaryButton")
        add_btn.setMinimumHeight(40)
        add_btn.clicked.connect(self._add_product)
        toolbar.addWidget(add_btn)
        toolbar.addStretch()
        layout.addLayout(toolbar)

        # Table
        self.table = QTableWidget(0, 6)
        self.table.setObjectName("dataTable")
        setup_table_header(
            self.table,
            ["ID", "Name", "Price", "Stock", "Category", "Actions"],
            action_col_index=5
        )
        layout.addWidget(self.table)

    def load_products(self):
        """Load products and refresh table."""
        try:
            prods = self.product_service.get_all(refresh=True)
            self.table.setRowCount(0)
            
            for p in prods:
                row = self.table.rowCount()
                self.table.insertRow(row)
                
                # ID
                self.table.setItem(row, 0, QTableWidgetItem(str(p.id)))
                
                # Name
                self.table.setItem(row, 1, QTableWidgetItem(p.name))
                
                # Price
                self.table.setItem(row, 2, QTableWidgetItem(f"${p.price:.2f}"))
                
                # Stock
                stock = getattr(p, 'inventory', None)
                qty = stock.quantity if stock else 0
                self.table.setItem(row, 3, QTableWidgetItem(str(qty)))
                
                # Category (with relationship loading)
                cat = getattr(p, 'category', None)
                cat_name = cat.name if cat else "(No Category)"
                self.table.setItem(row, 4, QTableWidgetItem(cat_name))
                
                # Actions
                action_widget, buttons = create_action_widget([
                    ("View", None),
                    ("Edit", lambda checked=False, pid=p.id: self._edit_product(pid)),
                    ("Delete", lambda checked=False, pid=p.id: self._delete_product(pid))
                ])
                self.table.setCellWidget(row, 5, action_widget)
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load products: {str(e)}")

    def _add_product(self):
        dlg = AddProductDialog(self.product_service, self.image_service, self.category_repo, parent=self)
        if dlg.exec():
            self.load_products()

    def _edit_product(self, product_id: int):
        try:
            p = self.product_service.get_by_id(product_id)
            if not p:
                QMessageBox.warning(self, "Error", "Product not found")
                return
            dlg = AddProductDialog(self.product_service, self.image_service, self.category_repo, parent=self, product=p)
            if dlg.exec():
                self.load_products()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit product: {str(e)}")

    def _delete_product(self, product_id: int):
        confirm = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to delete this product?")
        if confirm == QMessageBox.StandardButton.Yes:
            try:
                self.product_service.delete_product(product_id)
                self.load_products()
                QMessageBox.information(self, "Success", "Product deleted successfully")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete product: {str(e)}")