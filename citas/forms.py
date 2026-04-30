

from django import forms
from .models import Cita

class ConsultaRangoFechasForm(forms.Form):
    desde = forms.DateField(label='Desde', widget=forms.DateInput(attrs={'type': 'date'}))
    hasta = forms.DateField(label='Hasta', widget=forms.DateInput(attrs={'type': 'date'}))

class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = ['cliente', 'fecha', 'hora_inicio', 'hora_fin', 'descripcion']

    def clean(self):
        cleaned_data = super().clean()
        fecha = cleaned_data.get('fecha')
        hora_inicio = cleaned_data.get('hora_inicio')
        hora_fin = cleaned_data.get('hora_fin')
        cliente = cleaned_data.get('cliente')
        if hora_inicio and hora_fin and hora_inicio >= hora_fin:
            self.add_error('hora_fin', 'La hora de fin debe ser mayor que la hora de inicio.')
        # Validar cruces de horarios
        from .models import Cita
        if fecha and hora_inicio and hora_fin and cliente:
            cruces = Cita.objects.filter(
                fecha=fecha,
                cliente=cliente,
                hora_inicio__lt=hora_fin,
                hora_fin__gt=hora_inicio
            )
            if cruces.exists():
                raise forms.ValidationError('Ya existe una cita para este cliente en ese horario.')
        return cleaned_data
