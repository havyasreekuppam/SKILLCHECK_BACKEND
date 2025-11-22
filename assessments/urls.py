# Path: smartjobs/assessments/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssessmentViewSet, QuestionViewSet, AssessmentResultViewSet

router = DefaultRouter()
router.register(r'assessments', AssessmentViewSet)
router.register(r'questions', QuestionViewSet)
router.register(r'results', AssessmentResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
