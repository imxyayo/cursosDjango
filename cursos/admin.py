from django.contrib import admin
from .models import Curso, Actividad


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    readonly_fields = ("created", "updated")

    list_display = (
        "nombre",
        "instructor",
        "costo",
        "cupos",
        "activo",
    )

    search_fields = (
        "nombre",
        "instructor",
    )

    list_filter = (
        "activo",
        "instructor",
    )


@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    readonly_fields = ("created",)

    list_display = (
        "clave",
        "curso",
        "created",
    )

    search_fields = (
        "clave",
        "curso__nombre",
    )

    list_filter = (
        "curso",
        "created",
    )