from rest_framework import serializers
from .models import Tarea, Alumno


class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = '__all__'


class AlumnoSerializer(serializers.ModelSerializer):
    tareas = TareaSerializer(many=True)

    class Meta:
        model = Alumno
        fields = '__all__'

class AlumnoWriteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Alumno
        fields = '__all__'
        
    def create(self, validated_data):
        tarea=validated_data.pop('tareas',[])
        alumno=Alumno.objects.create(**validated_data)
        alumno.tareas.set(tarea)
        return alumno
    
    def update(self, instance, validated_data):
        tarea=validated_data.pop('tareas',[])
        for attr, value in validated_data.items():
            setattr(instance,attr,value)
        instance.save()
        if tarea:
            instance.tareas.set(tarea)
        return instance
