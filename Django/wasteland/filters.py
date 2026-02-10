import django_filters
from .models import Superviviente, Objeto, Mision

class SupervivienteFilter(django_filters.FilterSet):
    """Filtros avanzados para Supervivientes"""
    
    # Filtros por rango (mínimo y máximo)
    nivel_min = django_filters.NumberFilter(
        field_name='nivel', 
        lookup_expr='gte',  # greater than or equal (>=)
        label='Nivel mínimo'
    )
    nivel_max = django_filters.NumberFilter(
        field_name='nivel', 
        lookup_expr='lte',  # less than or equal (<=)
        label='Nivel máximo'
    )
    
    salud_min = django_filters.NumberFilter(
        field_name='salud', 
        lookup_expr='gte',
        label='Salud mínima'
    )
    salud_max = django_filters.NumberFilter(
        field_name='salud', 
        lookup_expr='lte',
        label='Salud máxima'
    )
    
    radiacion_min = django_filters.NumberFilter(
        field_name='radiacion', 
        lookup_expr='gte',
        label='Radiación mínima'
    )
    radiacion_max = django_filters.NumberFilter(
        field_name='radiacion', 
        lookup_expr='lte',
        label='Radiación máxima'
    )
    
    caps_min = django_filters.NumberFilter(
        field_name='caps', 
        lookup_expr='gte',
        label='Caps mínimos'
    )
    caps_max = django_filters.NumberFilter(
        field_name='caps', 
        lookup_expr='lte',
        label='Caps máximos'
    )
    
    # Filtro por vault (búsqueda parcial)
    vault = django_filters.CharFilter(
        field_name='numero_vault',
        lookup_expr='icontains',  # No sensible a mayúsculas
        label='Número de Vault (contiene)'
    )
    
    # Filtro por necesidad de medicina (personalizado)
    necesita_medicina = django_filters.BooleanFilter(
        method='filter_necesita_medicina',
        label='¿Necesita medicina?'
    )
    
    def filter_necesita_medicina(self, queryset, name, value):
        """Filtro personalizado basado en la propiedad del modelo"""
        if value:
            # Necesita medicina si radiacion > 30 o salud < 50
            return queryset.filter(
                radiacion__gt=30
            ) | queryset.filter(
                salud__lt=50
            )
        # No necesita medicina
        return queryset.filter(
            radiacion__lte=30,
            salud__gte=50
        )
    
    class Meta:
        model = Superviviente
        fields = {
            'nivel': ['exact'],
            'salud': ['exact'],
            'radiacion': ['exact'],
            'numero_vault': ['exact'],
        }

class ObjetoFilter(django_filters.FilterSet):
    """Filtros para Objetos"""
    
    valor_min = django_filters.NumberFilter(
        field_name='valor', 
        lookup_expr='gte',
        label='Valor mínimo'
    )
    valor_max = django_filters.NumberFilter(
        field_name='valor', 
        lookup_expr='lte',
        label='Valor máximo'
    )
    
    peso_min = django_filters.NumberFilter(
        field_name='peso', 
        lookup_expr='gte',
        label='Peso mínimo'
    )
    peso_max = django_filters.NumberFilter(
        field_name='peso', 
        lookup_expr='lte',
        label='Peso máximo'
    )
    
    class Meta:
        model = Objeto
        fields = {
            'tipo': ['exact'],
            'rareza': ['exact'],
            'valor': ['exact'],
            'peso': ['exact'],
        }

class MisionFilter(django_filters.FilterSet):
    """Filtros para Misiones"""
    
    recompensa_min = django_filters.NumberFilter(
        field_name='recompensa_caps', 
        lookup_expr='gte',
        label='Recompensa mínima'
    )
    recompensa_max = django_filters.NumberFilter(
        field_name='recompensa_caps', 
        lookup_expr='lte',
        label='Recompensa máxima'
    )
    
    class Meta:
        model = Mision
        fields = {
            'dificultad': ['exact'],
            'estado': ['exact'],
            'ubicacion': ['exact'],
        }