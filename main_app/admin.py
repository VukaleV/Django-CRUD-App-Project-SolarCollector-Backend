from django.contrib import admin
from .models import Planet

class PlanetAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'radius', 'distance_from_sun', 'mass_kg', 'orbital_speed_km_s', 'image_url')
    search_fields = ('name',)  
    list_filter = ('distance_from_sun',)  
    ordering = ('distance_from_sun',)  

admin.site.register(Planet, PlanetAdmin)
