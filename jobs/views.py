# Path: smartjobs/jobs/views.py
from rest_framework import viewsets, permissions
from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer

# --- Custom Permission (Reused from assessments/courses) ---
# Allows read access to anyone, but write access (POST, PUT, DELETE) only to staff/admins.
class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

# ---------------- Job ViewSet ----------------
class JobViewSet(viewsets.ModelViewSet):
    # Rationale: Anyone should be able to view jobs (GET). Only staff should post/edit jobs.
    permission_classes = [IsStaffOrReadOnly] 
    queryset = Job.objects.all().order_by('-created_at')
    serializer_class = JobSerializer

    # Ensure the 'posted_by' field is automatically set to the logged-in staff member
    def perform_create(self, serializer):
        # This will only execute if the user is staff (due to IsStaffOrReadOnly)
        serializer.save(posted_by=self.request.user)


# ---------------- Application ViewSet ----------------
class ApplicationViewSet(viewsets.ModelViewSet):
    # Rationale: Only logged-in users can apply or manage their applications.
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ApplicationSerializer

    # ⚠️ Security Improvement: Filter the queryset.
    # Users can only see and interact with their own applications.
    def get_queryset(self):
        user = self.request.user
        
        # Staff/Admin can view all applications
        if user.is_staff:
            return Application.objects.all().order_by('-applied_at')
        
        # Regular users only see their own applications (filter by applicant field)
        return Application.objects.filter(applicant=user).order_by('-applied_at')

    # Ensure the 'applicant' field is automatically set to the logged-in user
    def perform_create(self, serializer):
        serializer.save(applicant=self.request.user)