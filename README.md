# eShop Python

A modern, cross‑platform desktop e‑commerce application built with PySide6, SQLAlchemy, and Pydantic.

## Features
- Product catalog, search, and filtering
- Shopping cart and checkout
- User authentication and session management
- Inventory management with low‑stock alerts
- PDF invoices and receipts
- Product image manager with drag‑and‑drop
- Analytics dashboard with sales charts
- Automated backup and restore
- Dark / light theme
- Desktop notifications

## Installation
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `source venv/bin/activate` (Windows: `venv\Scripts\activate`)
3. Install dependencies: `pip install -r requirements.txt`
4. Run database migrations: `alembic upgrade head`
5. Start the application: `python main.py`

## Packaging
- Windows: `pyinstaller app.spec`
- Linux: `pyinstaller app.spec --onefile`

## Testing
Run `pytest` from the project root.

## Documentation
See the `docs/` folder (generated separately).

## License
MIT
