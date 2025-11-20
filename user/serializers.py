from rest_framework.serializers import ModelSerializer, Serializer, EmailField, CharField

from .models import User


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class LoginSerializer(Serializer):
    email = EmailField()
    password = CharField(write_only=True)