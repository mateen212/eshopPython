from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QLineEdit, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from app.ui.utils.table_utils import setup_table_header, create_action_widget


class CustomersView(QWidget):
    def __init__(self, user_repo):
        super().__init__()
        self.user_repo = user_repo
        self.setObjectName("customersView")
        self._setup_ui()
        self.load_customers()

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
        self.search_edit.setMaximumWidth(300)
        self.search_edit.textChanged.connect(self.load_customers)
        search_layout.addWidget(self.search_edit)

        search_layout.addStretch()

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setObjectName("secondaryButton")
        refresh_btn.setMinimumHeight(40)
        refresh_btn.clicked.connect(self.load_customers)
        search_layout.addWidget(refresh_btn)

        layout.addLayout(search_layout)

        # Customers table
        self.customers_table = QTableWidget(0, 6)
        self.customers_table.setObjectName("dataTable")
        setup_table_header(
            self.customers_table,
            ["ID", "Name", "Email", "Phone", "Registered", "Actions"],
            action_col_index=5
        )
        layout.addWidget(self.customers_table)

        # Empty state
        self.empty_label = QLabel("👥 No customers found")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #999;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

    def load_customers(self):
        """Load all customers with search filtering."""
        try:
            users = []
            if hasattr(self.user_repo, 'get_all'):
                users = self.user_repo.get_all()
            elif hasattr(self.user_repo, 'list'):
                users = self.user_repo.list()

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

                # ID
                customer_id = getattr(customer, 'id', '')
                self.customers_table.setItem(idx, 0, QTableWidgetItem(str(customer_id)))

                # Name
                name = getattr(customer, 'full_name', '') or getattr(customer, 'username', '')
                self.customers_table.setItem(idx, 1, QTableWidgetItem(str(name)))

                # Email
                email = getattr(customer, 'email', '')
                self.customers_table.setItem(idx, 2, QTableWidgetItem(str(email)))

                # Phone
                phone = getattr(customer, 'phone', '') or 'N/A'
                self.customers_table.setItem(idx, 3, QTableWidgetItem(str(phone)))

                # Registration date
                reg_date = getattr(customer, 'created_at', '')
                self.customers_table.setItem(idx, 4, QTableWidgetItem(str(reg_date)))

                # Actions
                order_count = len(getattr(customer, 'orders', []))
                action_widget, buttons = create_action_widget([
                    ("View", lambda checked=False, c=customer: self.view_customer_details(c))
                ])
                self.customers_table.setCellWidget(idx, 5, action_widget)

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
