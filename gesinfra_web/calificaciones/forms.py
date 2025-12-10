from django import forms
from .models import RegistroCalificacion

class RegistroCalificacionForm(forms.ModelForm):
    class Meta:
        model = RegistroCalificacion
        fields = ['asignatura', 'nota_obtenida', 'fecha_evaluacion']
        widgets = {
            'fecha_evaluacion': forms.DateInput(attrs={'type': 'date'}),
            'asignatura': forms.TextInput(attrs={'class': 'form-control'}),
            'nota_obtenida': forms.NumberInput(attrs={'step': '0.01', 'min': '0', 'max': '20'}),
        }
        labels = {
            'asignatura': 'Nombre de la Asignatura',
            'nota_obtenida': 'Nota Obtenida (0-20)',
            'fecha_evaluacion': 'Fecha de Evaluación',
        }