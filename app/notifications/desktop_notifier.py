from plyer import notification

def send_desktop_notification(title, message):
    notification.notify(
        title=title,
        message=message,
        app_name="eShop",
        timeout=5
    )
