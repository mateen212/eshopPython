from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget

class OrdersView(QWidget):
    def __init__(self, order_service):
        super().__init__()
        self.order_service = order_service
        layout = QVBoxLayout()
        self.order_list = QListWidget()
        layout.addWidget(self.order_list)
        self.setLayout(layout)

    def refresh(self):
        # Refresh orders (stub)
        self.order_list.clear()
        self.order_list.addItem("Orders refreshed (stub)")