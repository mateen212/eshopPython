from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QGridLayout, QFrame
from PySide6.QtCore import Qt
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from app.services.analytics_service import AnalyticsService

class DashboardView(QWidget):
    def __init__(self, analytics_service):
        super().__init__()
        self.analytics = analytics_service
        self.setObjectName("dashboardView")
        self._setup_ui()
        self.refresh()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Summary cards
        summary_grid = QGridLayout()
        summary_grid.setSpacing(15)
        self.summary_widgets = []
        labels = ["Total Customers", "Today's Revenue", "Total Orders", "Best Product"]
        for i, label in enumerate(labels):
            card = QFrame()
            card.setObjectName("summaryCard")
            card_layout = QVBoxLayout(card)
            title = QLabel(label)
            title.setObjectName("summaryTitle")
            value = QLabel("0")
            value.setObjectName("summaryValue")
            card_layout.addWidget(title)
            card_layout.addWidget(value)
            summary_grid.addWidget(card, 0, i)
            self.summary_widgets.append((title, value))
        layout.addLayout(summary_grid)

        # Chart area
        chart_widget = QWidget()
        chart_layout = QHBoxLayout(chart_widget)
        chart_layout.setSpacing(20)

        # Sales chart
        self.figure = Figure(figsize=(8, 4))
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setMinimumHeight(300)
        chart_layout.addWidget(self.canvas, 2)

        # Right panel: Recent orders list (placeholder)
        recent_frame = QFrame()
        recent_frame.setObjectName("recentOrders")
        recent_layout = QVBoxLayout(recent_frame)
        recent_layout.addWidget(QLabel("📋 Recent Orders", objectName="recentTitle"))
        self.recent_list = QLabel("No orders yet")
        self.recent_list.setWordWrap(True)
        recent_layout.addWidget(self.recent_list)
        chart_layout.addWidget(recent_frame, 1)

        layout.addWidget(chart_widget)

    def refresh(self):
        # Update summary
        customers = self.analytics.get_total_customers()
        recent_orders = self.analytics.get_recent_orders(5)
        total_revenue = sum(o.total_amount for o in recent_orders)
        total_orders = len(self.analytics.order_repo.list())
        best = self.analytics.get_best_selling_products(1)
        best_name = best[0].name if best else "N/A"

        self.summary_widgets[0][1].setText(str(customers))
        self.summary_widgets[1][1].setText(f"${total_revenue:.2f}")
        self.summary_widgets[2][1].setText(str(total_orders))
        self.summary_widgets[3][1].setText(best_name)

        # Update chart
        ax = self.figure.add_subplot(111)
        ax.clear()
        data = self.analytics.get_daily_sales(7)
        dates = [d[0] for d in data]
        revenues = [d[1] for d in data]
        ax.plot(dates, revenues, marker='o', color='#3498DB', linewidth=2)
        ax.set_title("Last 7 Days Sales", fontsize=14, fontweight='bold')
        ax.set_xlabel("Date")
        ax.set_ylabel("Revenue ($)")
        ax.grid(True, linestyle='--', alpha=0.6)
        self.figure.tight_layout()
        self.canvas.draw()

        # Recent orders
        if recent_orders:
            text = "<br>".join([f"#{o.order_number} - ${o.total_amount:.2f}" for o in recent_orders[:5]])
        else:
            text = "No recent orders"
        self.recent_list.setText(text)