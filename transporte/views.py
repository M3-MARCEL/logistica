from django.shortcuts import render
def home(request):
    return render(request, 'transporte/home.html')
from rest_framework import viewsets, permissions, filters
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho
from .serializers import (
    ClienteSerializer, CargaSerializer, VehiculoSerializer, AeronaveSerializer,
    ConductorSerializer, PilotoSerializer, RutaSerializer, DespachoSerializer
)

class IsStaffOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'razon_social']

# Repite para los demás
class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.select_related('cliente').all()
    serializer_class = CargaSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['descripcion', 'cliente__nombre']

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['placa', 'modelo']

class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [IsStaffOrReadOnly]

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [IsStaffOrReadOnly]

class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [IsStaffOrReadOnly]

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['origen', 'destino', 'codigo']

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.select_related('carga', 'ruta', 'vehiculo', 'aeronave').all()
    serializer_class = DespachoSerializer
    permission_classes = [permissions.IsAuthenticated]  # según rúbrica: registro de despachos requiere auth
    filter_backends = [filters.SearchFilter]
    search_fields = ['referencia', 'ruta__codigo', 'carga__descripcion']