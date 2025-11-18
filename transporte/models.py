from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    razon_social = models.CharField(max_length=200, blank=True)
    email = models.EmailField(blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    direccion = models.CharField(max_length=250, blank=True)

    def __str__(self):
        return f"{self.nombre}"

class Carga(models.Model):
    TIPO_CHOICES = [
        ('GENERAL','General'),
        ('PERECIBLE','Perecible'),
        ('PELIGROSA','Peligrosa'),
    ]
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='cargas')
    descripcion = models.CharField(max_length=250)
    peso_kg = models.DecimalField(max_digits=10, decimal_places=2)
    volumen_m3 = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='GENERAL')
    valor = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.descripcion} ({self.peso_kg}kg)"

class Vehiculo(models.Model):
    VEH_TYPE = [('CAMION','Camión'), ('FURGON','Furgón'), ('BUS','Bus')]
    placa = models.CharField(max_length=20, unique=True)
    modelo = models.CharField(max_length=100)
    anio = models.PositiveSmallIntegerField()
    tipo = models.CharField(max_length=20, choices=VEH_TYPE)
    capacidad_kg = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.placa} - {self.modelo}"

class Aeronave(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    modelo = models.CharField(max_length=100)
    capacidad_kg = models.DecimalField(max_digits=10, decimal_places=2)
    fabricante = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.matricula} - {self.modelo}"

class Conductor(models.Model):
    nombre = models.CharField(max_length=150)
    licencia = models.CharField(max_length=50, unique=True)
    telefono = models.CharField(max_length=30, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Piloto(models.Model):
    nombre = models.CharField(max_length=150)
    licencia_piloto = models.CharField(max_length=50, unique=True)
    licencia_vencimiento = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Ruta(models.Model):
    TRANSP_CHOICES = [('TERRESTRE','Terrestre'), ('AEREA','Aérea'), ('MIXTA','Mixta')]
    codigo = models.CharField(max_length=30, unique=True)
    origen = models.CharField(max_length=150)
    destino = models.CharField(max_length=150)
    tipo_transporte = models.CharField(max_length=20, choices=TRANSP_CHOICES)
    distancia_km = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    duracion_horas = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.codigo}: {self.origen} -> {self.destino}"

class Despacho(models.Model):
    ESTADO_CHOICES = [
        ('PENDIENTE','Pendiente'),
        ('EN_RUTA','En ruta'),
        ('ENTREGADO','Entregado'),
        ('CANCELADO','Cancelado'),
    ]
    referencia = models.CharField(max_length=60, unique=True)
    carga = models.ForeignKey(Carga, on_delete=models.PROTECT, related_name='despachos')
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name='despachos')
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True)
    aeronave = models.ForeignKey(Aeronave, on_delete=models.SET_NULL, null=True, blank=True)
    conductor = models.ForeignKey(Conductor, on_delete=models.SET_NULL, null=True, blank=True)
    piloto = models.ForeignKey(Piloto, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_salida = models.DateTimeField(null=True, blank=True)
    fecha_entrega_estimada = models.DateTimeField(null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='PENDIENTE')
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.referencia} - {self.estado}"