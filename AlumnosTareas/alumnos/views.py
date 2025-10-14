from django.shortcuts import render
from rest_framework import viewsets
from .models import Tarea, Alumno
from .serializers import TareaSerializer, AlumnoSerializer, AlumnoWriteSerializer

# Create your views here.


class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer


class AlumnoViewSet(viewsets.ModelViewSet):
    queryset = Alumno.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return AlumnoSerializer
        return AlumnoWriteSerializer
