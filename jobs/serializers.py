from rest_framework import serializers
from .models import Job, Application
from users.models import CustomUser

# ---------------- Job Serializer ----------------
class JobSerializer(serializers.ModelSerializer):
    posted_by_id = serializers.PrimaryKeyRelatedField(
        source='posted_by', 
        queryset=CustomUser.objects.all(), 
        write_only=True, 
        required=False
    )
    posted_by_username = serializers.CharField(source='posted_by.username', read_only=True)

    class Meta:
        model = Job
        fields = [
            'id', 'title', 'description', 'required_skills', 'experience_required',
            'company', 'location', 'posted_by', 'posted_by_id', 'posted_by_username',
            'created_at'
        ]
        read_only_fields = ['id', 'posted_by', 'posted_by_username', 'created_at']


# ---------------- Application Serializer ----------------
class ApplicationSerializer(serializers.ModelSerializer):
    applicant_id = serializers.PrimaryKeyRelatedField(
        source='applicant',
        queryset=CustomUser.objects.all(),
        write_only=True
    )
    job_id = serializers.PrimaryKeyRelatedField(
        source='job',
        queryset=Job.objects.all(),
        write_only=True
    )
    applicant_username = serializers.CharField(source='applicant.username', read_only=True)
    job_title = serializers.CharField(source='job.title', read_only=True)

    class Meta:
        model = Application
        fields = [
            'id', 'job', 'job_id', 'job_title',
            'applicant', 'applicant_id', 'applicant_username',
            'resume', 'cover_letter', 'status', 'applied_at'
        ]
        read_only_fields = ['id', 'job', 'applicant', 'applicant_username', 'job_title', 'applied_at']
