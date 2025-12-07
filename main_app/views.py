from rest_framework import generics, viewsets
from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import Planet
from .serializers import PlanetSerializer


class PlanetListCreate(generics.ListCreateAPIView):
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer


class PlanetDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer
    lookup_field = 'id'


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_superuser


class PlanetViewSet(viewsets.ModelViewSet):
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer
    permission_classes = [IsAdminOrReadOnly]

    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
