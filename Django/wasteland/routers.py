from rest_framework.routers import DefaultRouter
from .views import (
    SupervivienteViewSet,
    ObjetoViewSet,
    UbicacionViewSet,
    MisionViewSet,
    InventarioViewSet,
    MisionAsignadaViewSet
)

router = DefaultRouter()

# Rutas existentes del Bloque 3
router.register(r'supervivientes', SupervivienteViewSet, basename='superviviente')
router.register(r'objetos', ObjetoViewSet, basename='objeto')

# Nuevas rutas del Bloque 4 (relaciones)
router.register(r'ubicaciones', UbicacionViewSet, basename='ubicacion')
router.register(r'misiones', MisionViewSet, basename='mision')
router.register(r'inventario', InventarioViewSet, basename='inventario')
router.register(r'misiones-asignadas', MisionAsignadaViewSet, basename='mision-asignada')

# Ahora tendrás estas URLs:
# /api/supervivientes/
# /api/objetos/
# /api/ubicaciones/      
# /api/misiones/          
# /api/inventario/        
# /api/misiones-asignadas/ 