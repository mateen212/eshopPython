from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PySide6.QtCore import Qt

class RegisterView(QWidget):
    def __init__(self, auth_service, session_manager, main_window):
        super().__init__()
        self.auth_service = auth_service
        self.session_manager = session_manager
        self.main_window = main_window
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(12)

        title = QLabel("Create an account")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Full name")
        layout.addWidget(self.name_edit)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Email")
        layout.addWidget(self.email_edit)

        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("Phone (optional)")
        layout.addWidget(self.phone_edit)

        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Password")
        self.password_edit.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_edit)

        self.confirm_edit = QLineEdit()
        self.confirm_edit.setPlaceholderText("Confirm password")
        self.confirm_edit.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.confirm_edit)

        self.register_btn = QPushButton("Register")
        self.register_btn.clicked.connect(self.register)
        layout.addWidget(self.register_btn)

        self.error_label = QLabel("")
        self.error_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.error_label)

    def register(self):
        name = self.name_edit.text().strip()
        email = self.email_edit.text().strip()
        phone = self.phone_edit.text().strip() or None
        pwd = self.password_edit.text()
        confirm = self.confirm_edit.text()

        if not name or not email or not pwd:
            self.error_label.setText("Please fill required fields")
            return
        if pwd != confirm:
            self.error_label.setText("Passwords do not match")
            return

        try:
            user = self.auth_service.register_user(name, email, pwd, phone)
            # auto-login
            if self.session_manager.login(email, pwd):
                self.main_window.on_login_success()
                self.name_edit.clear()
                self.email_edit.clear()
                self.phone_edit.clear()
                self.password_edit.clear()
                self.confirm_edit.clear()
                self.error_label.setText("")
            else:
                self.error_label.setText("Registration successful, but login failed")
        except Exception as e:
            self.error_label.setText(str(e))
        