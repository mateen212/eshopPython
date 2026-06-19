from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton, QSizePolicy
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import Qt

class TitleBar(QWidget):
    def __init__(self, parent=None, app_name: str = "eShop Pro"):
        super().__init__(parent)
        self.parent = parent
        self.app_name = app_name
        self._setup_ui()

    def _setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)

        # App icon
        icon_lbl = QLabel()
        try:
            pix = QPixmap("assets/logo.png").scaled(24, 24, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            icon_lbl.setPixmap(pix)
        except Exception:
            icon_lbl.setText("🛒")
        layout.addWidget(icon_lbl)

        # App name
        self.title = QLabel(self.app_name)
        self.title.setObjectName("titleBarTitle")
        layout.addWidget(self.title)

        layout.addStretch()

        # Notifications button
        self.notif_btn = QPushButton("🔔")
        self.notif_btn.setObjectName("titleNotifBtn")
        self.notif_btn.setFixedSize(32, 28)
        self.notif_btn.clicked.connect(self._on_notifications)
        layout.addWidget(self.notif_btn)

        # Theme toggle
        self.theme_btn = QPushButton("🌓")
        self.theme_btn.setObjectName("titleThemeBtn")
        self.theme_btn.setCursor(Qt.PointingHandCursor)
        self.theme_btn.setFixedSize(32, 28)
        self.theme_btn.clicked.connect(self._on_toggle_theme)
        layout.addWidget(self.theme_btn)

        # User avatar
        self.avatar = QLabel("👤")
        self.avatar.setObjectName("titleAvatar")
        self.avatar.setFixedSize(32, 28)
        layout.addWidget(self.avatar)

        # Minimize, Maximize, Close
        self.min_btn = QPushButton("—")
        self.min_btn.setObjectName("titleMinBtn")
        self.min_btn.setFixedSize(32, 28)
        self.min_btn.clicked.connect(self._on_minimize)
        layout.addWidget(self.min_btn)

        self.max_btn = QPushButton("▢")
        self.max_btn.setObjectName("titleMaxBtn")
        self.max_btn.setFixedSize(32, 28)
        self.max_btn.clicked.connect(self._on_maximize_restore)
        layout.addWidget(self.max_btn)

        self.close_btn = QPushButton("✕")
        self.close_btn.setObjectName("titleCloseBtn")
        self.close_btn.setFixedSize(32, 28)
        self.close_btn.clicked.connect(self._on_close)
        layout.addWidget(self.close_btn)

    def _on_toggle_theme(self):
        if self.parent and hasattr(self.parent, 'toggle_theme'):
            self.parent.toggle_theme()

    def _on_notifications(self):
        if self.parent and hasattr(self.parent, 'show_notifications'):
            self.parent.show_notifications()

    def _on_minimize(self):
        if self.parent:
            self.parent.showMinimized()

    def _on_maximize_restore(self):
        if self.parent:
            if self.parent.isMaximized():
                self.parent.showNormal()
                self.max_btn.setText("▢")
            else:
                self.parent.showMaximized()
                self.max_btn.setText("❐")

    def _on_close(self):
        if self.parent:
            self.parent.close()
        