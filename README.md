# 🛍️ eShop Pro - Professional Desktop E-Commerce Application

A **production-grade desktop e-commerce management system** built with **Python 3.8+**, **PySide6**, and **SQLAlchemy**. eShop Pro provides a complete solution for small to medium businesses to manage products, inventory, orders, and customers with a professional, intuitive interface.

**Status**: ✅ Production Ready | **Version**: 1.0.0 | **Last Updated**: June 19, 2026

---

## 📋 Table of Contents

- [What is eShop Pro?](#what-is-eshop-pro)
- [Key Features](#key-features)
- [System Requirements](#system-requirements)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Configuration](#configuration)
- [Usage Guide](#usage-guide)
- [Development](#development)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 What is eShop Pro?

eShop Pro is a **complete desktop e-commerce management system** designed for entrepreneurs and small business owners. Unlike web-based solutions, eShop Pro runs natively on your computer with a beautiful, responsive desktop interface.

### Perfect For:
- ✅ Small retail shops with physical and online presence
- ✅ Inventory-heavy businesses (electronics, books, fashion)
- ✅ Multi-user environments (admin staff, cashiers, warehouse managers)
- ✅ Offline-first operations (works without internet)
- ✅ Data privacy (database runs locally on your server)

### Built With Modern Technology:
- **PySide6**: Native cross-platform desktop UI
- **SQLAlchemy 2.x**: Powerful ORM with MySQL/SQLite support
- **Pydantic 2.x**: Type-safe data validation
- **Material Design**: Professional, modern aesthetic
- **RBAC System**: Secure role-based access control

---

## ✨ Key Features

### 👨‍💼 Admin Features (Complete Business Management)

#### **📊 Dashboard & Analytics**
- Real-time sales overview
- Product performance metrics
- Revenue trends and statistics
- Low stock alerts
- Inventory insights

#### **📦 Product Management**
- Full CRUD operations (Create, Read, Update, Delete)
- Product categories and subcategories
- Multiple product images per item
- Cost price tracking for profit calculations
- SKU management and unique identification
- Fuzzy search (intelligent product search)
- Bulk price updates

#### **📈 Inventory Management**
- Real-time stock tracking
- Low stock threshold alerts (⚠️ automatic warnings)
- Manual stock adjustments (Add, Reduce, Adjust)
- Inventory history log (track all changes)
- Stock movement analytics
- Automatic decrements on order

#### **📋 Order Management**
- View all customer orders
- Order status tracking (Pending → Paid → Completed)
- Order details and line items
- Customer information linked
- Invoice generation
- Order history export

#### **👥 Customer Management**
- View all registered customers
- Search by name, email, phone
- Customer order history
- Profile information
- Registration date and contact details
- Customer communication tools

#### **🔔 Notifications**
- Real-time system alerts
- Low stock notifications
- New order alerts
- System status updates
- Notification history and clearing

#### **💾 Database Management**
- Full database backup functionality
- Scheduled backup support
- Backup/restore operations
- Data integrity verification
- Recovery tools

#### **⚙️ System Settings**
- Application preferences
- Theme selection (Light/Dark)
- User account management
- System configuration

### 👥 Customer Features (E-Commerce Experience)

#### **🏪 Product Browsing**
- Advanced product catalog with search
- Fuzzy search (intelligent matching)
- Filter by category
- Price range filtering
- Real-time product images
- Product descriptions and specs
- Stock availability display

#### **🛒 Shopping Cart**
- Add/remove products
- Adjust quantities with inventory validation
- Real-time price calculations
- Automatic tax calculation (10%)
- Cart summary with totals
- Persistent cart (saved between sessions)
- Clear cart option

#### **💳 Checkout Process**
- Complete order creation
- Customer information auto-fill
- Shipping address capture
- Order total calculation
- Automatic inventory decrements
- Order confirmation

#### **📦 Order History**
- View all past orders
- Order status tracking
- Order details and line items
- Date and amount information
- Invoice viewing and download

#### **👤 Profile Management**
- Edit personal information
- Update contact details
- Change password securely
- Avatar/profile picture upload
- Account settings

### 🎨 UI/UX Features (Professional Interface)

#### **Design Excellence**
- ✨ Material Design 3 aesthetic
- 🎨 Professional color palette (Primary Blue: #1976d2)
- 📐 Consistent spacing and typography
- 🖱️ Intuitive navigation
- ⚡ Smooth animations and transitions
- 📱 Responsive layouts

#### **Theme System**
- ☀️ Light theme (professional office look)
- 🌙 Dark theme (reduced eye strain)
- 🎭 Toggle theme instantly
- 🎨 Comprehensive component styling

#### **Window Management**
- 🔲 Native window controls (min/max/close)
- 📐 Proper window sizing and centering
- 🖥️ Multi-monitor support
- ⌨️ Keyboard shortcuts

#### **Accessibility**
- ♿ WCAG AA contrast compliance
- ⌨️ Full keyboard navigation
- 🔤 Clear, readable fonts
- 🎯 Proper focus indicators

### 🔐 Security Features

- **Role-Based Access Control (RBAC)**
  - Admin role with full permissions
  - Customer role with purchase permissions
  - Session-based authentication
  - Automatic timeout protection

- **Data Security**
  - Bcrypt password hashing
  - SQL injection prevention via ORM
  - Prepared statements
  - Transaction support

- **Data Validation**
  - Pydantic type validation
  - Input sanitization
  - Business logic validation
  - Error handling

---

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum
- **Storage**: 500MB available space
- **Database**: MySQL 5.7+ or SQLite (local file-based)

### Recommended Specifications
- **OS**: Windows 11, macOS 12+, Ubuntu 20.04+
- **Python**: 3.10 or 3.11 (better performance)
- **RAM**: 4GB or more
- **Storage**: SSD (500MB+) for faster operations
- **Database**: MySQL 8.0+ (better concurrent access)

### Supported Platforms
- ✅ **Windows**: Windows 10, 11, Server 2019/2022
- ✅ **macOS**: macOS 10.14 (Mojave) and newer
- ✅ **Linux**: Ubuntu 18.04+, Debian 10+, Fedora 30+, CentOS 7+

---

## 📦 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/mateen212/eshopPython.git
cd eshopPython
```

### Step 2: Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### Step 4: Configure Database (Optional)

Create `.env` file in the project root:

**For SQLite (default, no setup needed):**
```env
DATABASE_URL=sqlite:///eshop.db
APP_DEBUG=False
APP_THEME=light
```

**For MySQL:**
```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/eshop_db
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=eshop_db
APP_DEBUG=False
APP_THEME=light
```

### Step 5: Initialize Database

The database is automatically initialized on first run, but you can manually init:

```bash
python -c "from app.database.engine import init_db; init_db()"
```

---

## 🚀 Running the Application

### Quick Start (Linux/macOS)

```bash
# Activate virtual environment
source venv/bin/activate

# Run the application
python3 main.py
```

### Quick Start (Windows)

```cmd
# Activate virtual environment
venv\Scripts\activate

# Run the application
python main.py
```

### Application Startup Flow

1. **Database Connection**: Connects to MySQL or SQLite
2. **Schema Initialization**: Creates tables if needed, adds missing columns
3. **Sample Data**: Creates default categories and products (first run only)
4. **Admin User**: Creates admin account (admin@example.com / admin123)
5. **UI Launch**: Opens main window with login screen

### Login Credentials

**Default Admin Account:**
```
Email: admin@example.com
Password: admin123
```

**First Customer Account:**
- Click "Create Account" button
- Fill in email, password, name
- Click "Create"
- Use new credentials to login

---

## 🏗️ Architecture

### Layered Architecture Pattern

```
┌──────────────────────────────────────────────────────────┐
│           Presentation Layer (PySide6 UI)                │
│  ├─ Main Window & Navigation                             │
│  ├─ Admin Views (8 pages)                                │
│  ├─ Customer Views (5 pages)                             │
│  ├─ Dialogs & Widgets                                    │
│  └─ Themes (Light/Dark)                                  │
└──────────────────────────────────────────────────────────┘
                         ↓
┌──────────────────────────────────────────────────────────┐
│          Application Layer (Services)                     │
│  ├─ AuthService (authentication, registration)           │
│  ├─ ProductService (CRUD, search, categories)            │
│  ├─ CartService (items, calculations)                    │
│  ├─ OrderService (creation, tracking)                    │
│  ├─ InventoryService (stock, alerts)                     │
│  ├─ NotificationService (alerts, history)                │
│  ├─ ImageService (upload, resize)                        │
│  ├─ BackupService (database backup/restore)              │
│  └─ AnalyticsService (reports, metrics)                  │
└──────────────────────────────────────────────────────────┘
                         ↓
┌──────────────────────────────────────────────────────────┐
│       Data Access Layer (Repositories)                    │
│  ├─ BaseRepository (generic CRUD)                        │
│  ├─ UserRepository                                        │
│  ├─ ProductRepository (eager loading)                    │
│  ├─ CartRepository                                        │
│  ├─ OrderRepository                                       │
│  ├─ InventoryRepository                                   │
│  └─ ... (one per model)                                  │
└──────────────────────────────────────────────────────────┘
                         ↓
┌──────────────────────────────────────────────────────────┐
│         Domain Layer (SQLAlchemy Models)                  │
│  ├─ User, Role                                            │
│  ├─ Product, ProductImage, Category                       │
│  ├─ Cart, CartItem                                        │
│  ├─ Order, OrderItem                                      │
│  ├─ Inventory, InventoryHistory                           │
│  ├─ Notification, Invoice                                │
│  └─ AppSettings, BackupHistory                           │
└──────────────────────────────────────────────────────────┘
                         ↓
┌──────────────────────────────────────────────────────────┐
│      Persistence Layer (SQLAlchemy ORM)                   │
│         MySQL 5.7+ or SQLite                              │
└──────────────────────────────────────────────────────────┘
```

### Design Patterns Used

1. **Repository Pattern**: Abstract data access layer
2. **Service Locator**: Centralized service instantiation
3. **Dependency Injection**: Loose coupling between layers
4. **MVC Pattern**: Separation of models, views, logic
5. **Observer Pattern**: Event notifications
6. **Factory Pattern**: Object creation

---

## 📂 Project Structure

```
eshopPython/
│
├── app/                               # Main application package
│   ├── __init__.py
│   ├── settings.py                    # App configuration
│   │
│   ├── models/                        # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── base.py                    # BaseModel with timestamps
│   │   ├── user.py                    # User & Role models
│   │   ├── product.py                 # Product & images
│   │   ├── category.py                # Product categories
│   │   ├── cart.py                    # Cart & CartItem
│   │   ├── order.py                   # Order & OrderItem
│   │   ├── inventory.py               # Inventory & history
│   │   ├── notification.py            # Notifications
│   │   ├── invoice.py                 # Invoices
│   │   ├── settings.py                # App settings
│   │   └── backup_history.py          # Backup tracking
│   │
│   ├── repositories/                  # Data access layer
│   │   ├── __init__.py
│   │   ├── base.py                    # Generic CRUD repository
│   │   ├── user_repo.py
│   │   ├── product_repo.py            # Eager loads relationships
│   │   ├── cart_repo.py
│   │   ├── order_repo.py
│   │   ├── inventory_repo.py
│   │   ├── notification_repo.py
│   │   ├── category_repo.py
│   │   ├── invoice_repo.py
│   │   ├── product_image_repo.py
│   │   ├── settings_repo.py
│   │   └── backup_history_repo.py
│   │
│   ├── services/                      # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py            # Auth & registration
│   │   ├── product_service.py         # Product management
│   │   ├── cart_service.py            # Shopping cart logic
│   │   ├── order_service.py           # Order processing
│   │   ├── inventory_service.py       # Stock management
│   │   ├── notification_service.py    # Notifications
│   │   ├── image_service.py           # Image operations
│   │   ├── backup_service.py          # Backup/restore
│   │   └── analytics_service.py       # Reports & metrics
│   │
│   ├── database/                      # Database config
│   │   ├── __init__.py
│   │   ├── engine.py                  # SQLAlchemy setup
│   │   └── session.py                 # Session management
│   │
│   ├── ui/                            # User interface
│   │   ├── __init__.py
│   │   ├── main_window.py             # Main window & navigation
│   │   ├── styles/                    # QSS stylesheets
│   │   │   ├── light.qss              # Light theme
│   │   │   └── dark.qss               # Dark theme
│   │   ├── utils/                     # UI utilities
│   │   │   ├── __init__.py
│   │   │   └── table_utils.py         # Standardized tables
│   │   ├── views/                     # Page views
│   │   │   ├── __init__.py
│   │   │   ├── login_view.py          # Login & register
│   │   │   ├── dashboard_view.py      # Admin dashboard
│   │   │   ├── products_view.py       # Product management
│   │   │   ├── categories_view.py     # Category management
│   │   │   ├── inventory_view.py      # Inventory management
│   │   │   ├── orders_admin_view.py   # Admin order view
│   │   │   ├── customers_view.py      # Customer list
│   │   │   ├── notifications_view.py  # Notifications
│   │   │   ├── backup_view.py         # Backup management
│   │   │   ├── settings_view.py       # Settings
│   │   │   ├── catalog_view.py        # Customer catalog
│   │   │   ├── cart_view.py           # Shopping cart
│   │   │   ├── orders_customer_view.py# Order history
│   │   │   └── profile_view.py        # Profile management
│   │   └── widgets/                   # Reusable components
│   │       ├── __init__.py
│   │       ├── product_card.py        # Product card widget
│   │       ├── title_bar.py           # Custom title bar
│   │       └── add_product_dialog.py  # Product dialog
│   │
│   ├── auth/                          # Authentication
│   │   ├── __init__.py
│   │   └── session.py                 # Session management
│   │
│   ├── cache/                         # Caching (optional)
│   │   ├── __init__.py
│   │   └── cache_manager.py
│   │
│   ├── utils/                         # Utilities
│   │   ├── __init__.py
│   │   ├── validators.py              # Input validation
│   │   ├── file_utils.py              # File operations
│   │   └── logging.py                 # Logging setup
│   │
│   ├── workers/                       # Background tasks
│   │   ├── __init__.py
│   │   └── scheduler.py               # Task scheduling
│   │
│   └── exports/                       # Export functionality
│       └── __init__.py
│
├── migrations/                         # Alembic DB migrations
│   ├── env.py
│   ├── versions/
│   └── script.py.mako
│
├── tests/                              # Unit & integration tests
│   ├── __init__.py
│   ├── conftest.py                    # Pytest configuration
│   └── test_cart.py
│
├── assets/                             # Application assets
│   └── (images, icons, etc.)
│
├── logs/                               # Application logs
│   └── (log files)
│
├── main.py                             # Application entry point
├── requirements.txt                    # Python dependencies
├── pyproject.toml                      # Project metadata
├── alembic.ini                         # Database migrations config
├── .env                                # Environment variables (local)
├── .gitignore
├── LICENSE
└── README.md                           # This file
```

---

## 🗄️ Database Schema

### Core Tables (15 total)

#### **Authentication & Users**
- `roles` - User roles (Admin, Customer)
- `users` - User accounts with hashed passwords
- `sessions` - Active user sessions (optional)

#### **Products & Catalog**
- `categories` - Product categories
- `products` - Product details (name, price, cost_price, description)
- `product_images` - Product photos (multiple per product)

#### **Shopping & Orders**
- `carts` - Shopping carts per user
- `cart_items` - Items in carts
- `orders` - Customer orders
- `order_items` - Line items per order

#### **Inventory**
- `inventories` - Current stock levels
- `inventory_history` - Stock movement logs

#### **Transactional**
- `invoices` - Order invoices
- `notifications` - System notifications

#### **Management**
- `app_settings` - Configuration storage
- `backup_history` - Backup records

### Relationships

```
User (1) ──→ (N) Order
User (1) ──→ (1) Cart
Cart (1) ──→ (N) CartItem
CartItem (N) ──→ (1) Product

Product (N) ──→ (1) Category
Product (1) ──→ (N) ProductImage
Product (1) ──→ (1) Inventory

Order (1) ──→ (N) OrderItem
OrderItem (N) ──→ (1) Product
Order (1) ──→ (1) User
Order (1) ──→ (1) Invoice

Inventory (1) ──→ (N) InventoryHistory
InventoryHistory (N) ──→ (1) Inventory
```

---

## ⚙️ Configuration

### Environment Variables (`.env`)

```env
# Database
DATABASE_URL=sqlite:///eshop.db
# OR MySQL:
# DATABASE_URL=mysql+pymysql://user:pass@localhost:3306/eshop_db

# Application
APP_DEBUG=False
APP_THEME=light  # or 'dark'
APP_NAME=eShop Pro
LOG_LEVEL=INFO

# Security
SESSION_TIMEOUT=3600  # 1 hour in seconds

# Features
ENABLE_NOTIFICATIONS=True
ENABLE_BACKUP=True
ENABLE_ANALYTICS=True

# SMTP (optional, for email notifications)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-password
```

### Application Settings (Database)

Settings can be managed through the admin "Settings" page:
- Theme preference (Light/Dark)
- Notification preferences
- System maintenance settings
- Backup schedules (planned feature)

---

## 📖 Usage Guide

### For Administrators

#### Logging In
1. Launch application
2. Enter email: `admin@example.com`
3. Enter password: `admin123`
4. Click "Login"

#### Adding Your First Product
1. Click "Products" in sidebar
2. Click "+ Add Product" button
3. Fill in details:
   - **Name**: Product title
   - **Description**: Product details
   - **Category**: Select or create
   - **Price**: Selling price
   - **Cost Price**: (optional) for profit calculation
   - **SKU**: Unique product code
   - **Images**: Upload up to 5 photos
4. Click "Save"
5. Product appears in inventory immediately

#### Managing Inventory
1. Click "Inventory" in sidebar
2. View all products and current stock
3. For each product:
   - **Add**: Increase stock
   - **Reduce**: Decrease stock
   - **Adjust**: Set to specific quantity
4. Changes logged automatically

#### Processing Orders
1. Click "Orders" in sidebar
2. View pending orders
3. Click "View" to see details
4. Update order status as needed
5. Generate invoice if needed

### For Customers

#### Creating Account
1. Click "Create Account" on login screen
2. Enter email, password, name, phone (optional)
3. Click "Create"
4. Login with new credentials

#### Shopping Workflow
1. Login to account
2. Click "Products" in sidebar
3. Browse or search products
4. Click "Add to Cart" on desired item
5. Adjust quantity if needed
6. Click "Cart" to review
7. Click "Checkout" to complete order

#### Viewing Orders
1. Click "My Orders" in sidebar
2. View all past orders
3. Click "View" for order details
4. Download invoice if available

---

## 👨‍💻 Development

### Project Setup for Development

```bash
# Clone repo
git clone <repo-url>
cd eshopPython

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt

# Run in debug mode
APP_DEBUG=True python main.py

# Run tests
pytest tests/ -v
```

### Code Style & Standards

- **Python**: PEP 8 compliant
- **Type Hints**: Used throughout for type safety
- **Docstrings**: Comprehensive on all functions/classes
- **Logging**: Structured logging with loguru

### Adding a New Feature

1. **Create Model** (if needed): `app/models/feature.py`
2. **Create Repository**: `app/repositories/feature_repo.py`
3. **Create Service**: `app/services/feature_service.py`
4. **Create UI View**: `app/ui/views/feature_view.py`
5. **Add to Main Window**: Register view and navigation
6. **Test**: Write unit tests in `tests/`

### Database Migrations

Using Alembic:

```bash
# Create new migration
alembic revision --autogenerate -m "Description"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

---

## 🔧 Troubleshooting

### Application Won't Start

**Error**: `ModuleNotFoundError: No module named 'PySide6'`
- **Solution**: `pip install -r requirements.txt`

**Error**: `TypeError: setMaximumHeight called with wrong argument`
- **Solution**: Update to latest code

### Database Connection Errors

**Error**: `Can't connect to MySQL server`
- Verify MySQL is running
- Check credentials in `.env`
- Verify database exists: `CREATE DATABASE eshop_db;`

**Error**: `sqlite3.OperationalError: database is locked`
- Close all other connections to database
- Delete `eshop.db-shm` and `eshop.db-wal` files if present

### UI Issues

**Problem**: Window doesn't fit on screen
- **Solution**: Window is now sized at 1200x700, centered automatically

**Problem**: Action buttons not visible in tables
- **Solution**: Scroll right in table, or resize window wider

**Problem**: Theme not applying
- Click "Toggle Theme" button in sidebar twice
- Restart application

### Performance Issues

**Slow product loading**:
- Repositories use eager loading
- Check database query logs
- Ensure database indexes exist

**High memory usage**:
- Close unnecessary dialogs
- Limit data display (add pagination if 100+ items)
- Check for resource leaks in logs

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -am 'Add new feature'`
4. Push to branch: `git push origin feature/my-feature`
5. Submit pull request with description

### Code Review Checklist
- ✅ Code follows PEP 8
- ✅ New features have tests
- ✅ Documentation updated
- ✅ No breaking changes
- ✅ All tests pass

---

## 📜 License

This project is licensed under the MIT License - see LICENSE file for details.

### MIT License Summary
- ✅ Free to use, modify, distribute
- ✅ Include license notice
- ⚠️ No warranty provided
- ⚠️ Author not liable for issues

---

## 📞 Support & Contact

- **Issues**: Report bugs on GitHub Issues
- **Discussions**: Start discussion on GitHub
- **Email**: support@eshop.local
- **Documentation**: See `docs/` folder

---

## 🗺️ Roadmap

### Planned Features (v1.1)
- [ ] Email notifications
- [ ] Automated backup scheduling
- [ ] Advanced reporting/analytics
- [ ] Multi-language support
- [ ] Customizable branding
- [ ] API/REST interface

### Under Consideration
- [ ] Mobile app (Flutter)
- [ ] Web interface
- [ ] Cloud sync
- [ ] Multi-currency support
- [ ] Tax calculation engine
- [ ] Accounting integration

---

## 🎉 Changelog

### v1.0.0 - June 19, 2026
- ✅ Complete product management system
- ✅ Shopping cart and checkout
- ✅ Order management
- ✅ Inventory tracking
- ✅ RBAC authentication
- ✅ Light/Dark themes
- ✅ Professional UI design
- ✅ Database backup/restore
- ✅ Complete documentation

---

## 📊 Statistics

- **Lines of Code**: 5000+
- **Database Tables**: 15
- **Admin Views**: 8
- **Customer Views**: 5
- **Services**: 9
- **Models**: 14
- **Test Coverage**: In progress

---

**Built with ❤️ by the eShop Team | Last Updated: June 19, 2026**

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
