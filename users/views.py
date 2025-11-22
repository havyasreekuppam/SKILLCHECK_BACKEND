# Path: smartjobs/users/views.py
from rest_framework import viewsets, permissions, status # <-- Added status import
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView # <-- Added APIView import
from rest_framework.permissions import AllowAny # <-- Added AllowAny import
from .models import CustomUser, CandidateProfile
from .serializers import UserSerializer, CandidateProfileSerializer

# ---------------- Custom Permission ----------------
class IsUserOrAdmin(permissions.BasePermission):
    """
    Custom permission to allow users to edit their own profile, 
    but only allow admin (staff) to view/edit others.
    """
    def has_object_permission(self, request, view, obj):
        # Allow read permissions (GET, HEAD, OPTIONS) to all
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions (PUT, PATCH, DELETE) are only allowed 
        # to the owner (obj.pk == request.user.pk) OR an admin (is_staff).
        return obj.pk == request.user.pk or request.user.is_staff


# ---------------- 🎯 ADDED: Registration API View ----------------
class RegistrationAPIView(APIView):
    """
    Handles public POST requests to create a new user account.
    """
    # Allows ANY user (unauthenticated) to hit this endpoint
    permission_classes = [AllowAny] 

    def post(self, request):
        # Use the UserSerializer to validate the incoming data (email, password, names)
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Saves the user and hashes the password (UserSerializer must handle password hashing)
        user = serializer.save() 
        
        # You might need to set default flags here if your serializer doesn't handle them
        # user.is_candidate = request.data.get('is_candidate', False) 
        # user.is_employer = request.data.get('is_employer', False)
        # user.save()
        
        # Returns the created user data
        return Response(serializer.data, status=status.HTTP_201_CREATED)

# ---------------- User ViewSet ----------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    
    # ⚠️ Default list access and creation must be restricted:
    def get_permissions(self):
        if self.action == 'list':
            # Only staff can view the full list of users
            permission_classes = [permissions.IsAdminUser]
        elif self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            # Use custom permission for detail actions
            permission_classes = [IsUserOrAdmin]
        else:
            # Creation (POST) is done via RegistrationAPIView, so this is restricted
            permission_classes = [permissions.IsAdminUser] 
            
        return [permission() for permission in permission_classes]

    # /users/me/ endpoint
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


# ---------------- Candidate Profile ViewSet ----------------
class CandidateProfileViewSet(viewsets.ModelViewSet):
    queryset = CandidateProfile.objects.select_related('user').all()
    serializer_class = CandidateProfileSerializer
    
    # Use the same logic: only admin/owner can manipulate profile data
    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [permissions.IsAdminUser]
        elif self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsUserOrAdmin] 
        else:
            permission_classes = [permissions.IsAuthenticated]
            
        return [permission() for permission in permission_classes]
    
    # Filter the queryset to ensure users only see their own profile
    def get_queryset(self):
        if self.request.user.is_staff:
            return CandidateProfile.objects.select_related('user').all()
        return CandidateProfile.objects.filter(user=self.request.user).select_related('user')

    # Automatically set the 'user' field on creation
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)