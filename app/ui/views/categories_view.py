from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QLineEdit, QDialog, QHeaderView, QMessageBox, QInputDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from app.ui.utils.table_utils import setup_table_header, create_action_widget


class CategoriesView(QWidget):
    def __init__(self, product_service):
        super().__init__()
        self.product_service = product_service
        self.setObjectName("categoriesView")
        self._setup_ui()
        self.load_categories()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("📁 Categories Management")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Search and Add button
        toolbar = QHBoxLayout()
        toolbar.setSpacing(10)

        search_label = QLabel("Search:")
        toolbar.addWidget(search_label)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Category name...")
        self.search_edit.setMaximumWidth(300)
        self.search_edit.textChanged.connect(self.load_categories)
        toolbar.addWidget(self.search_edit)

        toolbar.addStretch()

        add_btn = QPushButton("+ Add Category")
        add_btn.setObjectName("primaryButton")
        add_btn.setMinimumHeight(40)
        add_btn.clicked.connect(self.add_category)
        toolbar.addWidget(add_btn)

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.setObjectName("secondaryButton")
        refresh_btn.setMinimumHeight(40)
        refresh_btn.clicked.connect(self.load_categories)
        toolbar.addWidget(refresh_btn)

        layout.addLayout(toolbar)

        # Categories table
        self.categories_table = QTableWidget(0, 5)
        self.categories_table.setObjectName("dataTable")
        setup_table_header(
            self.categories_table,
            ["ID", "Category Name", "Product Count", "Edit", "Delete"],
            action_col_index=3
        )
        layout.addWidget(self.categories_table)

        # Empty state
        self.empty_label = QLabel("📁 No categories found")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #999;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

    def load_categories(self):
        """Load all categories with proper filtering."""
        try:
            categories = []
            if hasattr(self.product_service, 'category_repo'):
                if hasattr(self.product_service.category_repo, 'get_all'):
                    categories = self.product_service.category_repo.get_all()
                elif hasattr(self.product_service.category_repo, 'list'):
                    categories = self.product_service.category_repo.list()

            search_term = self.search_edit.text().lower()
            filtered = [c for c in categories if search_term in getattr(c, 'name', '').lower()]

            self.categories_table.setRowCount(0)

            if not filtered:
                self.empty_label.setVisible(True)
                self.categories_table.setVisible(False)
                return

            self.empty_label.setVisible(False)
            self.categories_table.setVisible(True)

            for idx, category in enumerate(filtered):
                self.categories_table.insertRow(idx)

                # ID
                cat_id = getattr(category, 'id', '')
                self.categories_table.setItem(idx, 0, QTableWidgetItem(str(cat_id)))

                # Category name
                cat_name = getattr(category, 'name', '')
                self.categories_table.setItem(idx, 1, QTableWidgetItem(str(cat_name)))

                # Product count
                product_count = len(getattr(category, 'products', []))
                self.categories_table.setItem(idx, 2, QTableWidgetItem(str(product_count)))

                # Actions (Edit and Delete)
                action_widget, buttons = create_action_widget([
                    ("Edit", lambda checked=False, c=category: self.edit_category(c)),
                    ("Delete", lambda checked=False, c=category: self.delete_category(c))
                ])
                
                # Style delete button
                buttons["Delete"].setStyleSheet("background-color: #f44336; color: white;")
                self.categories_table.setCellWidget(idx, 3, action_widget)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load categories: {str(e)}")

    def add_category(self):
        """Add new category."""
        name, ok = QInputDialog.getText(self, "Add Category", "Category name:")
        if ok and name:
            try:
                if hasattr(self.product_service, 'category_repo'):
                    if hasattr(self.product_service.category_repo, 'add'):
                        from app.models.category import Category
                        category = Category(name=name)
                        self.product_service.category_repo.add(category)
                        QMessageBox.information(self, "Success", f"Category '{name}' added successfully!")
                        self.load_categories()
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to add category: {str(e)}")

    def edit_category(self, category):
        """Edit category."""
        current_name = getattr(category, 'name', '')
        new_name, ok = QInputDialog.getText(self, "Edit Category", "Category name:", text=current_name)
        if ok and new_name:
            try:
                category.name = new_name
                if hasattr(self.product_service, 'category_repo'):
                    if hasattr(self.product_service.category_repo, 'update'):
                        self.product_service.category_repo.update(category)
                        QMessageBox.information(self, "Success", "Category updated successfully!")
                        self.load_categories()
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to update category: {str(e)}")

    def delete_category(self, category):
        """Delete category with confirmation."""
        cat_name = getattr(category, 'name', 'Unknown')
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete '{cat_name}'?\nThis action cannot be undone.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                if hasattr(self.product_service, 'category_repo'):
                    if hasattr(self.product_service.category_repo, 'delete'):
                        cat_id = getattr(category, 'id', None)
                        self.product_service.category_repo.delete(category)
                        QMessageBox.information(self, "Success", "Category deleted successfully!")
                        self.load_categories()
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to delete category: {str(e)}")
