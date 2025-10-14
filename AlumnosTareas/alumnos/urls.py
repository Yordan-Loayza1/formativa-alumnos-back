from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TareaViewSet, AlumnoViewSet

router= DefaultRouter()

router.register(r'tareas',TareaViewSet,basename='tarea')
router.register(r'alumnos',AlumnoViewSet,basename='alumno')

urlpatterns=router.urls