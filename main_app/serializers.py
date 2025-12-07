from rest_framework import serializers
from .models import Planet

class PlanetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Planet
        fields = ['id', 'name', 'description', 'distance_from_sun', 'radius', 'mass_kg', 'orbital_speed_km_s', 'image_url']
