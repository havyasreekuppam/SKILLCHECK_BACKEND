# Path: smartjobs/dashboards/serializers.py
from rest_framework import serializers
from .models import DashboardReport

class DashboardReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = DashboardReport
        fields = ['id', 'title', 'data', 'generated_at']
