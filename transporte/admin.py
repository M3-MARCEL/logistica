from django.contrib import admin
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho
admin.site.register([Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho])