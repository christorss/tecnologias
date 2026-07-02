from django.db import models
from django.contrib.auth.models import User


# ===========================
# TÉCNICO
# ===========================
class Tecnico(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='tecnico'
    )

    cedula = models.CharField(max_length=10, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=200)
    especialidad = models.CharField(max_length=100)
    institucion = models.CharField(max_length=150)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


# ===========================
# CURSO
# ===========================
class Curso(models.Model):

    ESTADOS = (
        ('Activo', 'Activo'),
        ('Finalizado', 'Finalizado'),
    )

    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    horas = models.PositiveIntegerField()
    instructor = models.CharField(max_length=100)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='Activo'
    )

    def __str__(self):
        return self.nombre


# ===========================
# PARTICIPACIÓN
# ===========================
class Participacion(models.Model):

    ESTADOS = (
        ('En Curso', 'En Curso'),
        ('Aprobado', 'Aprobado'),
        ('Reprobado', 'Reprobado'),
    )

    tecnico = models.ForeignKey(
        Tecnico,
        on_delete=models.CASCADE
    )

    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE
    )

    fecha_inscripcion = models.DateField(auto_now_add=True)
    nota = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='En Curso'
    )

    class Meta:
        unique_together = ('tecnico', 'curso')
        verbose_name = "Participación"
        verbose_name_plural = "Participaciones"

    def __str__(self):
        return f"{self.tecnico} - {self.curso}"