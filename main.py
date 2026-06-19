#!/usr/bin/env python3
import sys
import os
from pathlib import Path
from loguru import logger
from PySide6.QtWidgets import QApplication

# Add app directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app.settings import settings
from app.database.engine import init_db
from app.database.session import SessionLocal

# Repositories
from app.repositories import (
    UserRepository,
    RoleRepository,
    CategoryRepository,
    ProductRepository,
    ProductImageRepository,
    CartRepository,
    CartItemRepository,
    OrderRepository,
    OrderItemRepository,
    InventoryRepository,
    InventoryHistoryRepository,
    InvoiceRepository,
    NotificationRepository,
    SettingsRepository,
    BackupHistoryRepository,
)

# Services
from app.services import (
    AuthService,
    ProductService,
    CartService,
    OrderService,
    InventoryService,
    InvoiceGenerator,
    ImageService,
    AnalyticsService,
    BackupService,
    NotificationService,
)

from app.auth.session import SessionManager
from app.ui.main_window import MainWindow
from app.workers.scheduler import start_scheduler
from app.utils.logging import setup_logging


def main():
    setup_logging()
    logger.info("Starting eShop application")

    # Initialize database
    init_db()

    # Create session and repositories
    session = SessionLocal()
    user_repo = UserRepository(session)
    role_repo = RoleRepository(session)
    category_repo = CategoryRepository(session)
    product_repo = ProductRepository(session)
    product_image_repo = ProductImageRepository(session)
    cart_repo = CartRepository(session)
    cart_item_repo = CartItemRepository(session)
    order_repo = OrderRepository(session)
    order_item_repo = OrderItemRepository(session)
    inventory_repo = InventoryRepository(session)
    inventory_history_repo = InventoryHistoryRepository(session)
    invoice_repo = InvoiceRepository(session)
    notification_repo = NotificationRepository(session)
    settings_repo = SettingsRepository(session)
    backup_history_repo = BackupHistoryRepository(session)

    # Services
    inventory_service = InventoryService(inventory_repo, inventory_history_repo, product_repo)
    product_service = ProductService(product_repo, category_repo, product_image_repo, inventory_service)
    cart_service = CartService(cart_repo, cart_item_repo, product_repo, inventory_service)
    order_service = OrderService(order_repo, order_item_repo, cart_service, inventory_service, invoice_repo)
    auth_service = AuthService(user_repo, role_repo)
    image_service = ImageService(product_image_repo, product_repo)
    invoice_generator = InvoiceGenerator()
    analytics_service = AnalyticsService(order_repo, product_repo, user_repo)
    backup_service = BackupService(backup_history_repo, settings_repo)
    notification_service = NotificationService(notification_repo)

    # Wire notification service into inventory service so low-stock alerts are emitted
    try:
        inventory_service.set_notification_service(notification_service)
    except Exception:
        pass

    services = {
        "product": product_service,
        "cart": cart_service,
        "order": order_service,
        "auth": auth_service,
        "image": image_service,
        "invoice": invoice_generator,
        "analytics": analytics_service,
        "backup": backup_service,
        "notification": notification_service,
        "inventory": inventory_service,
    }

    session_manager = SessionManager(auth_service)

    # Qt Application
    app = QApplication(sys.argv)
    window = MainWindow(services, session_manager)
    window.show()

    # Start background scheduler
    start_scheduler(backup_service, notification_service)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()