from django.db import models
from ckeditor.fields import RichTextField


class Curso(models.Model):
    nombre = models.CharField("Nombre del Curso", max_length=100)
    instructor = models.CharField("Instructor", max_length=100)
    descripcion = models.TextField("Descripción")
    costo = models.DecimalField("Costo", max_digits=8, decimal_places=2)
    cupos = models.IntegerField("Cupos Disponibles")
    activo = models.BooleanField("Activo", default=True)
    imagen = models.ImageField("Imagen", upload_to="cursos/")
    created = models.DateTimeField("Fecha de Creación", auto_now_add=True)
    updated = models.DateTimeField("Última Modificación", auto_now=True)

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["created"]

    def __str__(self):
        return self.nombre


class Actividad(models.Model):
    clave = models.CharField("Clave de la Actividad", max_length=20, unique=True)

    curso = models.ForeignKey(
        Curso,
        verbose_name="Curso",
        on_delete=models.CASCADE,
        related_name="actividades"
    )

    descripcion = RichTextField("Descripción de la Actividad")

    created = models.DateTimeField(
        "Fecha de Creación",
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Actividad"
        verbose_name_plural = "Actividades"
        ordering = ["created"]

    def __str__(self):
        return f"{self.clave} - {self.curso.nombre}"