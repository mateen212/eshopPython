from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QLineEdit, QComboBox, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class OrdersAdminView(QWidget):
    def __init__(self, order_service):
        super().__init__()
        self.order_service = order_service
        self.setObjectName("ordersAdminView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("📋 Orders Management")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Filters
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)

        filter_layout.addWidget(QLabel("Filter by:"))

        self.status_filter = QComboBox()
        self.status_filter.addItems(["All", "Pending", "Paid", "Completed", "Cancelled"])
        self.status_filter.currentTextChanged.connect(self.load_orders)
        filter_layout.addWidget(self.status_filter)

        search_label = QLabel("Search:")
        filter_layout.addWidget(search_label)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Order ID or customer...")
        self.search_edit.textChanged.connect(self.load_orders)
        filter_layout.addWidget(self.search_edit)

        filter_layout.addStretch()

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_orders)
        filter_layout.addWidget(refresh_btn)

        layout.addLayout(filter_layout)

        # Orders table
        self.orders_table = QTableWidget()
        self.orders_table.setColumnCount(7)
        self.orders_table.setHorizontalHeaderLabels([
            "Order ID", "Customer", "Date", "Status", "Total Amount", "Actions", "Print"
        ])
        self.orders_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.orders_table)

    def load_orders(self):
        """Load all orders with filters."""
        try:
            if hasattr(self.order_service, 'get_all_orders'):
                orders = self.order_service.get_all_orders()
            else:
                orders = []

            # Apply filters
            status_filter = self.status_filter.currentText()
            search_term = self.search_edit.text().lower()

            filtered_orders = []
            for order in orders:
                status = getattr(order, 'status', '').lower()
                order_id = str(getattr(order, 'id', '')).lower()
                customer = getattr(getattr(order, 'user', None), 'full_name', '').lower() or \
                          getattr(getattr(order, 'user', None), 'email', '').lower()

                status_match = status_filter.lower() == 'all' or status_filter.lower() in status
                search_match = search_term == '' or search_term in order_id or search_term in customer

                if status_match and search_match:
                    filtered_orders.append(order)

            self.orders_table.setRowCount(0)

            for idx, order in enumerate(filtered_orders):
                self.orders_table.insertRow(idx)

                order_id = getattr(order, 'id', '')
                self.orders_table.setItem(idx, 0, QTableWidgetItem(str(order_id)))

                customer_name = getattr(getattr(order, 'user', None), 'full_name', 'Unknown')
                self.orders_table.setItem(idx, 1, QTableWidgetItem(str(customer_name)))

                date = getattr(order, 'created_at', '')
                self.orders_table.setItem(idx, 2, QTableWidgetItem(str(date)))

                status = getattr(order, 'status', 'Unknown')
                self.orders_table.setItem(idx, 3, QTableWidgetItem(status))

                total = getattr(order, 'total_amount', 0)
                self.orders_table.setItem(idx, 4, QTableWidgetItem(f"${float(total):.2f}"))

                # Action buttons
                action_btn = QPushButton("View/Edit")
                action_btn.clicked.connect(lambda checked, o=order: self.view_order(o))
                self.orders_table.setCellWidget(idx, 5, action_btn)

                print_btn = QPushButton("📄 Print")
                print_btn.clicked.connect(lambda checked, o=order: self.print_invoice(o))
                self.orders_table.setCellWidget(idx, 6, print_btn)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load orders: {str(e)}")

    def view_order(self, order):
        """View order details."""
        order_id = getattr(order, 'id', '')
        customer = getattr(getattr(order, 'user', None), 'full_name', 'Unknown')
        total = getattr(order, 'total_amount', 0)

        msg = f"Order #{order_id}\n"
        msg += f"Customer: {customer}\n"
        msg += f"Total: ${float(total):.2f}\n"
        msg += "\nOrder management coming soon."

        QMessageBox.information(self, "Order Details", msg)

    def print_invoice(self, order):
        """Print invoice for order."""
        order_id = getattr(order, 'id', '')
        QMessageBox.information(self, "Print Invoice", f"Printing invoice for Order #{order_id}...")
