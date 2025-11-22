# Path: smartjobs/dashboards/models.py
from django.db import models

class DashboardReport(models.Model):
    title = models.CharField(max_length=255)
    data = models.JSONField(default=dict, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
