from django.contrib import admin
from .models import Job, Application

# Register models with admin
admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'posted_by', 'created_at')
    search_fields = ('title', 'company', 'location', 'description')
    list_filter = ('company', 'location', 'created_at')


admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job', 'applicant', 'status', 'applied_at')
    search_fields = ('job__title', 'applicant__username')
    list_filter = ('status', 'applied_at')
