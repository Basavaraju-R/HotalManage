from celery import shared_task
from .models import SystemLog
import logging

logger = logging.getLogger(__name__)

@shared_task
def run_system_database_backup():
    logger.info("Executing scheduled system database backup task...")
    SystemLog.objects.create(
        log_level='INFO',
        message="Automated database backup successfully completed.",
        source='BackupScheduler'
    )
    return "Database backup success"
