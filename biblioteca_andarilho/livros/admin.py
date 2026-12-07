from django.contrib import admin

from .models import Livro, PerfilUsuario


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'autor',
        'categoria',
        'publicado_por',
        'status_aprovacao',
        'aprovado',
    )
    list_filter = ('categoria', 'aprovado')
    search_fields = ('titulo', 'autor', 'publicado_por__username')
    list_editable = ('aprovado',)
    actions = ('aprovar_livros_selecionados',)

    def get_queryset(self, request):
        return super().get_queryset(request).order_by('aprovado', '-criado_em')

    @admin.display(description='Situação')
    def status_aprovacao(self, livro):
        if livro.aprovado:
            return 'Aprovado'
        return 'Aguardando aprovação'

    @admin.action(description='Aprovar livros selecionados')
    def aprovar_livros_selecionados(self, request, queryset):
        atualizados = queryset.update(aprovado=True)
        self.message_user(
            request,
            f'{atualizados} livro(s) aprovado(s) e publicado(s) no catálogo.',
        )


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'tipo')
    list_filter = ('tipo',)
