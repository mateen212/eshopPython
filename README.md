# eShop Desktop Application

A modern, production-grade desktop e-commerce application built with Python 3.8+, PySide6, and SQLAlchemy. Features complete RBAC (Role-Based Access Control), professional UI design, and comprehensive inventory management.

**Status**: ✅ Production Ready | **Version**: 1.0.0 | **Last Updated**: June 19, 2026

---

## 📋 Table of Contents

- [Features](#features)
- [System Requirements](#system-requirements)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Features & Usage](#features--usage)
- [Project Structure](#project-structure)
- [Database](#database)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Development](#development)

---

## ✨ Features

### 👨‍💼 Admin Features

- **Dashboard**: Real-time analytics and system metrics
- **Product Management**: Full CRUD with SKU, categories, images, and cost tracking
- **Inventory Management**: Real-time stock tracking, low-stock alerts, history logs
- **Category Management**: Hierarchical product organization
- **Order Management**: Process, track, and manage customer orders
- **Customer Management**: View user profiles, order history, contact details
- **Notifications**: Real-time system notifications and alerts
- **Database Backup**: Full and incremental backup/restore functionality
- **Settings**: System configuration and preferences

### 👥 Customer Features

- **Product Catalog**: Browse, search (fuzzy search), and filter products
  - Advanced filtering by category, price range, stock status
  - Product details with images and descriptions
- **Shopping Cart**: 
  - Add/remove items with real-time price calculations
  - Adjust quantities with inventory validation
  - Persistent cart across sessions
- **Checkout**: 
  - Complete order creation flow
  - Address and payment information
  - Automatic inventory decrements
- **Order History**: View all past orders with status and details
- **Profile Management**:
  - Update personal information
  - Change password with security verification
  - Upload and manage avatar

### 🎨 UI/UX Features

- **Professional Design System**
  - Material Design color palette (Primary: #1976d2, Secondary: #00bcd4)
  - Consistent spacing, typography, and component sizing
  - Responsive layouts with proper constraints
- **Light & Dark Themes**: Toggle between professional light and dark themes
- **Native Window Controls**: Minimize, maximize, and close buttons in title bar
- **Smooth Animations**: Professional transitions and hover effects
- **Accessibility**: Proper contrast ratios and keyboard navigation

### 🔐 Security & Data

- **Role-Based Access Control (RBAC)**
  - Two-tier role system: Admin and Customer
  - Session-based authentication with timeout
  - Secure password hashing with bcrypt
  - Customer data isolation per user
- **Database Security**
  - SQLAlchemy ORM prevents SQL injection
  - Prepared statements for all queries
  - Transaction support for data integrity
- **Data Validation**
  - Pydantic models for type safety
  - Input validation on all forms
  - Business logic validation in services

---

## 🖥️ System Requirements

### Minimum
- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 2GB
- **Storage**: 500MB available
- **Database**: MySQL 5.7+ or SQLite (included)

### Recommended
- **Python**: 3.10 or higher
- **RAM**: 4GB+
- **SSD**: For optimal performance
- **MySQL**: 8.0+ for better concurrent access

---

## 🚀 Quick Start

### 1. Prerequisites

Ensure Python 3.8+ is installed:

```bash
python --version
# or
python3 --version
```

### 2. Clone Repository

```bash
git clone <repository-url>
cd eshop_python
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure Database (Optional)

Create `.env` file in project root:

```env
DATABASE_URL=sqlite:///eshop.db
# OR for MySQL:
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/eshop_db
APP_DEBUG=False
APP_THEME=light
```

### 6. Initialize Database & Run

```bash
python main.py
```

The app will automatically:
- Create/initialize the database schema
- Create sample products and categories
- Create admin user account

### 7. Login

**Admin Account:**
- Email: `admin@example.com`
- Password: `admin123`

**Create Customer Account:**
- Use "Create Account" button in login view

---

## 🏗️ Architecture

### Design Patterns

The application follows enterprise architectural patterns:

```
┌─────────────────────────────────────────────────────┐
│         Presentation Layer (PySide6 UI)             │
│  Views, Widgets, Main Window, Navigation            │
└─────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────┐
│      Application Layer (Services)                    │
│  Business logic, validations, workflows              │
└─────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────┐
│    Data Access Layer (Repository Pattern)            │
│  Generic CRUD operations, queries                    │
└─────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────┐
│      Domain Layer (SQLAlchemy Models)                │
│  User, Product, Order, Cart, Inventory entities     │
└─────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────┐
│      Persistence Layer (Database)                    │
│  MySQL / SQLite with transactions                    │
└─────────────────────────────────────────────────────┘
```

### Core Services

| Service | Responsibility |
|---------|----------------|
| **AuthService** | User authentication, password hashing, role management |
| **ProductService** | Product CRUD, search, categorization, fuzzy matching |
| **CartService** | Cart management, item CRUD, total calculations |
| **OrderService** | Order creation, status updates, history retrieval |
| **InventoryService** | Stock tracking, decrements, low-stock alerts |
| **NotificationService** | System alerts, notification management |
| **BackupService** | Database backup/restore operations |
| **ImageService** | Product image handling, resizing, storage |

### Repository Pattern

All data access goes through repository classes:

```python
# Example usage
user_repo.get(user_id)
user_repo.list(role_id=2)
product_repo.search("laptop")
order_repo.add(order_instance)
```

---

## 📊 Features & Usage

### Admin Workflow

1. **Login**: Use admin credentials
2. **Add Products**: Products → ➕ Add Product → Fill details → Save
3. **Manage Inventory**: Inventory → Adjust stock → View history
4. **Process Orders**: Orders → View pending → Mark paid → Complete
5. **View Analytics**: Dashboard → Review metrics and sales data
6. **Backup**: Backup → Full Backup → Confirm

### Customer Workflow

1. **Register/Login**: Create account or login with credentials
2. **Browse Products**: Home → Search/Filter products
3. **Add to Cart**: Select product → Click "Add to Cart" → Confirm quantity
4. **Review Cart**: Cart → Adjust quantities → Review total
5. **Checkout**: Cart → Checkout → Enter shipping info → Confirm order
6. **Track Orders**: My Orders → View status and details
7. **Manage Profile**: Profile → Update info → Change password

---

## 📂 Project Structure

```
eshop_python/
├── app/                              # Main application package
│   ├── __init__.py
│   ├── settings.py                   # Configuration settings
│   ├── models/                       # SQLAlchemy ORM models
│   │   ├── user.py                   # User, Role models
│   │   ├── product.py                # Product, image models
│   │   ├── cart.py                   # Cart, CartItem models
│   │   ├── order.py                  # Order, OrderItem models
│   │   ├── inventory.py              # Inventory, history models
│   │   ├── notification.py           # Notification model
│   │   ├── category.py               # Category model
│   │   └── base.py                   # BaseModel with timestamps
│   ├── repositories/                 # Data access layer
│   │   ├── base.py                   # Generic CRUD repository
│   │   ├── user_repo.py
│   │   ├── product_repo.py
│   │   ├── cart_repo.py
│   │   ├── order_repo.py
│   │   └── ...
│   ├── services/                     # Business logic layer
│   │   ├── auth_service.py           # Authentication & registration
│   │   ├── product_service.py        # Product management
│   │   ├── cart_service.py           # Shopping cart logic
│   │   ├── order_service.py          # Order processing
│   │   ├── inventory_service.py      # Stock management
│   │   ├── notification_service.py   # Notifications
│   │   ├── image_service.py          # Image handling
│   │   ├── backup_service.py         # Database backup
│   │   └── analytics_service.py      # Analytics & reporting
│   ├── ui/                           # User interface
│   │   ├── main_window.py            # Application main window
│   │   ├── views/                    # Page views
│   │   │   ├── login_view.py
│   │   │   ├── catalog_view.py
│   │   │   ├── cart_view.py
│   │   │   ├── orders_customer_view.py
│   │   │   ├── profile_view.py
│   │   │   ├── products_view.py      # Admin product management
│   │   │   ├── categories_view.py
│   │   │   ├── orders_admin_view.py
│   │   │   ├── customers_view.py
│   │   │   ├── inventory_view.py
│   │   │   └── backup_view.py
│   │   ├── widgets/                  # Reusable UI components
│   │   │   ├── title_bar.py          # Custom title bar with controls
│   │   │   ├── product_card.py       # Product display card
│   │   │   └── add_product_dialog.py # Product creation dialog
│   │   └── styles/                   # QSS stylesheets
│   │       ├── light.qss             # Light theme
│   │       └── dark.qss              # Dark theme
│   ├── database/                     # Database configuration
│   │   ├── engine.py                 # SQLAlchemy engine setup
│   │   └── session.py                # Session factory
│   ├── auth/                         # Authentication
│   │   └── session.py                # SessionManager
│   ├── notifications/                # Notification system
│   │   └── desktop_notifier.py       # Desktop notifications
│   ├── schemas/                      # Pydantic validation schemas
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── ...
│   └── utils/                        # Utilities
│       ├── validators.py
│       ├── logging.py
│       └── file_utils.py
├── migrations/                       # Alembic database migrations
│   ├── env.py
│   ├── versions/
│   └── ...
├── tests/                            # Unit and integration tests
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_cart.py
│   └── ...
├── assets/                           # Static assets
│   ├── logo.png
│   └── products/                     # Product images
├── logs/                             # Application logs
│   └── eshop.log
├── main.py                           # Application entry point
├── app.spec                          # PyInstaller configuration
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
└── LICENSE                           # MIT License
```

---

## 🗄️ Database

### Supported Databases

- **SQLite** (default, zero-configuration)
  - File-based, no server needed
  - Great for single-user or development
  - Location: `eshop.db` in project root

- **MySQL** (recommended for production)
  - Multi-user access, better performance
  - Full transaction support
  - Requires MySQL 5.7+

### Database Schema

| Table | Purpose |
|-------|---------|
| `users` | User accounts with hashed passwords |
| `roles` | User roles (admin, customer) |
| `products` | Product catalog with prices |
| `categories` | Product categories |
| `product_images` | Product images and thumbnails |
| `carts` | User shopping carts |
| `cart_items` | Items in shopping carts |
| `orders` | Customer orders |
| `order_items` | Items in orders |
| `inventories` | Stock levels per product |
| `inventory_history` | Stock movement history |
| `invoices` | Invoice records |
| `notifications` | System notifications |
| `app_settings` | Application configuration |
| `backup_history` | Backup log records |

### Migrations

Database migrations are managed with Alembic:

```bash
# Apply pending migrations
alembic upgrade head

# Create new migration
alembic revision --autogenerate -m "Description of changes"

# Revert to previous version
alembic downgrade -1
```

---

## ⚙️ Configuration

### Settings File (app/settings.py)

```python
DATABASE_URL = "sqlite:///eshop.db"
SESSION_TIMEOUT = 3600  # seconds
PASSWORD_MIN_LENGTH = 8
APP_NAME = "eShop Desktop"
DEBUG = False
LOG_LEVEL = "INFO"
```

### Environment Variables

Create `.env` to override settings:

```env
DATABASE_URL=mysql+pymysql://user:pass@localhost/eshop_db
APP_DEBUG=True
APP_THEME=dark
LOG_LEVEL=DEBUG
```

### Color Palette

**Light Theme:**
- Primary: `#1976d2` (Blue)
- Secondary: `#00bcd4` (Cyan)
- Success: `#4caf50` (Green)
- Warning: `#ff9800` (Orange)
- Danger: `#f44336` (Red)
- Background: `#fafafa` (Light Gray)
- Text: `#212121` (Dark Gray)

**Dark Theme:**
- Background: `#121212` (Very Dark)
- Surface: `#1e1e1e` (Dark)
- Primary: `#1976d2` (Blue - same)
- Text: `#ecf0f1` (Light Gray)

---

## 🚀 Building Executable

### Prerequisites

```bash
pip install pyinstaller
```

### Build

```bash
pyinstaller app.spec
```

Executable will be in: `dist/eshop/`

### Distribution

Users can run the executable directly without Python:

```bash
# Windows
eshop.exe

# macOS/Linux
./eshop
```

---

## 🔧 Troubleshooting

### Database Issues

| Problem | Solution |
|---------|----------|
| "Database locked" | Close other connections; SQLite allows only one writer |
| "No such table" | Run `python main.py` to initialize |
| "Access denied" | Check MySQL credentials in `.env` |
| "Connection timeout" | Verify database is running and accessible |

### UI Issues

| Problem | Solution |
|---------|----------|
| Theme not changing | Restart application |
| Layout broken | Verify stylesheet paths are correct |
| Slow performance | Check database size; consider MySQL |

### Authentication Issues

| Problem | Solution |
|---------|----------|
| Can't login | Verify email/password; admin@example.com/admin123 for admin |
| Session expired | Log in again; increase SESSION_TIMEOUT if needed |
| Cart not persisting | Cart is tied to user session |

### Debug Mode

Enable verbose logging:

```python
# In app/settings.py or .env
DEBUG = True
LOG_LEVEL = "DEBUG"
```

Check logs in: `logs/eshop.log`

---

## 🧪 Testing

### Run Tests

```bash
# All tests
pytest

# Specific test file
pytest tests/test_cart.py -v

# With coverage
pytest --cov=app

# Watch mode
pytest-watch
```

### Test Structure

```
tests/
├── conftest.py              # Fixtures and configuration
├── test_auth.py             # Authentication tests
├── test_cart.py             # Shopping cart tests
├── test_products.py         # Product management tests
├── test_orders.py           # Order processing tests
└── test_inventory.py        # Inventory management tests
```

---

## 📦 Dependencies

### Core Libraries

| Package | Version | Purpose |
|---------|---------|---------|
| **PySide6** | 6.4+ | Qt6 GUI framework |
| **SQLAlchemy** | 2.0+ | ORM and database abstraction |
| **Pydantic** | 2.0+ | Data validation and serialization |
| **Alembic** | 1.10+ | Database migrations |
| **bcrypt** | 4.0+ | Password hashing |
| **Pillow** | 10.0+ | Image processing |
| **APScheduler** | 3.10+ | Scheduled tasks |
| **ReportLab** | 4.0+ | PDF generation |
| **python-dotenv** | 1.0+ | Environment variables |

### Optional Dependencies

- **pymysql**: MySQL support
- **loguru**: Enhanced logging
- **rapidfuzz**: Fuzzy string matching
- **plyer**: Desktop notifications (graceful fallback if unavailable)

### Full List

See `requirements.txt` for complete dependency list with exact versions.

---

## 📈 Development

### Code Style

The project follows PEP 8 guidelines:

```bash
# Check code style
flake8 app/

# Auto-format
black app/
```

### Adding New Features

1. **Create Model** (if needed): `app/models/your_model.py`
2. **Create Repository**: `app/repositories/your_repo.py`
3. **Create Service**: `app/services/your_service.py`
4. **Create View**: `app/ui/views/your_view.py`
5. **Wire in MainWindow**: `app/ui/main_window.py`
6. **Write Tests**: `tests/test_your_feature.py`

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature

# Make changes and test
python main.py
pytest

# Commit
git commit -am "Add your feature"

# Push
git push origin feature/your-feature
```

---

## 📜 License

MIT License - See LICENSE file for details

---

## 🎯 Version History

### v1.0.0 (June 19, 2026)
- ✅ Complete RBAC system with admin and customer roles
- ✅ Professional UI design with light/dark themes
- ✅ Shopping cart and checkout flow
- ✅ Inventory management with notifications
- ✅ Order processing and history
- ✅ Product catalog with search and filtering
- ✅ User profile and settings management
- ✅ Database backup/restore
- ✅ Native window controls in title bar
- ✅ Full test coverage

---

## 👨‍💻 Support & Contributing

### Reporting Bugs

1. Check existing issues
2. Include detailed error message
3. Provide reproduction steps
4. Attach logs from `logs/eshop.log`

### Contributing

1. Fork repository
2. Create feature branch
3. Make changes
4. Write/update tests
5. Submit pull request

---

**Built with ❤️ using Python, PySide6, and SQLAlchemy**
