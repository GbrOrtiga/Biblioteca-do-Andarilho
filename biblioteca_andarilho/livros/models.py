from django.conf import settings
from django.db import models


class PerfilUsuario(models.Model):
    LEITOR = 'leitor'
    COLABORADOR = 'colaborador'

    TIPOS = [
        (LEITOR, 'Leitor'),
        (COLABORADOR, 'Escritor / colaborador'),
    ]

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    tipo = models.CharField(max_length=20, choices=TIPOS, default=LEITOR)

    def __str__(self):
        return f'{self.usuario.username} - {self.get_tipo_display()}'


class Livro(models.Model):
    ESTUDOS = 'estudos'
    POPULAR = 'popular'
    CIENTIFICA = 'cientifica'

    CATEGORIAS = [
        (ESTUDOS, 'Estudos'),
        (POPULAR, 'Popular'),
        (CIENTIFICA, 'Científica'),
    ]

    titulo = models.CharField(max_length=180)
    autor = models.CharField(max_length=120)
    descricao = models.TextField()
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    subcategoria = models.CharField(max_length=100, blank=True)
    link_acesso = models.URLField(blank=True)
    licenca = models.CharField(max_length=180)
    aprovado = models.BooleanField(default=False)
    publicado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='livros_publicados',
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['titulo']
        verbose_name = 'Livro'
        verbose_name_plural = 'Livros'

    def __str__(self):
        return f'{self.titulo} - {self.autor}'
