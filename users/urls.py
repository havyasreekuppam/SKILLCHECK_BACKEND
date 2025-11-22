# Path: smartjobs/users/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CandidateProfileViewSet, RegistrationAPIView # <-- Ensure RegistrationAPIView is imported

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='users')
router.register(r'profiles', CandidateProfileViewSet, basename='profiles')

urlpatterns = [
    # 🎯 FIX 1: Add the public registration path
    path('register/', RegistrationAPIView.as_view(), name='user-register'),
    
    # FIX 2: Include the router URLs under the empty path
    path('', include(router.urls)), 
]