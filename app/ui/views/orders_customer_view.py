from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class OrdersCustomerView(QWidget):
    def __init__(self, order_service, session_manager):
        super().__init__()
        self.order_service = order_service
        self.session_manager = session_manager
        self.setObjectName("ordersCustomerView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("📋 My Orders")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Orders table
        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(6)
        self.orders_table.setHorizontalHeaderLabels([
            "Order ID", "Date", "Status", "Total Amount", "View Details", "Download Invoice"
        ])
        self.orders_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.orders_table)

        # Empty state
        self.empty_label = QLabel("📋 No orders yet. Start shopping!")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #666;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_orders)
        button_layout.addWidget(refresh_btn)

        continue_btn = QPushButton("← Continue Shopping")
        continue_btn.clicked.connect(self.continue_shopping)
        button_layout.addWidget(continue_btn)

        layout.addLayout(button_layout)

    def load_orders(self):
        """Load customer's orders."""
        try:
            user = self.session_manager.get_current_user()
            if not user:
                return

            if hasattr(self.order_service, 'get_orders_by_user'):
                orders = self.order_service.get_orders_by_user(user.id)
            else:
                orders = []

            self.orders_table.setRowCount(0)

            if not orders:
                self.empty_label.setVisible(True)
                self.orders_table.setVisible(False)
                return

            self.empty_label.setVisible(False)
            self.orders_table.setVisible(True)

            for idx, order in enumerate(orders):
                self.orders_table.insertRow(idx)

                order_id = getattr(order, 'id', '')
                self.orders_table.setItem(idx, 0, QTableWidgetItem(str(order_id)))

                date = getattr(order, 'created_at', '')
                self.orders_table.setItem(idx, 1, QTableWidgetItem(str(date)))

                status = getattr(order, 'status', 'Unknown')
                self.orders_table.setItem(idx, 2, QTableWidgetItem(status))

                total = getattr(order, 'total_amount', 0)
                self.orders_table.setItem(idx, 3, QTableWidgetItem(f"${float(total):.2f}"))

                view_btn = QPushButton("View")
                view_btn.clicked.connect(lambda checked, o=order: self.view_order_details(o))
                self.orders_table.setCellWidget(idx, 4, view_btn)

                invoice_btn = QPushButton("📄 Invoice")
                invoice_btn.clicked.connect(lambda checked, o=order: self.download_invoice(o))
                self.orders_table.setCellWidget(idx, 5, invoice_btn)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load orders: {str(e)}")

    def view_order_details(self, order):
        """View order details."""
        order_id = getattr(order, 'id', '')
        QMessageBox.information(self, "Order Details", f"Order #{order_id} details view coming soon.")

    def download_invoice(self, order):
        """Download invoice for order."""
        order_id = getattr(order, 'id', '')
        QMessageBox.information(self, "Invoice", f"Downloading invoice for Order #{order_id}...")

    def continue_shopping(self):
        """Return to products."""
        if hasattr(self.parent(), 'show_catalog'):
            self.parent().show_catalog()
