from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel, QFrame
from PySide6.QtCore import Qt

class LoginView(QWidget):
    def __init__(self, auth_service, session_manager, main_window):
        super().__init__()
        self.auth_service = auth_service
        self.session_manager = session_manager
        self.main_window = main_window
        self.setObjectName("loginView")
        self._setup_ui()

    def _setup_ui(self):
        # Use a vertical layout with centering
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)  # remove margins to fill parent
        layout.setSpacing(0)

        # Centered container
        container = QWidget()
        container.setObjectName("loginContainer")
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(40, 40, 40, 40)
        container_layout.setSpacing(20)
        container_layout.setAlignment(Qt.AlignCenter)

        # Title
        title = QLabel("🔐 Welcome to eShop Pro")
        title.setObjectName("loginTitle")
        title.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(title)

        # Username
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Username")
        self.username_edit.setObjectName("loginInput")
        container_layout.addWidget(self.username_edit)

        # Password
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Password")
        self.password_edit.setEchoMode(QLineEdit.Password)
        self.password_edit.setObjectName("loginInput")
        container_layout.addWidget(self.password_edit)

        # Login button
        self.login_btn = QPushButton("Login")
        self.login_btn.setObjectName("loginButton")
        self.login_btn.clicked.connect(self.login)
        container_layout.addWidget(self.login_btn)

        # Register navigation
        self.register_btn = QPushButton("Create account")
        self.register_btn.setObjectName("registerButton")
        self.register_btn.clicked.connect(self._go_register)
        container_layout.addWidget(self.register_btn)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setObjectName("loginError")
        self.error_label.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(self.error_label)

        # Add container to main layout with stretch to center vertically
        layout.addStretch()
        layout.addWidget(container)
        layout.addStretch()

    def login(self):
        username = self.username_edit.text()
        password = self.password_edit.text()
        ok = self.session_manager.login(username, password)
        if ok:
            self.main_window.on_login_success()
            self.username_edit.clear()
            self.password_edit.clear()
            self.error_label.setText("")
        else:
            self.error_label.setText("❌ Invalid credentials")
            self.password_edit.clear()

    def _go_register(self):
        if hasattr(self.main_window, 'register_view'):
            self.main_window.stack.setCurrentWidget(self.main_window.register_view)