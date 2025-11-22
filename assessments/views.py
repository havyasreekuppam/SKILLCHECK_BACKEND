# Path: smartjobs/assessments/views.py
from rest_framework import viewsets, permissions
from .models import Assessment, Question, AssessmentResult
from .serializers import AssessmentSerializer, QuestionSerializer, AssessmentResultSerializer

# --- Custom Permissions (Highly Recommended for Security) ---
# This is a custom permission class that will check if the user is 
# either a staff member or a superuser (for managing questions/assessments).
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

class AssessmentViewSet(viewsets.ModelViewSet):
    queryset = Assessment.objects.all()
    serializer_class = AssessmentSerializer
    # Only staff can create/edit assessments, anyone can view them.
    permission_classes = [IsStaffOrReadOnly] 
    
    # NOTE: You can also use [permissions.IsAdminUser | permissions.IsAuthenticatedOrReadOnly]
    #       if you prefer the built-in way, but IsStaffOrReadOnly is cleaner here.


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    # Only staff can create/edit questions, anyone can view them.
    permission_classes = [IsStaffOrReadOnly]


class AssessmentResultViewSet(viewsets.ModelViewSet):
    queryset = AssessmentResult.objects.select_related('candidate', 'assessment').all()
    serializer_class = AssessmentResultSerializer
    
    # Requires authentication for ANY action (viewing or submitting results).
    permission_classes = [permissions.IsAuthenticated]
    
    # ⚠️ Security Improvement: Filter results to only show the logged-in user's results
    def get_queryset(self):
        # Admins see all results; regular users only see their own.
        if self.request.user.is_staff:
            return AssessmentResult.objects.select_related('candidate', 'assessment').all()
        # Assuming 'candidate' is the ForeignKey to the CustomUser model
        return AssessmentResult.objects.filter(candidate=self.request.user)