from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.utils import timezone

# 1. DEFINE A CUSTOM USER MANAGER
class CustomUserManager(BaseUserManager):
    """
    Custom user model manager where email is the unique identifiers 
    for authentication instead of usernames.
    """
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError(('The Email must be set'))
        email = self.normalize_email(email)
        # Note: We do NOT pass username here.
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(('Superuser must have is_superuser=True.'))
            
        # Call the custom create_user method
        return self.create_user(email, password, **extra_fields)


# 2. CUSTOM USER MODEL
class CustomUser(AbstractUser):
    # Remove the default username field
    username = None  

    # Define the email field as unique and required
    email = models.EmailField(unique=True, null=False, blank=False)
    
    is_candidate = models.BooleanField(default=False)
    is_employer = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    # FIX 1: Set the custom manager
    objects = CustomUserManager() 

    # FIX 2: Set email as the USERNAME_FIELD
    USERNAME_FIELD = 'email' 
    
    # REQUIRED_FIELDS are the fields prompted when creating a superuser.
    REQUIRED_FIELDS = [] 

    def __str__(self):
        return self.email 


# Candidate profile model (Rest remains the same)
class CandidateProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    experience = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.user.email}'s profile"