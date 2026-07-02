from django.contrib import admin
from .models import Tecnico
from .models import Curso
from .models import Participacion
# Register your models here.

admin.site.register(Tecnico)
admin.site.register(Curso)
admin.site.register(Participacion)
