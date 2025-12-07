from django.db import models
from django.contrib.auth.models import User

class Planet(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    radius = models.FloatField()
    distance_from_sun = models.FloatField()
    mass_kg = models.FloatField(null=True, blank=True)
    orbital_speed_km_s = models.FloatField(null=True, blank=True)
    image_url = models.URLField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True)


    def diameter_km(self):
        return self.radius * 2

    def __str__(self):
        return self.name
