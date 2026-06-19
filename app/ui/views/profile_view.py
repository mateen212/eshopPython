from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QMessageBox, QFileDialog, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QPixmap
from PySide6.QtWidgets import QScrollArea


class ProfileView(QWidget):
    def __init__(self, session_manager, auth_service):
        super().__init__()
        self.session_manager = session_manager
        self.auth_service = auth_service
        self.setObjectName("profileView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("👤 My Profile")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Profile form
        form_frame = QFrame()
        form_layout = QVBoxLayout(form_frame)
        form_layout.setSpacing(15)

        # Avatar section
        avatar_layout = QHBoxLayout()
        avatar_layout.setSpacing(10)

        self.avatar_label = QLabel()
        self.avatar_label.setFixedSize(100, 100)
        self.avatar_label.setAlignment(Qt.AlignCenter)
        self.avatar_label.setStyleSheet("border: 2px solid #ccc; border-radius: 5px;")
        avatar_layout.addWidget(self.avatar_label)

        avatar_btn_layout = QVBoxLayout()
        upload_avatar_btn = QPushButton("Upload Avatar")
        upload_avatar_btn.clicked.connect(self.upload_avatar)
        avatar_btn_layout.addWidget(upload_avatar_btn)
        avatar_btn_layout.addStretch()

        avatar_layout.addLayout(avatar_btn_layout)
        form_layout.addLayout(avatar_layout)

        # Name
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Full Name:"))
        self.name_edit = QLineEdit()
        name_layout.addWidget(self.name_edit)
        form_layout.addLayout(name_layout)

        # Email (read-only)
        email_layout = QHBoxLayout()
        email_layout.addWidget(QLabel("Email:"))
        self.email_edit = QLineEdit()
        self.email_edit.setReadOnly(True)
        email_layout.addWidget(self.email_edit)
        form_layout.addLayout(email_layout)

        # Phone
        phone_layout = QHBoxLayout()
        phone_layout.addWidget(QLabel("Phone:"))
        self.phone_edit = QLineEdit()
        phone_layout.addWidget(self.phone_edit)
        form_layout.addLayout(phone_layout)

        # Username (read-only)
        username_layout = QHBoxLayout()
        username_layout.addWidget(QLabel("Username:"))
        self.username_edit = QLineEdit()
        self.username_edit.setReadOnly(True)
        username_layout.addWidget(self.username_edit)
        form_layout.addLayout(username_layout)

        layout.addWidget(form_frame)

        # Password section
        password_frame = QFrame()
        password_layout = QVBoxLayout(password_frame)
        password_layout.setSpacing(10)

        password_title = QLabel("Change Password")
        password_title_font = QFont()
        password_title_font.setBold(True)
        password_title.setFont(password_title_font)
        password_layout.addWidget(password_title)

        # Current password
        curr_pwd_layout = QHBoxLayout()
        curr_pwd_layout.addWidget(QLabel("Current Password:"))
        self.current_pwd_edit = QLineEdit()
        self.current_pwd_edit.setEchoMode(QLineEdit.Password)
        curr_pwd_layout.addWidget(self.current_pwd_edit)
        password_layout.addLayout(curr_pwd_layout)

        # New password
        new_pwd_layout = QHBoxLayout()
        new_pwd_layout.addWidget(QLabel("New Password:"))
        self.new_pwd_edit = QLineEdit()
        self.new_pwd_edit.setEchoMode(QLineEdit.Password)
        new_pwd_layout.addWidget(self.new_pwd_edit)
        password_layout.addLayout(new_pwd_layout)

        # Confirm password
        confirm_pwd_layout = QHBoxLayout()
        confirm_pwd_layout.addWidget(QLabel("Confirm Password:"))
        self.confirm_pwd_edit = QLineEdit()
        self.confirm_pwd_edit.setEchoMode(QLineEdit.Password)
        confirm_pwd_layout.addWidget(self.confirm_pwd_edit)
        password_layout.addLayout(confirm_pwd_layout)

        layout.addWidget(password_frame)

        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        save_btn = QPushButton("💾 Save Changes")
        save_btn.clicked.connect(self.save_profile)
        button_layout.addWidget(save_btn)

        change_pwd_btn = QPushButton("🔑 Change Password")
        change_pwd_btn.clicked.connect(self.change_password)
        button_layout.addWidget(change_pwd_btn)

        button_layout.addStretch()

        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setStyleSheet("background-color: #e74c3c; color: white;")
        logout_btn.clicked.connect(self.logout_user)
        button_layout.addWidget(logout_btn)

        layout.addLayout(button_layout)

    def load_profile(self):
        """Load current user profile."""
        user = self.session_manager.get_current_user()
        if user:
            self.name_edit.setText(getattr(user, 'full_name', ''))
            self.email_edit.setText(getattr(user, 'email', ''))
            self.phone_edit.setText(getattr(user, 'phone', '') or '')
            self.username_edit.setText(getattr(user, 'username', ''))

            # Load avatar if exists
            avatar_path = getattr(user, 'avatar', None)
            if avatar_path:
                pixmap = QPixmap(avatar_path)
                self.avatar_label.setPixmap(pixmap.scaled(100, 100, Qt.KeepAspectRatio))
            else:
                self.avatar_label.setText("📷")

    def upload_avatar(self):
        """Upload new avatar."""
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(
            self, "Select Avatar", "", "Image Files (*.png *.jpg *.jpeg *.bmp)"
        )
        if file_path:
            pixmap = QPixmap(file_path)
            self.avatar_label.setPixmap(pixmap.scaled(100, 100, Qt.KeepAspectRatio))
            QMessageBox.information(self, "Success", "Avatar uploaded successfully!")

    def save_profile(self):
        """Save profile changes."""
        try:
            user = self.session_manager.get_current_user()
            if user:
                user.full_name = self.name_edit.text()
                user.phone = self.phone_edit.text()
                # Save to database if repository exists
                QMessageBox.information(self, "Success", "Profile updated successfully!")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to save profile: {str(e)}")

    def change_password(self):
        """Change password."""
        current = self.current_pwd_edit.text()
        new_pwd = self.new_pwd_edit.text()
        confirm = self.confirm_pwd_edit.text()

        if not current or not new_pwd or not confirm:
            QMessageBox.warning(self, "Error", "All password fields are required.")
            return

        if new_pwd != confirm:
            QMessageBox.warning(self, "Error", "New passwords do not match.")
            return

        if len(new_pwd) < 6:
            QMessageBox.warning(self, "Error", "Password must be at least 6 characters.")
            return

        try:
            # Verify current password and update
            user = self.session_manager.get_current_user()
            if user and self.auth_service.verify_password(current, user.password_hash):
                user.password_hash = self.auth_service.hash_password(new_pwd)
                self.current_pwd_edit.clear()
                self.new_pwd_edit.clear()
                self.confirm_pwd_edit.clear()
                QMessageBox.information(self, "Success", "Password changed successfully!")
            else:
                QMessageBox.warning(self, "Error", "Current password is incorrect.")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to change password: {str(e)}")

    def logout_user(self):
        """Logout user."""
        reply = QMessageBox.question(
            self, "Logout",
            "Are you sure you want to logout?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if hasattr(self.parent(), 'logout'):
                self.parent().logout()
