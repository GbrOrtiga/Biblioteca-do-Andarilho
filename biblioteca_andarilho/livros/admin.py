from django.contrib import admin

from .models import Livro, PerfilUsuario


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'categoria', 'publicado_por', 'aprovado')
    list_filter = ('categoria', 'aprovado')
    search_fields = ('titulo', 'autor', 'publicado_por__username')
    list_editable = ('aprovado',)


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'tipo')
    list_filter = ('tipo',)
