from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QSpinBox, QLabel, QHeaderView, QMessageBox, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class CartView(QWidget):
    def __init__(self, cart_service, order_service, inventory_service):
        super().__init__()
        self.cart_service = cart_service
        self.order_service = order_service
        self.inventory_service = inventory_service
        self.setObjectName("cartView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("🛒 Shopping Cart")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Cart items table
        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(6)
        self.cart_table.setHorizontalHeaderLabels([
            "Product", "Price", "Quantity", "Subtotal", "Remove", "Actions"
        ])
        self.cart_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.cart_table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.cart_table)

        # Empty cart message (initially hidden)
        self.empty_label = QLabel("🛒 Your cart is empty")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #666;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

        # Summary section
        summary_frame = QFrame()
        summary_frame.setObjectName("summaryFrame")
        summary_layout = QVBoxLayout(summary_frame)
        summary_layout.setSpacing(10)

        # Subtotal
        subtotal_layout = QHBoxLayout()
        subtotal_layout.addStretch()
        self.subtotal_label = QLabel("Subtotal: $0.00")
        self.subtotal_label.setFont(QFont().setBold(True) or QFont())
        subtotal_layout.addWidget(self.subtotal_label)
        summary_layout.addLayout(subtotal_layout)

        # Tax
        tax_layout = QHBoxLayout()
        tax_layout.addStretch()
        self.tax_label = QLabel("Tax (10%): $0.00")
        tax_layout.addWidget(self.tax_label)
        summary_layout.addLayout(tax_layout)

        # Discount
        discount_layout = QHBoxLayout()
        discount_layout.addStretch()
        self.discount_label = QLabel("Discount: $0.00")
        discount_layout.addWidget(self.discount_label)
        summary_layout.addLayout(discount_layout)

        # Total
        total_layout = QHBoxLayout()
        total_layout.addStretch()
        self.total_label = QLabel("Grand Total: $0.00")
        total_font = QFont()
        total_font.setPointSize(12)
        total_font.setBold(True)
        self.total_label.setFont(total_font)
        self.total_label.setStyleSheet("color: #2ecc71;")
        total_layout.addWidget(self.total_label)
        summary_layout.addLayout(total_layout)

        layout.addWidget(summary_frame)

        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        continue_btn = QPushButton("← Continue Shopping")
        continue_btn.clicked.connect(self.continue_shopping)
        button_layout.addWidget(continue_btn)

        empty_cart_btn = QPushButton("Clear Cart")
        empty_cart_btn.clicked.connect(self.clear_cart)
        button_layout.addWidget(empty_cart_btn)

        button_layout.addStretch()

        self.checkout_btn = QPushButton("Checkout →")
        self.checkout_btn.setObjectName("checkoutButton")
        self.checkout_btn.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold;")
        self.checkout_btn.clicked.connect(self.checkout)
        button_layout.addWidget(self.checkout_btn)

        layout.addLayout(button_layout)

    def load_cart(self):
        """Load cart items from cart service."""
        try:
            if hasattr(self.cart_service, 'get_cart_items'):
                items = self.cart_service.get_cart_items()
            else:
                items = []

            self.cart_table.setRowCount(0)

            if not items:
                self.empty_label.setVisible(True)
                self.cart_table.setVisible(False)
                self.update_summary(0, 0, 0)
                return

            self.empty_label.setVisible(False)
            self.cart_table.setVisible(True)

            subtotal = 0
            for idx, item in enumerate(items):
                self.cart_table.insertRow(idx)

                # Product name
                product_name = getattr(item, 'product_name', 'Unknown')
                self.cart_table.setItem(idx, 0, QTableWidgetItem(str(product_name)))

                # Price
                price = float(getattr(item, 'price', 0))
                self.cart_table.setItem(idx, 1, QTableWidgetItem(f"${price:.2f}"))

                # Quantity
                qty_spinbox = QSpinBox()
                qty_spinbox.setValue(getattr(item, 'quantity', 1))
                qty_spinbox.setMinimum(1)
                qty_spinbox.valueChanged.connect(lambda val, i=idx, item=item: self.on_quantity_changed(i, val, item))
                self.cart_table.setCellWidget(idx, 2, qty_spinbox)

                # Subtotal
                item_subtotal = price * qty_spinbox.value()
                self.cart_table.setItem(idx, 3, QTableWidgetItem(f"${item_subtotal:.2f}"))

                # Remove button
                remove_btn = QPushButton("Remove")
                remove_btn.clicked.connect(lambda checked=False, i=idx, item=item: self.remove_item(i, item))
                self.cart_table.setCellWidget(idx, 4, remove_btn)

                subtotal += item_subtotal

            self.update_summary(subtotal, 0, 0)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load cart: {str(e)}")

    def on_quantity_changed(self, row, value, item=None):
        """Update item subtotal when quantity changes."""
        price_item = self.cart_table.item(row, 1)
        if price_item:
            price = float(price_item.text().replace('$', ''))
            new_subtotal = price * value
            self.cart_table.setItem(row, 3, QTableWidgetItem(f"${new_subtotal:.2f}"))
            # Update in database
            if item and hasattr(self.cart_service, 'update_item'):
                try:
                    self.cart_service.update_item(item.id, value)
                except Exception:
                    pass
            self.recalculate_summary()

    def recalculate_summary(self):
        """Recalculate totals from table."""
        subtotal = 0
        for row in range(self.cart_table.rowCount()):
            subtotal_item = self.cart_table.item(row, 3)
            if subtotal_item:
                subtotal += float(subtotal_item.text().replace('$', ''))
        self.update_summary(subtotal, 0, 0)

    def update_summary(self, subtotal, discount, tax_rate=0.10):
        """Update summary labels."""
        tax = subtotal * tax_rate
        total = subtotal + tax - discount

        self.subtotal_label.setText(f"Subtotal: ${subtotal:.2f}")
        self.tax_label.setText(f"Tax ({int(tax_rate*100)}%): ${tax:.2f}")
        self.discount_label.setText(f"Discount: ${discount:.2f}")
        self.total_label.setText(f"Grand Total: ${total:.2f}")

    def remove_item(self, row, item=None):
        """Remove item from cart."""
        # Remove from database
        if item and hasattr(self.cart_service, 'remove_item'):
            try:
                self.cart_service.remove_item(item.id)
            except Exception:
                pass
        self.cart_table.removeRow(row)
        if self.cart_table.rowCount() == 0:
            self.empty_label.setVisible(True)
            self.cart_table.setVisible(False)
        else:
            self.recalculate_summary()

    def clear_cart(self):
        """Clear entire cart."""
        reply = QMessageBox.question(
            self, "Clear Cart",
            "Are you sure you want to clear your cart?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.cart_table.setRowCount(0)
            self.empty_label.setVisible(True)
            self.cart_table.setVisible(False)
            self.update_summary(0, 0, 0)

    def continue_shopping(self):
        """Return to products page."""
        if hasattr(self.parent(), 'show_catalog'):
            self.parent().show_catalog()

    def checkout(self):
        """Proceed to checkout."""
        if self.cart_table.rowCount() == 0:
            QMessageBox.warning(self, "Empty Cart", "Your cart is empty. Add items before checking out.")
            return

        # TODO: Implement checkout flow
        QMessageBox.information(self, "Checkout", "Checkout flow coming soon.")
