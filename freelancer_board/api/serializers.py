from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from users.models import Company, FreelancerProfile, EmployerProfile
from jobs.models import Category, Region, Job, Application

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True)

    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all(), message="This email already exists")]
    )

    class Meta:
        model = User
        fields = ["username", "email", "password", "password2", "role"]

    def validate(self, attrs):

        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password": "Passwords do not match"})

        if attrs["role"] not in ["freelancer", "employer"]:
            raise serializers.ValidationError({"role": "Invalid user role"})

        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password")
        user = User.objects.create_user(password=password, **validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role"]



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ["id", "name", "description", "region", "website"]


class FreelancerProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role="freelancer"), source="user", write_only=True
    )

    class Meta:
        model = FreelancerProfile
        fields = ["id", "user", "user_id", "speciality", "skills", "experience_years"]


class EmployerProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role="employer"), source="user", write_only=True
    )

    class Meta:
        model = EmployerProfile
        fields = ["id", "user", "user_id", "company", "position"]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ["id", "name"]


class JobSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Job
        fields = "__all__"
        read_only_fields = ["created_by", "created_at"]

class ApplicationSerializer(serializers.ModelSerializer):
    freelancer = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Application
        fields = "__all__"
        read_only_fields = ["freelancer", "status", "created_at"]

    def validate(self, attrs):
        user = self.context["request"].user
        job = attrs.get("job")

        if Application.objects.filter(job=job, freelancer=user).exists():
            raise serializers.ValidationError("You already applied to this job.")
        return attrs