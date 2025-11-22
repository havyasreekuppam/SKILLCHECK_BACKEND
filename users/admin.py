# users/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    # Fieldsets for editing/viewing existing users
    fieldsets = (
        (None, {'fields': ('email', 'password')}),  # Replaced 'username' with 'email'
        ('Personal info', {'fields': ('first_name', 'last_name', 'is_candidate', 'is_employer')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined', 'created_at')}),
    )
    
    # Fieldsets for creating a new user in the Admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            # Replaced 'username' with 'email'
            'fields': ('email', 'password', 'is_staff', 'is_superuser', 'is_candidate', 'is_employer'),
        }),
    )
    
    # FIX: Replace 'username' in display lists and filters
    list_display = ('email', 'first_name', 'last_name', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'is_candidate', 'is_employer')
    search_fields = ('email',)
    
    # FIX: Replace 'username' in ordering
    ordering = ('email',) 

# Register the model with your custom Admin class
admin.site.register(CustomUser, CustomUserAdmin)