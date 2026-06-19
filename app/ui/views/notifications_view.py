from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QPushButton, QHBoxLayout, QLabel, QMessageBox
from PySide6.QtCore import Qt

class NotificationsView(QWidget):
    def __init__(self, notification_service, session_manager, parent=None):
        super().__init__(parent)
        self.notification_service = notification_service
        self.session_manager = session_manager
        self._setup_ui()
        self.load_notifications()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        header = QHBoxLayout()
        header.addWidget(QLabel("Notifications"))
        refresh = QPushButton("Refresh")
        refresh.clicked.connect(self.load_notifications)
        header.addWidget(refresh)
        layout.addLayout(header)

        self.list = QListWidget()
        layout.addWidget(self.list)

        actions = QHBoxLayout()
        mark_btn = QPushButton("Mark as read")
        mark_btn.clicked.connect(self.mark_selected_read)
        clear_btn = QPushButton("Clear all")
        clear_btn.clicked.connect(self.clear_all)
        actions.addWidget(mark_btn)
        actions.addWidget(clear_btn)
        layout.addLayout(actions)

    def load_notifications(self):
        self.list.clear()
        user = self.session_manager.get_current_user()
        if not user:
            return
        notifs = self.notification_service.get_unread(user.id)
        for n in notifs:
            item = QListWidgetItem(f"{n.title}: {n.message}")
            item.setData(Qt.UserRole, n.id)
            self.list.addItem(item)

    def mark_selected_read(self):
        item = self.list.currentItem()
        if not item:
            QMessageBox.information(self, "Info", "Select a notification")
            return
        nid = item.data(Qt.UserRole)
        self.notification_service.mark_read(nid)
        self.load_notifications()

    def clear_all(self):
        user = self.session_manager.get_current_user()
        if not user:
            return
        notifs = self.notification_service.get_unread(user.id)
        for n in notifs:
            self.notification_service.mark_read(n.id)
        self.load_notifications()
        