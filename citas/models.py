from django.db import models


from clientes.models import Cliente

class Cita(models.Model):
	cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
	fecha = models.DateField()
	hora_inicio = models.TimeField()
	hora_fin = models.TimeField()
	descripcion = models.CharField(max_length=255, blank=True)

	class Meta:
		unique_together = ('fecha', 'hora_inicio', 'hora_fin')

	def __str__(self):
		return f"Cita de {self.cliente} el {self.fecha} de {self.hora_inicio} a {self.hora_fin}"
