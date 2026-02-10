from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend  # NUEVO: para filtros
from rest_framework.filters import SearchFilter, OrderingFilter  # NUEVO: búsqueda y ordenación
from rest_framework.permissions import AllowAny

# Importar filtros personalizados (debes crear filters.py primero)
from .filters import SupervivienteFilter, ObjetoFilter, MisionFilter  # NUEVO

# Importar modelos
from .models import Superviviente, Objeto, Ubicacion, Mision, Inventario, MisionAsignada

# Importar serializadores
from .serializers import (
    SupervivienteSerializer, ObjetoSerializer, UbicacionSerializer,
    MisionSerializer, InventarioSerializer, MisionAsignadaSerializer
)


class SupervivienteViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Supervivientes con filtros avanzados
    """
    queryset = Superviviente.objects.all()
    serializer_class = SupervivienteSerializer
    permission_classes = [AllowAny]  # Temporal
    
    # ============ FILTROS BLOQUE 5 ============
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = SupervivienteFilter  # Filtros personalizados
    search_fields = ['nombre', 'apellido', 'numero_vault', 'usuario__username']
    ordering_fields = ['nivel', 'salud', 'radiacion', 'caps', 'fecha_creacion']
    ordering = ['-fecha_creacion']  # Orden por defecto: más reciente primero

class ObjetoViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Objetos con filtros avanzados
    """
    queryset = Objeto.objects.all()
    serializer_class = ObjetoSerializer
    permission_classes = [AllowAny]  # Temporal
    
    # ============ FILTROS BLOQUE 5 ============
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ObjetoFilter  # Filtros personalizados
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre', 'valor', 'peso', 'rareza']
    ordering = ['nombre']  # Orden por defecto: alfabético

class UbicacionViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Ubicaciones
    """
    queryset = Ubicacion.objects.all()
    serializer_class = UbicacionSerializer
    permission_classes = [AllowAny]  # Temporal
    
    # ============ FILTROS BLOQUE 5 ============
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre', 'nivel_peligro', 'nivel_radiacion']
    ordering = ['nombre']  # Orden por defecto: alfabético


class MisionViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Misiones con patrón mixto y filtros
    """
    queryset = Mision.objects.all()
    serializer_class = MisionSerializer
    permission_classes = [AllowAny]  # Temporal
    
    # ============ FILTROS BLOQUE 5 ============
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = MisionFilter  # Filtros personalizados
    search_fields = ['titulo', 'descripcion']
    ordering_fields = ['titulo', 'recompensa_caps', 'dificultad', 'fecha_creacion']
    ordering = ['-fecha_creacion']  # Orden por defecto: más reciente primero


class InventarioViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Inventario (relación N:M con through)
    """
    queryset = Inventario.objects.all()
    serializer_class = InventarioSerializer
    permission_classes = [AllowAny]  # Temporal


class MisionAsignadaViewSet(ModelViewSet):
    """
    ViewSet para CRUD de Misiones Asignadas
    """
    queryset = MisionAsignada.objects.all()
    serializer_class = MisionAsignadaSerializer
    permission_classes = [AllowAny]  # Temporal