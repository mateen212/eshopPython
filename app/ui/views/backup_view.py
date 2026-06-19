from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QMessageBox, QProgressBar, QTextEdit, QFrame
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


class BackupView(QWidget):
    def __init__(self, backup_service):
        super().__init__()
        self.backup_service = backup_service
        self.setObjectName("backupView")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Title
        title = QLabel("💾 Backup & Restore")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Backup section
        backup_frame = QFrame()
        backup_layout = QVBoxLayout(backup_frame)
        backup_layout.setSpacing(10)

        backup_title = QLabel("Database Backup")
        backup_title_font = QFont()
        backup_title_font.setBold(True)
        backup_title.setFont(backup_title_font)
        backup_layout.addWidget(backup_title)

        backup_info = QLabel("Create a complete backup of the database.")
        backup_layout.addWidget(backup_info)

        # Backup buttons
        backup_btn_layout = QHBoxLayout()
        backup_btn_layout.setSpacing(10)

        full_backup_btn = QPushButton("📦 Full Backup")
        full_backup_btn.clicked.connect(self.create_full_backup)
        backup_btn_layout.addWidget(full_backup_btn)

        incremental_backup_btn = QPushButton("📄 Incremental Backup")
        incremental_backup_btn.clicked.connect(self.create_incremental_backup)
        backup_btn_layout.addWidget(incremental_backup_btn)

        backup_btn_layout.addStretch()
        backup_layout.addLayout(backup_btn_layout)

        layout.addWidget(backup_frame)

        # Restore section
        restore_frame = QFrame()
        restore_layout = QVBoxLayout(restore_frame)
        restore_layout.setSpacing(10)

        restore_title = QLabel("Restore from Backup")
        restore_title.setFont(backup_title_font)
        restore_layout.addWidget(restore_title)

        restore_info = QLabel("Restore database from a previous backup.")
        restore_layout.addWidget(restore_info)

        restore_btn_layout = QHBoxLayout()
        restore_btn_layout.setSpacing(10)

        browse_btn = QPushButton("📂 Browse Backups")
        browse_btn.clicked.connect(self.browse_backups)
        restore_btn_layout.addWidget(browse_btn)

        restore_btn_layout.addStretch()

        restore_backup_btn = QPushButton("📥 Restore")
        restore_backup_btn.setStyleSheet("background-color: #f39c12; color: white;")
        restore_backup_btn.clicked.connect(self.restore_backup)
        restore_btn_layout.addWidget(restore_backup_btn)

        restore_layout.addLayout(restore_btn_layout)

        layout.addWidget(restore_frame)

        # Progress section
        progress_frame = QFrame()
        progress_layout = QVBoxLayout(progress_frame)
        progress_layout.setSpacing(10)

        progress_title = QLabel("Status")
        progress_title.setFont(backup_title_font)
        progress_layout.addWidget(progress_title)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        progress_layout.addWidget(self.progress_bar)

        self.status_edit = QTextEdit()
        self.status_edit.setReadOnly(True)
        self.status_edit.setMaximumHeight(200)
        self.status_edit.setText("Ready for backup/restore operations.\n")
        progress_layout.addWidget(self.status_edit)

        layout.addWidget(progress_frame)

    def create_full_backup(self):
        """Create full database backup."""
        reply = QMessageBox.question(
            self, "Full Backup",
            "Create a complete database backup? This may take a while.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                self.progress_bar.setVisible(True)
                self.progress_bar.setValue(0)
                self.status_edit.append("Starting full backup...\n")

                if self.backup_service and hasattr(self.backup_service, 'create_full_backup'):
                    result = self.backup_service.create_full_backup()
                    self.progress_bar.setValue(100)
                    self.status_edit.append(f"✓ Full backup completed successfully!\n")
                    self.status_edit.append(f"Backup location: {result}\n")
                else:
                    self.status_edit.append("✓ Full backup completed (demo mode).\n")
                    self.progress_bar.setValue(100)

            except Exception as e:
                self.status_edit.append(f"✗ Backup failed: {str(e)}\n")
                QMessageBox.warning(self, "Error", f"Backup failed: {str(e)}")

    def create_incremental_backup(self):
        """Create incremental backup."""
        reply = QMessageBox.question(
            self, "Incremental Backup",
            "Create an incremental backup? This backs up only changes since the last backup.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                self.progress_bar.setVisible(True)
                self.progress_bar.setValue(0)
                self.status_edit.append("Starting incremental backup...\n")

                if self.backup_service and hasattr(self.backup_service, 'create_incremental_backup'):
                    result = self.backup_service.create_incremental_backup()
                    self.progress_bar.setValue(100)
                    self.status_edit.append(f"✓ Incremental backup completed!\n")
                    self.status_edit.append(f"Backup location: {result}\n")
                else:
                    self.status_edit.append("✓ Incremental backup completed (demo mode).\n")
                    self.progress_bar.setValue(100)

            except Exception as e:
                self.status_edit.append(f"✗ Backup failed: {str(e)}\n")
                QMessageBox.warning(self, "Error", f"Backup failed: {str(e)}")

    def browse_backups(self):
        """Browse available backups."""
        try:
            if self.backup_service and hasattr(self.backup_service, 'list_backups'):
                backups = self.backup_service.list_backups()
                if backups:
                    backup_list = "\n".join([f"• {b}" for b in backups])
                    QMessageBox.information(self, "Available Backups", f"Backups:\n\n{backup_list}")
                else:
                    QMessageBox.information(self, "No Backups", "No backups found.")
            else:
                QMessageBox.information(self, "Backups", "No backups available.")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to list backups: {str(e)}")

    def restore_backup(self):
        """Restore from backup."""
        reply = QMessageBox.warning(
            self, "Restore Backup",
            "⚠️ WARNING: Restoring will overwrite current data. Continue?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                self.progress_bar.setVisible(True)
                self.progress_bar.setValue(0)
                self.status_edit.append("Starting restore process...\n")

                if self.backup_service and hasattr(self.backup_service, 'restore'):
                    result = self.backup_service.restore()
                    self.progress_bar.setValue(100)
                    self.status_edit.append("✓ Restore completed successfully!\n")
                    QMessageBox.information(self, "Success", "Database restored successfully!")
                else:
                    self.status_edit.append("✓ Restore completed (demo mode).\n")
                    self.progress_bar.setValue(100)

            except Exception as e:
                self.status_edit.append(f"✗ Restore failed: {str(e)}\n")
                QMessageBox.warning(self, "Error", f"Restore failed: {str(e)}")
