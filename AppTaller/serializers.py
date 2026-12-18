from rest_framework import serializers
from AppTaller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

    def validate_rut(self, value):
        if ' ' in value:
            raise serializers.ValidationError('El RUT no puede tener espacios.')

        rut = value.replace('.', '').upper()
        partes = rut.split('-')
        if len(partes) != 2:
            raise serializers.ValidationError('El RUT debe incluir guion verificador (ej: 12345678-9).')

        cuerpo, dv = partes
        if not cuerpo.isdigit() or len(cuerpo) < 7 or len(dv) != 1 or not (dv.isdigit() or dv == 'K'):
            raise serializers.ValidationError('El formato del RUT no es valido.')

        consulta = Cliente.objects.filter(rut=rut)
        if self.instance:
            consulta = consulta.exclude(pk=self.instance.pk)
        if consulta.exists():
            raise serializers.ValidationError('Ya existe un cliente con este RUT.')

        return rut


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = '__all__'


class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source='propietario.nombre', read_only=True)

    class Meta:
        model = Vehiculo
        fields = '__all__'

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError('El anio debe estar entre 1960 y 2027.')
        return value

    def validate_patente(self, value):
        patente = value.strip().upper()
        if len(patente) < 6 or not patente.isalnum():
            raise serializers.ValidationError('La patente debe tener al menos 6 caracteres alfanumericos.')

        consulta = Vehiculo.objects.filter(patente=patente)
        if self.instance:
            consulta = consulta.exclude(pk=self.instance.pk)
        if consulta.exists():
            raise serializers.ValidationError('Ya existe un vehiculo con esta patente.')

        return patente


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source='vehiculo.patente', read_only=True)
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = '__all__'

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError('El costo total debe ser mayor a 0.')
        return value

    def validate(self, data):
        categoria = data.get('categoria')
        if categoria is None and self.instance:
            categoria = self.instance.categoria
        if categoria and not categoria.activa:
            raise serializers.ValidationError(
                {'categoria': 'No se puede asociar una orden a una categoria inactiva.'}
            )

        estado = data.get('estado')
        if estado is None and self.instance:
            estado = self.instance.estado

        diagnostico = data.get('diagnostico')
        if diagnostico is None and self.instance:
            diagnostico = self.instance.diagnostico

        if estado == 'FINALIZADA' and len((diagnostico or '').strip()) < 15:
            raise serializers.ValidationError(
                {'diagnostico': 'Para finalizar la orden el diagnostico debe tener al menos 15 caracteres.'}
            )

        return data