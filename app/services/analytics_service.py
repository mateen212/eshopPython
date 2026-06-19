from datetime import datetime, timedelta
from collections import defaultdict
from app.repositories import OrderRepository, ProductRepository, UserRepository

class AnalyticsService:
    def __init__(self, order_repo: OrderRepository, product_repo: ProductRepository,
                 user_repo: UserRepository):
        self.order_repo = order_repo
        self.product_repo = product_repo
        self.user_repo = user_repo

    def get_daily_sales(self, days: int = 30):
        end = datetime.utcnow()
        start = end - timedelta(days=days)
        orders = self.order_repo.list()
        sales_by_day = defaultdict(float)
        for order in orders:
            if order.created_at >= start:
                key = order.created_at.strftime("%Y-%m-%d")
                sales_by_day[key] += order.total_amount
        # Fill missing days
        result = []
        current = start
        while current <= end:
            key = current.strftime("%Y-%m-%d")
            result.append((key, sales_by_day.get(key, 0.0)))
            current += timedelta(days=1)
        return result

    def get_monthly_revenue(self) -> dict:
        orders = self.order_repo.list()
        revenue_by_month = defaultdict(float)
        for order in orders:
            key = order.created_at.strftime("%Y-%m")
            revenue_by_month[key] += order.total_amount
        return dict(revenue_by_month)

    def get_best_selling_products(self, limit: int = 5):
        products = self.product_repo.list()
        sales_count = defaultdict(int)
        for product in products:
            for item in product.order_items:
                sales_count[product.id] += item.quantity
        sorted_ids = sorted(sales_count, key=sales_count.get, reverse=True)[:limit]
        return [self.product_repo.get(pid) for pid in sorted_ids if pid]

    def get_total_customers(self) -> int:
        return len(self.user_repo.list())

    def get_recent_orders(self, limit: int = 10):
        orders = self.order_repo.list()
        orders.sort(key=lambda o: o.created_at, reverse=True)
        return orders[:limit]
