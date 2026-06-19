import os
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from app.models import Order

class InvoiceGenerator:
    def generate_invoice(self, order: Order, invoice_number: str) -> str:
        # Ensure directory exists
        os.makedirs("exports/invoices", exist_ok=True)
        path = f"exports/invoices/invoice_{order.id}_{datetime.now().strftime('%Y%m%d')}.pdf"
        c = canvas.Canvas(path, pagesize=A4)
        width, height = A4

        # Header
        c.setFont("Helvetica-Bold", 16)
        c.drawString(1*inch, height-1*inch, f"Invoice #{invoice_number}")
        c.setFont("Helvetica", 12)
        c.drawString(1*inch, height-1.5*inch, f"Order: {order.order_number}")
        c.drawString(1*inch, height-2*inch, f"Date: {order.created_at.strftime('%Y-%m-%d %H:%M')}")
        c.drawString(1*inch, height-2.5*inch, f"Customer: {order.user.full_name or order.user.username}")

        # Table header
        y = height - 3.5*inch
        c.drawString(1*inch, y, "Product")
        c.drawString(4*inch, y, "Qty")
        c.drawString(5*inch, y, "Unit Price")
        c.drawString(6.5*inch, y, "Total")
        y -= 0.3*inch

        for item in order.items:
            c.drawString(1*inch, y, item.product.name[:30])
            c.drawString(4*inch, y, str(item.quantity))
            c.drawString(5*inch, y, f"${item.price:.2f}")
            c.drawString(6.5*inch, y, f"${item.price * item.quantity:.2f}")
            y -= 0.3*inch

        # Total
        c.drawString(5*inch, y-0.3*inch, f"TOTAL: ${order.total_amount:.2f}")

        c.save()
        return path
