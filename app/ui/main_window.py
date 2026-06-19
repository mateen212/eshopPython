import sys
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QStackedWidget, QPushButton, QLabel, QFrame,
    QScrollArea, QSizePolicy, QSpacerItem
)
from PySide6.QtGui import QFont, QIcon, QAction, QPalette, QColor
from PySide6.QtCore import Qt, QSize, QSettings, QPropertyAnimation, QEasingCurve
from app.ui.views import (
    CatalogView, CartView, OrdersView, DashboardView,
    SettingsView, LoginView
)

class MainWindow(QMainWindow):
    def __init__(self, services, session_manager):
        super().__init__()
        self.services = services
        self.session_manager = session_manager
        self.setWindowTitle("eShop Pro")
        self.resize(1400, 900)
        self.setMinimumSize(1024, 700)

        # --- FIX: Enable maximize button ---
        self.setWindowFlags(Qt.Window | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)

        self.current_user = None
        self._setup_ui()
        self._apply_theme()

    def _setup_ui(self):
        central = QWidget()
        central.setObjectName("centralWidget")
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---- SIDEBAR ----
        self.sidebar = QWidget()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(240)
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(20, 30, 20, 30)
        sidebar_layout.setSpacing(10)

        brand = QLabel("🛒 eShop Pro")
        brand.setObjectName("brandLabel")
        brand.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(brand)
        sidebar_layout.addSpacing(20)

        self.nav_buttons = []
        nav_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("📦 Catalog", self.show_catalog),
            ("🛒 Cart", self.show_cart),
            ("📋 Orders", self.show_orders),
            ("⚙️ Settings", self.show_settings),
            ("🚪 Logout", self.logout)
        ]
        for text, callback in nav_items:
            btn = QPushButton(text)
            btn.setObjectName("navButton")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(callback)
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        sidebar_layout.addStretch()

        theme_btn = QPushButton("🌓 Toggle Theme")
        theme_btn.setObjectName("themeButton")
        theme_btn.clicked.connect(self.toggle_theme)
        sidebar_layout.addWidget(theme_btn)

        main_layout.addWidget(self.sidebar)

        # ---- MAIN CONTENT ----
        self.content_wrapper = QWidget()
        content_layout = QVBoxLayout(self.content_wrapper)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.header = QWidget()
        self.header.setObjectName("header")
        header_layout = QHBoxLayout(self.header)
        header_layout.setContentsMargins(30, 15, 30, 15)
        header_layout.setSpacing(0)

        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("pageTitle")
        header_layout.addWidget(self.page_title)

        header_layout.addStretch()

        self.user_label = QLabel("👤 Guest")
        self.user_label.setObjectName("userLabel")
        header_layout.addWidget(self.user_label)

        content_layout.addWidget(self.header)

        self.stack = QStackedWidget()
        self.stack.setObjectName("stackedPages")
        self.stack.setContentsMargins(0, 0, 0, 0)

        self.login_view = LoginView(self.services['auth'], self)
        self.dashboard_view = DashboardView(self.services['analytics'])
        self.catalog_view = CatalogView(self.services['product'], self.services['cart'])
        self.cart_view = CartView(self.services['cart'], self.services['order'])
        self.orders_view = OrdersView(self.services['order'])
        self.settings_view = SettingsView()

        self.stack.addWidget(self.login_view)      # index 0
        self.stack.addWidget(self.dashboard_view)  # index 1
        self.stack.addWidget(self.catalog_view)    # index 2
        self.stack.addWidget(self.cart_view)       # index 3
        self.stack.addWidget(self.orders_view)     # index 4
        self.stack.addWidget(self.settings_view)   # index 5

        content_layout.addWidget(self.stack)

        main_layout.addWidget(self.content_wrapper)
        self.setCentralWidget(central)

        self.stack.setCurrentWidget(self.login_view)
        self.update_nav_visibility(False)

    def update_nav_visibility(self, logged_in):
        for btn in self.nav_buttons:
            btn.setVisible(logged_in)
        if logged_in:
            self.user_label.setText(f"👤 {self.current_user.full_name or self.current_user.username}")
        else:
            self.user_label.setText("👤 Guest")
        self.page_title.setText("Dashboard" if logged_in else "Login")

    def show_login(self):
        self.stack.setCurrentWidget(self.login_view)
        self.update_nav_visibility(False)

    def show_dashboard(self):
        if self.current_user:
            self.stack.setCurrentWidget(self.dashboard_view)
            self.page_title.setText("Dashboard")
            self.dashboard_view.refresh()

    def show_catalog(self):
        if self.current_user:
            self.stack.setCurrentWidget(self.catalog_view)
            self.page_title.setText("Product Catalog")
            self.catalog_view.load_products()

    def show_cart(self):
        if self.current_user:
            self.stack.setCurrentWidget(self.cart_view)
            self.page_title.setText("Shopping Cart")
            # if cart_view has refresh, call it; else just do nothing
            if hasattr(self.cart_view, 'refresh'):
                self.cart_view.refresh()

    def show_orders(self):
        if self.current_user:
            self.stack.setCurrentWidget(self.orders_view)
            self.page_title.setText("My Orders")
            if hasattr(self.orders_view, 'refresh'):
                self.orders_view.refresh()

    def show_settings(self):
        if self.current_user:
            self.stack.setCurrentWidget(self.settings_view)
            self.page_title.setText("Settings")

    def logout(self):
        self.current_user = None
        self.show_login()

    def _apply_theme(self):
        settings = QSettings("eShop", "Theme")
        dark = settings.value("dark", False, type=bool)
        theme_file = "app/ui/styles/dark.qss" if dark else "app/ui/styles/light.qss"
        try:
            with open(theme_file, "r") as f:
                self.setStyleSheet(f.read())
        except FileNotFoundError:
            pass

    def toggle_theme(self):
        settings = QSettings("eShop", "Theme")
        dark = not settings.value("dark", False, type=bool)
        settings.setValue("dark", dark)
        self._apply_theme()