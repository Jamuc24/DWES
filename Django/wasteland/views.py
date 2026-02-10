# Herramientas que importamos
from rest_framework.viewsets import ModelViewSet
from .models import Superviviente, Objeto
from .serializers import SupervivienteSerializer, ObjetoSerializer
from .models import Ubicacion, Mision, Inventario, MisionAsignada
from .serializers import UbicacionSerializer, MisionSerializer, InventarioSerializer, MisionAsignadaSerializer

class SupervivienteViewSet(ModelViewSet):
    """
    ¡Esta sola clase hace TODAS estas cosas automáticamente!
    - GET /api/supervivientes/       → Lista todos
    - POST /api/supervivientes/      → Crea uno nuevo
    - GET /api/supervivientes/1/     → Muestra el #1
    - PUT /api/supervivientes/1/     → Actualiza completamente el #1
    - PATCH /api/supervivientes/1/   → Actualiza parcialmente el #1
    - DELETE /api/supervivientes/1/  → Elimina el #1
    """
    queryset = Superviviente.objects.all() 
    serializer_class = SupervivienteSerializer 

class ObjetoViewSet(ModelViewSet):
    """
    Lo mismo pero para Objetos (armas, armaduras, etc.)
    """
    queryset = Objeto.objects.all()
    serializer_class = ObjetoSerializer


class UbicacionViewSet(ModelViewSet):
    """ViewSet para CRUD de Ubicaciones"""
    queryset = Ubicacion.objects.all()
    serializer_class = UbicacionSerializer

class MisionViewSet(ModelViewSet):
    """ViewSet para CRUD de Misiones (con patrón mixto)"""
    queryset = Mision.objects.all()
    serializer_class = MisionSerializer

class InventarioViewSet(ModelViewSet):
    """ViewSet para CRUD de Inventario (relación N:M con through)"""
    queryset = Inventario.objects.all()
    serializer_class = InventarioSerializer

class MisionAsignadaViewSet(ModelViewSet):
    """ViewSet para CRUD de Misiones Asignadas"""
    queryset = MisionAsignada.objects.all()
    serializer_class = MisionAsignadaSerializer