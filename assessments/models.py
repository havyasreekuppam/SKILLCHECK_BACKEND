# Path: smartjobs/assessments/models.py
from django.db import models
from django.conf import settings

class Assessment(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    max_score = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Question(models.Model):
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    weight = models.FloatField(default=1.0)

    def __str__(self):
        return f"Q: {self.text[:40]}"

class AssessmentResult(models.Model):
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='results')
    candidate = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='assessment_results')
    score = models.FloatField()
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate} - {self.assessment} ({self.score})"
