try:
    from plyer import notification as plyer_notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False


def send_desktop_notification(title, message):
    """Send desktop notification using plyer if available."""
    if PLYER_AVAILABLE:
        try:
            plyer_notification.notify(
                title=title,
                message=message,
                app_name="eShop",
                timeout=5
            )
        except Exception as e:
            print(f"Notification failed: {e}")
    else:
        # Fallback: just print to console
        print(f"[NOTIFICATION] {title}: {message}")

