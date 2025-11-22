# Path: smartjobs/users/serializers.py
from rest_framework import serializers
from .models import CustomUser, CandidateProfile

# Serializer for creating/viewing user accounts
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        
        # 1. FIX: Added 'password' field for sign-up/login
        # 2. FIX: Removed 'username' (which you deleted from the model)
        # 3. 'role' is not a model field, so we omit it or calculate it separately if needed
        fields = ['id', 'email', 'first_name', 'last_name', 'password', 'is_candidate', 'is_employer']
        
        # 4. CRUCIAL FIX: Password must be 'write_only' and not returned in responses
        extra_kwargs = {
            'password': {'write_only': True} 
        }

    # 5. CRUCIAL FIX: Override the create method to hash the password before saving (Fixes 500 Error)
    def create(self, validated_data):
        # The CustomUser model expects to be created via create_user() for password hashing
        user = CustomUser.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            is_candidate=validated_data.get('is_candidate', False),
            is_employer=validated_data.get('is_employer', False)
        )
        return user


# CandidateProfileSerializer remains largely the same, but fields are updated
class CandidateProfileSerializer(serializers.ModelSerializer):
    # This displays the full user object when fetching the profile
    user = UserSerializer(read_only=True)
    # This allows setting the user ForeignKey during creation
    user_id = serializers.PrimaryKeyRelatedField(
        source='user', 
        queryset=CustomUser.objects.all(), 
        write_only=True
    )

    class Meta:
        model = CandidateProfile
        fields = ['id', 'user', 'user_id', 'skills', 'experience', 'education', 'competency_score']