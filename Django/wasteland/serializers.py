# wasteland/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Superviviente, Perfil, Ubicacion, Objeto, Inventario, Mision, MisionAsignada

# ==================== SERIALIZADORES BÁSICOS ====================

class UserSerializer(serializers.ModelSerializer):
    """Serializador para el modelo User de Django"""
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']
        read_only_fields = ['id']

class ObjetoSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Objeto (armas, armaduras, medicina, etc.)"""
    class Meta:
        model = Objeto
        fields = '__all__'
    
    def validate_valor(self, value):
        """El valor no puede ser negativo"""
        if value < 0:
            raise serializers.ValidationError("El valor no puede ser negativo")
        return value

class UbicacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ubicacion
        fields = ['id', 'nombre', 'descripcion', 'nivel_peligro', 
                 'tiene_comerciantes', 'nivel_radiacion']

# ==================== SERIALIZADORES PARA RELACIONES ====================

class InventarioSerializer(serializers.ModelSerializer):
    """Serializador para Inventario (N:M con through)"""
    objeto_nombre = serializers.CharField(source='objeto.nombre', read_only=True)
    objeto_tipo = serializers.CharField(source='objeto.tipo', read_only=True)
    
    class Meta:
        model = Inventario
        fields = ['id', 'superviviente', 'objeto', 'objeto_nombre', 
                 'objeto_tipo', 'cantidad', 'equipado']

class MisionAsignadaSerializer(serializers.ModelSerializer):
    """Serializador para MisionAsignada (N:M con through)"""
    mision_titulo = serializers.CharField(source='mision.titulo', read_only=True)
    superviviente_nombre = serializers.CharField(source='superviviente.nombre_mostrado', read_only=True)
    
    class Meta:
        model = MisionAsignada
        fields = ['id', 'mision', 'mision_titulo', 'superviviente', 
                 'superviviente_nombre', 'fecha_asignacion', 'progreso']

# ==================== SERIALIZADOR PRINCIPAL MEJORADO ====================

class SupervivienteSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Superviviente"""
    
    usuario_info = UserSerializer(source='usuario', read_only=True)
    esta_sano = serializers.BooleanField(read_only=True)
    nombre_mostrado = serializers.CharField(read_only=True)
    necesita_medicina = serializers.BooleanField(read_only=True)
    
    # ✅ AHORA estos serializadores YA ESTÁN DEFINIDOS ARRIBA
    inventario = InventarioSerializer(source='objetos_inventario', many=True, read_only=True)
    misiones_activas = MisionAsignadaSerializer(source='misiones_asignadas', many=True, read_only=True)

    class Meta:
        model = Superviviente
        fields = [
            # Datos del usuario de Django
            'usuario', 'usuario_info',
            
            # Datos que ponemos al crear el superviviente
            'nombre', 'apellido', 'numero_vault', 'nivel', 'caps',
            'salud', 'radiacion',
            
            # Datos que se ponen solos
            'fecha_creacion', 'fecha_actualizacion',
            
            # Datos procedentes de funciones
            'esta_sano', 'nombre_mostrado', 'necesita_medicina',

            # ✅ AÑADE ESTOS DOS CAMPOS NUEVOS (relaciones del Bloque 4)
            'inventario', 'misiones_activas'
        ]
        read_only_fields = ['fecha_creacion', 'fecha_actualizacion']
    
    def validate_salud(self, value):
        """Validación personalizada para salud"""
        if value < 0 or value > 100:
            raise serializers.ValidationError("La salud debe estar entre 0 y 100")
        return value
    
    def validate_radiacion(self, value):
        """Validación personalizada para radiación"""
        if value < 0 or value > 100:
            raise serializers.ValidationError("La radiación debe estar entre 0 y 100")
        return value
    
    def validate_nivel(self, value):
        """Validación personalizada para nivel"""
        if value < 1 or value > 50:
            raise serializers.ValidationError("El nivel debe estar entre 1 y 50")
        return value
    
    def create(self, validated_data):
        """
        Sobrescribimos el método create para manejar la creación de usuario
        si no se proporciona uno
        """
        # Si no viene usuario en los datos validados, creamos uno automático
        if 'usuario' not in validated_data:
            from django.contrib.auth.models import User
            import time
            
            # Generar nombre de usuario único basado en timestamp
            timestamp = int(time.time())
            username = f"jugador_{timestamp}"
            
            # Crear usuario automático
            usuario = User.objects.create_user(
                username=username,
                password='temp_password_123',  # Contraseña temporal
                email=f'{username}@ejemplo.com'
            )
            
            # Añadir el usuario a los datos validados
            validated_data['usuario'] = usuario
        
        # Llamar al create original de ModelSerializer (guarda el Superviviente)
        return super().create(validated_data)

# ==================== SERIALIZADOR CON PATRÓN MIXTO ====================

class MisionSerializer(serializers.ModelSerializer):
    """Serializador para Mision con PATRÓN MIXTO (1:N)"""
    # PATRÓN MIXTO: un campo para leer, otro para escribir
    ubicacion_info = UbicacionSerializer(
        source='ubicacion',
        read_only=True  # Solo para lectura (GET)
    )
    
    ubicacion_id = serializers.PrimaryKeyRelatedField(
        queryset=Ubicacion.objects.all(),
        source='ubicacion', 
        write_only=True,  # Solo para escritura (POST/PUT)
        allow_null=True,
        required=False
    )
    
    class Meta:
        model = Mision
        fields = ['id', 'titulo', 'descripcion', 'ubicacion_id', 
                 'ubicacion_info', 'recompensa_caps', 'dificultad', 
                 'estado', 'fecha_creacion']
        read_only_fields = ['fecha_creacion']