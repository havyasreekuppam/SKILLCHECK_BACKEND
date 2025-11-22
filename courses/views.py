# Path: smartjobs/courses/views.py
from rest_framework import viewsets, permissions
from .models import Course, Enrollment
from .serializers import CourseSerializer, EnrollmentSerializer
# -------------------------------------------------------------


# --- Custom Permission (for CourseViewSet) ---
# Defined here for completeness, or place it in a utility file if preferred.
class IsStaffOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow read access to anyone, 
    but write access (POST, PUT, DELETE) only to staff users.
    """
    def has_permission(self, request, view):
        # Allow GET, HEAD, OPTIONS requests for all users
        if request.method in permissions.SAFE_METHODS:
            return True
        # Allow write permissions only to staff users
        return request.user and request.user.is_staff

# -------------------------------------------------------------

class CourseViewSet(viewsets.ModelViewSet):
    # Only staff can create/edit course content, but anyone can view the content.
    permission_classes = [IsStaffOrReadOnly] 
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

# -------------------------------------------------------------

class EnrollmentViewSet(viewsets.ModelViewSet):
    # Requires authentication for ANY action.
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = EnrollmentSerializer
    
    def get_queryset(self):
        # Allow staff (admin) to see ALL enrollments
        if self.request.user.is_staff:
            # The select_related() was in your original code, keep it for performance
            return Enrollment.objects.select_related('user', 'course').all()
        
        # Regular users only see their own enrollments
        return Enrollment.objects.filter(user=self.request.user).select_related('user', 'course')