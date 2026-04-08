"""
Celery application for LMS.
"""
import os

from celery import Celery
from celery.signals import task_postrun

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tools.settings")

app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
app.conf.task_always_eager = False

@task_postrun.connect
def close_db_connections(**kwargs):
    from django import db

    db.connections.close_all()


@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
