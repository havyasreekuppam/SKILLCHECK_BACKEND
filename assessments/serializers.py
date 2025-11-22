# Path: smartjobs/assessments/serializers.py
from rest_framework import serializers
from .models import Assessment, Question, AssessmentResult

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'assessment', 'text', 'weight']

class AssessmentSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(read_only=True, many=True)
    class Meta:
        model = Assessment
        fields = ['id', 'title', 'description', 'max_score', 'questions', 'created_at']

class AssessmentResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentResult
        fields = ['id', 'assessment', 'candidate', 'score', 'taken_at']
