from celery import Celery
from app.core.config import settings

celery = Celery("tasks", broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery.task
def generate_thumbnail(file_path):
    # Dummy long-running job
    print(f"Generating thumbnail for {file_path}")
    return True
