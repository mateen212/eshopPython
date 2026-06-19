# seed_data.py
from app.database.session import SessionLocal
from app.services.auth_service import AuthService
from app.repositories import *
from app.services.product_service import ProductService
from app.services.inventory_service import InventoryService
from app.models import Category, Product, Role

session = SessionLocal()
user_repo = UserRepository(session)
role_repo = RoleRepository(session)
cat_repo = CategoryRepository(session)
prod_repo = ProductRepository(session)
img_repo = ProductImageRepository(session)
inv_repo = InventoryRepository(session)
inv_hist_repo = InventoryHistoryRepository(session)

auth = AuthService(user_repo, role_repo)
inv_service = InventoryService(inv_repo, inv_hist_repo, prod_repo)
product_service = ProductService(prod_repo, cat_repo, img_repo, inv_service)

# Create roles if missing
for name in ['customer', 'admin']:
    if not role_repo.get_by_name(name):
        session.add(Role(name=name))
session.commit()

# Create admin user
admin_role = role_repo.get_by_name('admin')
if not user_repo.get_by_email('admin@example.com'):
    admin_user = session.query(__import__('app.models.user', fromlist=['User']).User).filter_by(
        email='admin@example.com'
    ).first()
    if not admin_user:
        from app.models.user import User
        admin_user = User(
            username='admin',
            email='admin@example.com',
            password_hash=auth.hash_password('admin123'),
            full_name='Admin User',
            role=admin_role
        )
        session.add(admin_user)
        session.commit()
        print("Admin user created with credentials admin@example.com / admin123")
else:
    print("Admin user already exists.")

# Create categories
categories = ['Electronics', 'Clothing', 'Books', 'Home & Kitchen']
for cat_name in categories:
    if not cat_repo.get_by_name(cat_name):
        cat_repo.add(Category(name=cat_name))
        print(f"Category '{cat_name}' created.")

# Get category objects
electronics = cat_repo.get_by_name('Electronics')
clothing = cat_repo.get_by_name('Clothing')
books = cat_repo.get_by_name('Books')
home = cat_repo.get_by_name('Home & Kitchen')

# Sample products
import random
products_data = [
    ('Smartphone', 'Latest 5G smartphone', 699.99, electronics.id, 'SKU001'),
    ('Laptop', 'High performance laptop', 1299.99, electronics.id, 'SKU002'),
    ('T-Shirt', 'Cotton t-shirt', 19.99, clothing.id, 'SKU003'),
    ('Jeans', 'Denim jeans', 49.99, clothing.id, 'SKU004'),
    ('Python Cookbook', 'Recipes for Python', 39.99, books.id, 'SKU005'),
    ('Coffee Maker', 'Automatic drip coffee maker', 89.99, home.id, 'SKU006'),
]

for name, desc, price, cat_id, sku in products_data:
    if not prod_repo.list(sku=sku):
        prod = Product(name=name, description=desc, price=price, category_id=cat_id, sku=sku)
        prod_repo.add(prod)
        inv_service.create_inventory(prod.id, random.randint(10, 100))
        print(f"Product '{name}' added with stock.")

print("Sample data seeding complete.")