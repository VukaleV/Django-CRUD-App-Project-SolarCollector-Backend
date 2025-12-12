from rest_framework import serializers
from .models import Planet
from django.contrib.auth.models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class PlanetSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Planet
        fields = [
            'id',
            'name',
            'description',
            'distance_from_sun',
            'radius',
            'mass_kg',
            'orbital_speed_km_s',
            'image_url',
            'created_by'
        ]

    def validate(self, data):
        float_fields = ['mass_kg', 'orbital_speed_km_s']

        for f in float_fields:
            if data.get(f) == "":
                data[f] = None

        return data


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        token['is_superuser'] = user.is_superuser
        token['user_id'] = user.id
        return token
