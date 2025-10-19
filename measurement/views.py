from rest_framework import generics, serializers
from .models import Sensor, Measurement
from .serializers import SensorSerializer, MeasurementCreateSerializer, MeasurementSerializer

class SensorListCreateView(generics.ListCreateAPIView):
    """Получение списка датчиков и создание датчика"""
    queryset = Sensor.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            # Для GET запроса (список) - сериализатор без measurements
            class SensorListSerializer(serializers.ModelSerializer):
                class Meta:
                    model = Sensor
                    fields = ['id', 'name', 'description']
            return SensorListSerializer
        else:
            # Для POST запроса (создание) - сериализатор без measurements
            class SensorCreateSerializer(serializers.ModelSerializer):
                class Meta:
                    model = Sensor
                    fields = ['name', 'description']
            return SensorCreateSerializer


class SensorRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    """Получение и обновление датчика (с измерениями)"""
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class MeasurementCreateView(generics.CreateAPIView):
    """Добавление измерения температуры"""
    queryset = Measurement.objects.all()
    serializer_class = MeasurementCreateSerializer