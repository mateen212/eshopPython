from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QLineEdit, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class CustomersView(QWidget):
    def __init__(self, user_repo):
        super().__init__()
        self.user_repo = user_repo
        self.setObjectName("customersView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("👥 Customers Management")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Search
        search_layout = QHBoxLayout()
        search_layout.setSpacing(10)

        search_label = QLabel("Search:")
        search_layout.addWidget(search_label)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Name, email, phone...")
        self.search_edit.textChanged.connect(self.load_customers)
        search_layout.addWidget(self.search_edit)

        search_layout.addStretch()

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_customers)
        search_layout.addWidget(refresh_btn)

        layout.addLayout(search_layout)

        # Customers table
        self.customers_table = QTableWidget()
        self.customers_table.setColumnCount(7)
        self.customers_table.setHorizontalHeaderLabels([
            "ID", "Name", "Email", "Phone", "Registration Date", "Orders", "Details"
        ])
        self.customers_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.customers_table)

        # Empty state
        self.empty_label = QLabel("👥 No customers yet")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #666;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

    def load_customers(self):
        """Load all customers."""
        try:
            if hasattr(self.user_repo, 'get_all'):
                users = self.user_repo.get_all()
            else:
                users = []

            # Filter to customers only (not admins)
            customers = [u for u in users if hasattr(u, 'role') and u.role and u.role.name == 'customer']

            search_term = self.search_edit.text().lower()
            filtered = []
            for customer in customers:
                name = getattr(customer, 'full_name', '').lower() or getattr(customer, 'username', '').lower()
                email = getattr(customer, 'email', '').lower()
                phone = getattr(customer, 'phone', '').lower() or ''
                if search_term in name or search_term in email or search_term in phone:
                    filtered.append(customer)

            self.customers_table.setRowCount(0)

            if not filtered:
                self.empty_label.setVisible(True)
                self.customers_table.setVisible(False)
                return

            self.empty_label.setVisible(False)
            self.customers_table.setVisible(True)

            for idx, customer in enumerate(filtered):
                self.customers_table.insertRow(idx)

                customer_id = getattr(customer, 'id', '')
                self.customers_table.setItem(idx, 0, QTableWidgetItem(str(customer_id)))

                name = getattr(customer, 'full_name', '') or getattr(customer, 'username', '')
                self.customers_table.setItem(idx, 1, QTableWidgetItem(str(name)))

                email = getattr(customer, 'email', '')
                self.customers_table.setItem(idx, 2, QTableWidgetItem(str(email)))

                phone = getattr(customer, 'phone', '') or 'N/A'
                self.customers_table.setItem(idx, 3, QTableWidgetItem(str(phone)))

                reg_date = getattr(customer, 'created_at', '')
                self.customers_table.setItem(idx, 4, QTableWidgetItem(str(reg_date)))

                order_count = len(getattr(customer, 'orders', []))
                self.customers_table.setItem(idx, 5, QTableWidgetItem(str(order_count)))

                details_btn = QPushButton("View")
                details_btn.clicked.connect(lambda checked, c=customer: self.view_customer_details(c))
                self.customers_table.setCellWidget(idx, 6, details_btn)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load customers: {str(e)}")

    def view_customer_details(self, customer):
        """View customer details."""
        name = getattr(customer, 'full_name', '') or getattr(customer, 'username', '')
        email = getattr(customer, 'email', '')
        phone = getattr(customer, 'phone', 'N/A')
        orders = getattr(customer, 'orders', [])
        reg_date = getattr(customer, 'created_at', '')

        msg = f"Customer: {name}\n"
        msg += f"Email: {email}\n"
        msg += f"Phone: {phone}\n"
        msg += f"Registered: {reg_date}\n"
        msg += f"Total Orders: {len(orders)}\n"
        msg += "\nOrder management coming soon."

        QMessageBox.information(self, "Customer Details", msg)
