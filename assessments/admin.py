# Path: smartjobs/assessments/admin.py
from django.contrib import admin
from .models import Assessment, Question, AssessmentResult

admin.site.register(Assessment)
admin.site.register(Question)
admin.site.register(AssessmentResult)
