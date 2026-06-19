from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QLabel, QHeaderView, QMessageBox
from PySide6.QtCore import Qt
from app.ui.widgets.add_product_dialog import AddProductDialog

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
        toolbar = QHBoxLayout()
        add_btn = QPushButton("Add Product")
        add_btn.clicked.connect(self._add_product)
        toolbar.addWidget(add_btn)
        layout.addLayout(toolbar)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Price", "Stock", "Category", "Actions"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

    def load_products(self):
        prods = self.product_service.get_all()
        self.table.setRowCount(0)
        for p in prods:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(p.id)))
            self.table.setItem(row, 1, QTableWidgetItem(p.name))
            self.table.setItem(row, 2, QTableWidgetItem(f"${p.price:.2f}"))
            stock = getattr(p, 'inventory', None)
            qty = stock.quantity if stock else 0
            self.table.setItem(row, 3, QTableWidgetItem(str(qty)))
            cat = getattr(p, 'category', None)
            self.table.setItem(row, 4, QTableWidgetItem(cat.name if cat else ""))
            # Actions
            actions = QWidget()
            act_layout = QHBoxLayout(actions)
            view_btn = QPushButton("View")
            edit_btn = QPushButton("Edit")
            del_btn = QPushButton("Delete")
            act_layout.addWidget(view_btn)
            act_layout.addWidget(edit_btn)
            act_layout.addWidget(del_btn)
            act_layout.setContentsMargins(0,0,0,0)
            self.table.setCellWidget(row, 5, actions)

            edit_btn.clicked.connect(lambda _, pid=p.id: self._edit_product(pid))
            del_btn.clicked.connect(lambda _, pid=p.id: self._delete_product(pid))

    def _add_product(self):
        dlg = AddProductDialog(self.product_service, self.image_service, self.category_repo, parent=self)
        if dlg.exec():
            self.load_products()

    def _edit_product(self, product_id: int):
        p = self.product_service.get_by_id(product_id)
        dlg = AddProductDialog(self.product_service, self.image_service, self.category_repo, parent=self, product=p)
        if dlg.exec():
            self.load_products()

    def _delete_product(self, product_id: int):
        confirm = QMessageBox.question(self, "Confirm", "Delete this product?")
        if confirm == QMessageBox.StandardButton.Yes:
            try:
                self.product_service.delete_product(product_id)
                self.load_products()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))