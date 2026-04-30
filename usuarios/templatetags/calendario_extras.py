from django import template

register = template.Library()

@register.filter
def dia_semana_espanol(value):
    dias = {
        'Monday': 'Lunes',
        'Tuesday': 'Martes',
        'Wednesday': 'Miércoles',
        'Thursday': 'Jueves',
        'Friday': 'Viernes',
        'Saturday': 'Sábado',
        'Sunday': 'Domingo',
    }
    return dias.get(value.strftime('%A'), value.strftime('%A'))
