
from rest_framework import viewsets, generics, permissions, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend
from .models import Planet
from .serializers import PlanetSerializer, UserSerializer, CustomTokenObtainPairSerializer
from django.contrib.auth.models import User


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission:
    - Read-only za sve (GET, HEAD, OPTIONS)
    - Write samo za admin superuser
    """
    def has_permission(self, request, view):
        
        if request.method in permissions.SAFE_METHODS:
            return True
        
        
        return request.user and request.user.is_authenticated and request.user.is_superuser


class PlanetViewSet(viewsets.ModelViewSet):
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer
    permission_classes = [IsAdminOrReadOnly]  
    
    
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    filterset_fields = ['created_by']
    ordering_fields = ['name', 'distance_from_sun', 'radius']

    def perform_create(self, serializer):
       
        serializer.save(created_by=self.request.user)
    
    def perform_update(self, serializer):
       
        serializer.save(created_by=self.request.user)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]  

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
