from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect # <-- FIX: Import redirect from django.shortcuts!

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# ... (The rest of your code remains the same) ...
# The root_redirect function will now work correctly.
# Define the root redirect function to avoid the 404 on the base path (/)
def root_redirect(request):
    return redirect('api/courses/') 

urlpatterns = [
    # 1. ROOT PATH FIX (Redirects / to /api/courses/)
    path('', root_redirect), 
    
    # 2. ADMIN PATH
    path('admin/', admin.site.urls),  
    
    # 3. JWT AUTHENTICATION ENDPOINTS (FOR LOGIN)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # 4. ALL APPLICATION ENDPOINTS
    path('api/', include('jobs.urls')), 
    path('api/', include('courses.urls')),
    path('api/', include('users.urls')),
    path('api/', include('assessments.urls')),
    path('api/', include('dashboards.urls')),
]