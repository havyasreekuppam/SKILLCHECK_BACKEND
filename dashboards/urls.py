# Path: smartjobs/dashboards/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DashboardReportViewSet

router = DefaultRouter()


router.register(r'reports', DashboardReportViewSet, basename='dashboard-report') 

urlpatterns = [
    path('', include(router.urls)),
]