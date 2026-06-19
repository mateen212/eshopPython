from PySide6.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout, QInputDialog, QMessageBox, QLabel, QHeaderView
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from app.ui.utils.table_utils import setup_table_header, create_action_widget

class InventoryView(QWidget):
    def __init__(self, inventory_service, product_repo):
        super().__init__()
        self.inventory_service = inventory_service
        self.product_repo = product_repo
        self._setup_ui()
        self.load_inventory()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("📦 Inventory Management")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Toolbar
        toolbar = QHBoxLayout()
        toolbar.setSpacing(10)
        refresh = QPushButton("🔄 Refresh")
        refresh.setObjectName("secondaryButton")
        refresh.setMinimumHeight(40)
        refresh.clicked.connect(self.load_inventory)
        toolbar.addWidget(refresh)
        toolbar.addStretch()
        layout.addLayout(toolbar)

        # Table
        self.table = QTableWidget(0, 5)
        self.table.setObjectName("dataTable")
        setup_table_header(
            self.table,
            ["Product", "Current Stock", "Min Stock", "Status", "Actions"],
            action_col_index=4
        )
        layout.addWidget(self.table)

    def load_inventory(self):
        """Load inventory and refresh table."""
        try:
            invs = self.inventory_service.inventory_repo.list()
            self.table.setRowCount(0)
            
            for inv in invs:
                p = self.product_repo.get(inv.product_id)
                row = self.table.rowCount()
                self.table.insertRow(row)
                
                # Product name
                self.table.setItem(row, 0, QTableWidgetItem(p.name if p else "(deleted)"))
                
                # Current stock
                self.table.setItem(row, 1, QTableWidgetItem(str(inv.quantity)))
                
                # Min stock threshold
                self.table.setItem(row, 2, QTableWidgetItem(str(inv.low_stock_threshold)))
                
                # Status
                status = "OK"
                status_color = "#4caf50"  # Green
                if inv.quantity <= inv.low_stock_threshold:
                    status = "⚠️ LOW STOCK"
                    status_color = "#ff9800"  # Orange
                status_item = QTableWidgetItem(status)
                self.table.setItem(row, 3, status_item)
                
                # Actions
                action_widget, buttons = create_action_widget([
                    ("Add", lambda checked=False, pid=inv.product_id: self._add_stock(pid)),
                    ("Reduce", lambda checked=False, pid=inv.product_id: self._reduce_stock(pid)),
                    ("Adjust", lambda checked=False, pid=inv.product_id: self._adjust_stock(pid))
                ])
                self.table.setCellWidget(row, 4, action_widget)
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load inventory: {str(e)}")

    def _add_stock(self, product_id: int):
        """Add stock to inventory."""
        qty, ok = QInputDialog.getInt(self, "Add Stock", "Quantity to add:", 1, 1, 100000)
        if ok:
            try:
                self.inventory_service.add_stock(product_id, qty, reason="manual_add")
                self.load_inventory()
                QMessageBox.information(self, "Success", f"Added {qty} units to stock")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to add stock: {str(e)}")

    def _reduce_stock(self, product_id: int):
        """Reduce stock from inventory."""
        qty, ok = QInputDialog.getInt(self, "Reduce Stock", "Quantity to reduce:", 1, 1, 100000)
        if ok:
            try:
                current = self.inventory_service.get_inventory(product_id)
                new_qty = max(0, current.quantity - qty)
                self.inventory_service.update_quantity(product_id, new_qty, reason="manual_reduce")
                self.load_inventory()
                QMessageBox.information(self, "Success", f"Reduced stock by {qty} units")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to reduce stock: {str(e)}")

    def _adjust_stock(self, product_id: int):
        """Adjust stock to a specific quantity."""
        qty, ok = QInputDialog.getInt(self, "Adjust Stock", "Set new stock quantity:", 0, 0, 100000)
        if ok:
            try:
                self.inventory_service.update_quantity(product_id, qty, reason="manual_adjust")
                self.load_inventory()
                QMessageBox.information(self, "Success", f"Stock adjusted to {qty} units")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to adjust stock: {str(e)}")