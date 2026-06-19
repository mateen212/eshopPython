from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QLineEdit, QDialog, QHeaderView, QMessageBox, QInputDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class CategoriesView(QWidget):
    def __init__(self, product_service):
        super().__init__()
        self.product_service = product_service
        self.setObjectName("categoriesView")
        self._setup_ui()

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
        self.search_edit.textChanged.connect(self.load_categories)
        toolbar.addWidget(self.search_edit)

        toolbar.addStretch()

        add_btn = QPushButton("➕ Add Category")
        add_btn.clicked.connect(self.add_category)
        toolbar.addWidget(add_btn)

        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_categories)
        toolbar.addWidget(refresh_btn)

        layout.addLayout(toolbar)

        # Categories table
        self.categories_table = QTableWidget()
        self.categories_table.setColumnCount(5)
        self.categories_table.setHorizontalHeaderLabels([
            "ID", "Category Name", "Product Count", "Edit", "Delete"
        ])
        self.categories_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.categories_table)

        # Empty state
        self.empty_label = QLabel("📁 No categories yet")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("font-size: 14px; color: #666;")
        self.empty_label.setVisible(False)
        layout.addWidget(self.empty_label)

    def load_categories(self):
        """Load all categories."""
        try:
            if hasattr(self.product_service, 'category_repo'):
                if hasattr(self.product_service.category_repo, 'get_all'):
                    categories = self.product_service.category_repo.get_all()
                else:
                    categories = []
            else:
                categories = []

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

                cat_id = getattr(category, 'id', '')
                self.categories_table.setItem(idx, 0, QTableWidgetItem(str(cat_id)))

                cat_name = getattr(category, 'name', '')
                self.categories_table.setItem(idx, 1, QTableWidgetItem(str(cat_name)))

                product_count = len(getattr(category, 'products', [])) if hasattr(category, 'products') else 0
                self.categories_table.setItem(idx, 2, QTableWidgetItem(str(product_count)))

                edit_btn = QPushButton("Edit")
                edit_btn.clicked.connect(lambda checked, c=category: self.edit_category(c))
                self.categories_table.setCellWidget(idx, 3, edit_btn)

                delete_btn = QPushButton("Delete")
                delete_btn.setStyleSheet("background-color: #e74c3c; color: white;")
                delete_btn.clicked.connect(lambda checked, c=category: self.delete_category(c))
                self.categories_table.setCellWidget(idx, 4, delete_btn)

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
        """Delete category."""
        reply = QMessageBox.question(
            self, "Delete Category",
            f"Are you sure you want to delete this category?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                if hasattr(self.product_service, 'category_repo'):
                    if hasattr(self.product_service.category_repo, 'delete'):
                        self.product_service.category_repo.delete(getattr(category, 'id', None))
                        QMessageBox.information(self, "Success", "Category deleted successfully!")
                        self.load_categories()
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to delete category: {str(e)}")
