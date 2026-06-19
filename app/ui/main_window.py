from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QStackedWidget, QPushButton, QLabel, QFrame, QApplication
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, QSettings, QRect
from app.ui.views import (
    CatalogView, CartView, OrdersView, DashboardView,
    SettingsView, LoginView
)
from app.ui.widgets.title_bar import TitleBar
from app.settings import settings


class MainWindow(QMainWindow):
    def __init__(self, services, session_manager):
        super().__init__()
        self.services = services
        self.session_manager = session_manager
        self.setWindowTitle("eShop Pro")
        self.resize(1200, 700)
        self.setMinimumSize(1024, 700)
        self.setMaximumSize(1600, 1000)
        self.setWindowFlags(Qt.Window | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        
        # Center window on screen
        self._center_on_screen()

        self.current_user = None
        self._setup_ui()
        self._apply_theme()

    def _center_on_screen(self):
        """Center window on screen."""
        screen_geometry = QApplication.primaryScreen().geometry()
        window_geometry = self.frameGeometry()
        center_x = (screen_geometry.width() - window_geometry.width()) // 2
        center_y = (screen_geometry.height() - window_geometry.height()) // 2
        self.move(max(0, center_x), max(0, center_y))

    def _setup_ui(self):
        """Setup main UI with role-based navigation."""
        central = QWidget()
        central.setObjectName("centralWidget")
        
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---- SIDEBARS (both admin and customer, will be toggled) ----
        self.admin_sidebar = self._create_admin_sidebar()
        self.customer_sidebar = self._create_customer_sidebar()

        main_layout.addWidget(self.admin_sidebar)
        main_layout.addWidget(self.customer_sidebar)

        # ---- MAIN CONTENT ----
        self.content_wrapper = QWidget()
        content_layout = QVBoxLayout(self.content_wrapper)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Title bar
        self.title_bar = TitleBar(self, app_name=settings.app_name)
        content_layout.addWidget(self.title_bar)

        # Page header
        self.header = QWidget()
        self.header.setObjectName("header")
        self.header.setMaximumHeight(60)
        header_layout = QHBoxLayout(self.header)
        header_layout.setContentsMargins(20, 10, 20, 10)
        header_layout.setSpacing(0)

        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("pageTitle")
        header_layout.addWidget(self.page_title)
        header_layout.addStretch()

        self.user_label = QLabel("👤 Guest")
        self.user_label.setObjectName("userLabel")
        header_layout.addWidget(self.user_label)
        content_layout.addWidget(self.header)

        # ---- STACKED WIDGET (all views) ----
        self.stack = QStackedWidget()
        self.stack.setObjectName("stackedPages")
        self.stack.setContentsMargins(0, 0, 0, 0)
        self.stack.setMinimumHeight(400)  # Ensure minimum height

        # Initialize all views
        self.login_view = LoginView(self.services['auth'], self.session_manager, self)
        self.register_view = __import__('app.ui.views.register_view', fromlist=['RegisterView']).RegisterView(
            self.services['auth'], self.session_manager, self)

        # Admin views
        self.admin_dashboard_view = DashboardView(self.services['analytics'])
        from app.ui.views.products_view import ProductsView
        self.admin_products_view = ProductsView(
            self.services['product'], 
            self.services['image'], 
            self.services['product'].category_repo
        )
        from app.ui.views.categories_view import CategoriesView
        self.categories_view = CategoriesView(self.services['product'])
        from app.ui.views.inventory_view import InventoryView
        self.inventory_view = InventoryView(
            self.services['inventory'], 
            self.services['product'].product_repo
        )
        from app.ui.views.orders_admin_view import OrdersAdminView
        self.orders_admin_view = OrdersAdminView(self.services['order'])
        from app.ui.views.customers_view import CustomersView
        self.customers_view = CustomersView(self.services['auth'].user_repo)
        from app.ui.views.notifications_view import NotificationsView
        self.notifications_view = NotificationsView(
            self.services['notification'], 
            self.session_manager, 
            self
        )
        from app.ui.views.backup_view import BackupView
        self.backup_view = BackupView(self.services.get('backup'))
        self.admin_settings_view = SettingsView()

        # Customer views
        self.catalog_view = CatalogView(self.services['product'], self.services['cart'], self.session_manager)
        from app.ui.views.cart_view import CartView
        self.customer_cart_view = CartView(
            self.services['cart'], 
            self.services['order'],
            self.services['inventory']
        )
        from app.ui.views.orders_customer_view import OrdersCustomerView
        self.orders_customer_view = OrdersCustomerView(self.services['order'], self.session_manager)
        from app.ui.views.profile_view import ProfileView
        self.profile_view = ProfileView(self.session_manager, self.services['auth'])
        self.customer_settings_view = SettingsView()

        # Add all views to stack
        self.stack.addWidget(self.login_view)              # 0
        self.stack.addWidget(self.register_view)           # 1
        self.stack.addWidget(self.admin_dashboard_view)    # 2 (admin)
        self.stack.addWidget(self.admin_products_view)     # 3 (admin)
        self.stack.addWidget(self.categories_view)         # 4 (admin)
        self.stack.addWidget(self.inventory_view)          # 5 (admin)
        self.stack.addWidget(self.orders_admin_view)       # 6 (admin)
        self.stack.addWidget(self.customers_view)          # 7 (admin)
        self.stack.addWidget(self.notifications_view)      # 8 (admin)
        self.stack.addWidget(self.backup_view)             # 9 (admin)
        self.stack.addWidget(self.admin_settings_view)     # 10 (admin)
        self.stack.addWidget(self.catalog_view)            # 11 (customer)
        self.stack.addWidget(self.customer_cart_view)      # 12 (customer)
        self.stack.addWidget(self.orders_customer_view)    # 13 (customer)
        self.stack.addWidget(self.profile_view)            # 14 (customer)
        self.stack.addWidget(self.customer_settings_view)  # 15 (customer)

        content_layout.addWidget(self.stack)

        main_layout.addWidget(self.content_wrapper)
        self.setCentralWidget(central)

        self.stack.setCurrentWidget(self.login_view)
        self.update_nav_visibility(False)

    def _create_admin_sidebar(self):
        """Create admin sidebar with admin-only items."""
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(240)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 30, 20, 30)
        layout.setSpacing(10)

        brand = QLabel("🛒 eShop Pro")
        brand.setObjectName("brandLabel")
        brand.setAlignment(Qt.AlignCenter)
        layout.addWidget(brand)
        layout.addSpacing(20)

        self.admin_nav_buttons = []
        admin_items = [
            ("📊 Dashboard", self.show_admin_dashboard),
            ("📦 Products", self.show_admin_products),
            ("📁 Categories", self.show_categories),
            ("📦 Inventory", self.show_inventory),
            ("📋 Orders", self.show_orders_admin),
            ("👥 Customers", self.show_customers),
            ("🔔 Notifications", self.show_notifications),
            ("⚙️ Settings", self.show_admin_settings),
            ("💾 Backup", self.show_backup),
            ("🚪 Logout", self.logout),
        ]

        for text, callback in admin_items:
            btn = QPushButton(text)
            btn.setObjectName("navButton")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(callback)
            layout.addWidget(btn)
            self.admin_nav_buttons.append(btn)

        layout.addStretch()

        theme_btn = QPushButton("🌓 Toggle Theme")
        theme_btn.setObjectName("themeButton")
        theme_btn.clicked.connect(self.toggle_theme)
        layout.addWidget(theme_btn)

        sidebar.setVisible(False)  # Hidden by default
        return sidebar

    def _create_customer_sidebar(self):
        """Create customer sidebar with customer-only items."""
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(240)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 30, 20, 30)
        layout.setSpacing(10)

        brand = QLabel("🛒 eShop Pro")
        brand.setObjectName("brandLabel")
        brand.setAlignment(Qt.AlignCenter)
        layout.addWidget(brand)
        layout.addSpacing(20)

        self.customer_nav_buttons = []
        customer_items = [
            ("🏠 Home", self.show_customer_home),
            ("📦 Products", self.show_catalog),
            ("🛒 Cart", self.show_customer_cart),
            ("📋 My Orders", self.show_orders_customer),
            ("👤 Profile", self.show_profile),
            ("⚙️ Settings", self.show_customer_settings),
            ("🚪 Logout", self.logout),
        ]

        for text, callback in customer_items:
            btn = QPushButton(text)
            btn.setObjectName("navButton")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(callback)
            layout.addWidget(btn)
            self.customer_nav_buttons.append(btn)

        layout.addStretch()

        theme_btn = QPushButton("🌓 Toggle Theme")
        theme_btn.setObjectName("themeButton")
        theme_btn.clicked.connect(self.toggle_theme)
        layout.addWidget(theme_btn)

        sidebar.setVisible(False)  # Hidden by default
        return sidebar

    def update_nav_visibility(self, logged_in):
        """Update navigation based on login state and user role."""
        if logged_in and self.current_user:
            is_admin = self.session_manager.is_admin()
            self.admin_sidebar.setVisible(is_admin)
            self.customer_sidebar.setVisible(not is_admin)
            user_display = self.current_user.full_name or self.current_user.username
            self.user_label.setText(f"👤 {user_display}")
        else:
            self.admin_sidebar.setVisible(False)
            self.customer_sidebar.setVisible(False)
            self.user_label.setText("👤 Guest")
        self.page_title.setText("Dashboard" if logged_in else "Login")

    # ---- AUTHENTICATION ----
    def on_login_success(self):
        """Called after successful login."""
        self.current_user = self.session_manager.get_current_user()
        self.update_nav_visibility(True)
        if self.session_manager.is_admin():
            self.show_admin_dashboard()
        else:
            self.show_customer_home()

    def logout(self):
        """Logout and return to login view."""
        self.session_manager.logout()
        self.current_user = None
        self.show_login()

    def show_login(self):
        """Show login view."""
        self.stack.setCurrentWidget(self.login_view)
        self.update_nav_visibility(False)

    # ---- ADMIN VIEWS ----
    def show_admin_dashboard(self):
        """Show admin dashboard."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.admin_dashboard_view)
            self.page_title.setText("📊 Dashboard")
            if hasattr(self.admin_dashboard_view, 'refresh'):
                self.admin_dashboard_view.refresh()

    def show_admin_products(self):
        """Show admin products management."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.admin_products_view)
            self.page_title.setText("📦 Products")
            if hasattr(self.admin_products_view, 'load_products'):
                self.admin_products_view.load_products()

    def show_categories(self):
        """Show categories management."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.categories_view)
            self.page_title.setText("📁 Categories")
            if hasattr(self.categories_view, 'load_categories'):
                self.categories_view.load_categories()

    def show_inventory(self):
        """Show inventory management."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.inventory_view)
            self.page_title.setText("📦 Inventory")
            if hasattr(self.inventory_view, 'load_inventory'):
                self.inventory_view.load_inventory()

    def show_orders_admin(self):
        """Show admin orders management."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.orders_admin_view)
            self.page_title.setText("📋 Orders")
            if hasattr(self.orders_admin_view, 'load_orders'):
                self.orders_admin_view.load_orders()

    def show_customers(self):
        """Show customers management."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.customers_view)
            self.page_title.setText("👥 Customers")
            if hasattr(self.customers_view, 'load_customers'):
                self.customers_view.load_customers()

    def show_notifications(self):
        """Show notifications center (admin)."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.notifications_view)
            self.page_title.setText("🔔 Notifications")

    def show_backup(self):
        """Show backup options."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.backup_view)
            self.page_title.setText("💾 Backup")

    def show_admin_settings(self):
        """Show admin settings."""
        if self.current_user and self.session_manager.is_admin():
            self.stack.setCurrentWidget(self.admin_settings_view)
            self.page_title.setText("🔧 Settings")

    # ---- CUSTOMER VIEWS ----
    def show_customer_home(self):
        """Show customer home (catalog)."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.catalog_view)
            self.page_title.setText("🏠 Home")
            if hasattr(self.catalog_view, 'load_products'):
                self.catalog_view.load_products()

    def show_catalog(self):
        """Show product catalog."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.catalog_view)
            self.page_title.setText("📦 Products")
            if hasattr(self.catalog_view, 'load_products'):
                self.catalog_view.load_products()

    def show_customer_cart(self):
        """Show customer shopping cart."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.customer_cart_view)
            self.page_title.setText("🛒 Cart")
            if hasattr(self.customer_cart_view, 'load_cart'):
                self.customer_cart_view.load_cart()

    def show_orders_customer(self):
        """Show customer orders."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.orders_customer_view)
            self.page_title.setText("📋 My Orders")
            if hasattr(self.orders_customer_view, 'load_orders'):
                self.orders_customer_view.load_orders()

    def show_profile(self):
        """Show customer profile."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.profile_view)
            self.page_title.setText("👤 Profile")
            if hasattr(self.profile_view, 'load_profile'):
                self.profile_view.load_profile()

    def show_customer_settings(self):
        """Show customer settings."""
        if self.current_user and self.session_manager.is_customer():
            self.stack.setCurrentWidget(self.customer_settings_view)
            self.page_title.setText("⚙️ Settings")

    # ---- THEME ----
    def _apply_theme(self):
        """Apply theme from QSettings."""
        settings = QSettings("eShop", "Theme")
        dark = settings.value("dark", False, type=bool)
        theme_file = "app/ui/styles/dark.qss" if dark else "app/ui/styles/light.qss"
        try:
            with open(theme_file, "r") as f:
                self.setStyleSheet(f.read())
        except FileNotFoundError:
            pass

    def toggle_theme(self):
        """Toggle between light and dark theme."""
        settings = QSettings("eShop", "Theme")
        dark = not settings.value("dark", False, type=bool)
        settings.setValue("dark", dark)
        self._apply_theme()
