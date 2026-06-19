from apscheduler.schedulers.background import BackgroundScheduler
from loguru import logger

scheduler = BackgroundScheduler()

def start_scheduler(backup_service, notification_service):
    # Schedule daily backup
    scheduler.add_job(
        backup_service.create_backup,
        'interval',
        hours=24,
        args=[True],
        id='daily_backup'
    )
    scheduler.start()
    logger.info("Scheduler started")
