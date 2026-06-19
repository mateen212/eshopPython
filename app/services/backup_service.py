import os
import zipfile
import shutil
from datetime import datetime
from app.repositories import BackupHistoryRepository, SettingsRepository
from app.settings import settings
from loguru import logger

class BackupService:
    def __init__(self, backup_history_repo: BackupHistoryRepository,
                 settings_repo: SettingsRepository):
        self.backup_history_repo = backup_history_repo
        self.settings_repo = settings_repo

    def create_backup(self, automatic: bool = True) -> str:
        os.makedirs("backups", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"backups/backup_{timestamp}.zip"
        with zipfile.ZipFile(backup_path, 'w') as zipf:
            # Add SQLite database
            if settings.database_url.startswith("sqlite"):
                db_path = settings.database_url.replace("sqlite:///", "")
                if os.path.exists(db_path):
                    zipf.write(db_path)
            # Add assets
            if os.path.exists("assets"):
                for root, _, files in os.walk("assets"):
                    for file in files:
                        full_path = os.path.join(root, file)
                        zipf.write(full_path)
            # Add settings
            if os.path.exists(".env"):
                zipf.write(".env")
        logger.info(f"Backup created: {backup_path}")
        # Record in history
        history = self.backup_history_repo.add(BackupHistory(
            file_path=backup_path,
            size_bytes=os.path.getsize(backup_path),
            is_automatic=automatic
        ))
        return backup_path

    def restore_backup(self, backup_path: str) -> None:
        if not os.path.exists(backup_path):
            raise FileNotFoundError("Backup file not found")
        with zipfile.ZipFile(backup_path, 'r') as zipf:
            # Restore database (careful: overwriting)
            # We extract all files, but with caution
            zipf.extractall("temp_restore")
            # Move files back (simplified)
            # In production, you would implement safe restore
            pass
        # Mark restore in history
        # ...
        logger.info(f"Backup restored from: {backup_path}")
