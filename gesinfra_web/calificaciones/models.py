from django.db import models
from django.contrib.auth.models import User

class RegistroCalificacion(models.Model):
    Asignatura = models.CharField(max_length=200, verbose_name="Asignatura")
    Nota_Obtenida = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Nota Obtenida")
    Fecha_Evaluacion = models.DateField(verbose_name="Fecha de Evaluación")
    Usuario_Registro = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Usuario Registro")
    
    def __str__(self):
        return f"{self.Asignatura} - {self.Nota_Obtenida}"
    
    class Meta:
        verbose_name = "Registro de Calificación"
        verbose_name_plural = "Registros de Calificaciones"