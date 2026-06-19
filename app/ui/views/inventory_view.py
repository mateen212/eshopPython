from PySide6.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout, QInputDialog, QMessageBox, QLabel
from PySide6.QtCore import Qt

class InventoryView(QWidget):
    def __init__(self, inventory_service, product_repo):
        super().__init__()
        self.inventory_service = inventory_service
        self.product_repo = product_repo
        self._setup_ui()
        self.load_inventory()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        toolbar = QHBoxLayout()
        refresh = QPushButton("Refresh")
        refresh.clicked.connect(self.load_inventory)
        toolbar.addWidget(refresh)
        layout.addLayout(toolbar)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Product", "Current Stock", "Min Stock", "Status", "Actions"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

    def load_inventory(self):
        invs = self.inventory_service.inventory_repo.list()
        self.table.setRowCount(0)
        for inv in invs:
            p = self.product_repo.get(inv.product_id)
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(p.name if p else "(deleted)"))
            self.table.setItem(row, 1, QTableWidgetItem(str(inv.quantity)))
            self.table.setItem(row, 2, QTableWidgetItem(str(inv.low_stock_threshold)))
            status = "OK"
            if inv.quantity <= inv.low_stock_threshold:
                status = "LOW"
            self.table.setItem(row, 3, QTableWidgetItem(status))
            actions = QWidget()
            act_layout = QHBoxLayout(actions)
            add_btn = QPushButton("Add")
            reduce_btn = QPushButton("Reduce")
            adjust_btn = QPushButton("Adjust")
            act_layout.addWidget(add_btn)
            act_layout.addWidget(reduce_btn)
            act_layout.addWidget(adjust_btn)
            act_layout.setContentsMargins(0,0,0,0)
            self.table.setCellWidget(row, 4, actions)

            add_btn.clicked.connect(lambda _, pid=inv.product_id: self._add_stock(pid))
            reduce_btn.clicked.connect(lambda _, pid=inv.product_id: self._reduce_stock(pid))
            adjust_btn.clicked.connect(lambda _, pid=inv.product_id: self._adjust_stock(pid))

    def _add_stock(self, product_id: int):
        qty, ok = QInputDialog.getInt(self, "Add Stock", "Quantity to add:", 1, 1, 100000)
        if ok:
            try:
                self.inventory_service.add_stock(product_id, qty, reason="manual")
                self.load_inventory()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def _reduce_stock(self, product_id: int):
        qty, ok = QInputDialog.getInt(self, "Reduce Stock", "Quantity to reduce:", 1, 1, 100000)
        if ok:
            try:
                self.inventory_service.update_quantity(product_id, max(0, self.inventory_service.get_inventory(product_id).quantity - qty), reason="manual")
                self.load_inventory()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def _adjust_stock(self, product_id: int):
        qty, ok = QInputDialog.getInt(self, "Adjust Stock", "Set new stock quantity:", 0, 0, 100000)
        if ok:
            try:
                self.inventory_service.update_quantity(product_id, qty, reason="adjust")
                self.load_inventory()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))