from django.contrib import admin
from .models import RegistroCalificacion

@admin.register(RegistroCalificacion)
class RegistroCalificacionAdmin(admin.ModelAdmin):
    list_display = ('id', 'Asignatura', 'Nota_Obtenida', 'Fecha_Evaluacion', 'Usuario_Registro')
    list_filter = ('Fecha_Evaluacion',)
    search_fields = ('Asignatura',)
    ordering = ('-id',)