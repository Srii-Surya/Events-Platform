from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile


class SignupSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField()
    role = serializers.ChoiceField(
        choices=['SEEKER', 'FACILITATOR']
    )

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data['email'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        UserProfile.objects.create(
            user=user,
            role=validated_data['role']
        )

        return user