from rest_framework import serializers
from .models import Sensor, Measurement

# Сериализатор для отображения измерений (без поля sensor)
class MeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Measurement
        fields = ['temperature', 'created_at']

# Сериализатор для создания измерений (с полем sensor)
class MeasurementCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Measurement
        fields = ['sensor', 'temperature']

class SensorSerializer(serializers.ModelSerializer):
    measurements = MeasurementSerializer(
        read_only=True, 
        many=True, 
        source='measurements.all'
    )
    
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']