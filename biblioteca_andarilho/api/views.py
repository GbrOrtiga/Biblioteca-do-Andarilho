from django.db.models import Q
from django.contrib.auth.models import User
from rest_framework import permissions, viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import ListAPIView

from livros.models import PerfilUsuario, Livro
from .serializers import LivroSerializer, UsuarioSerializer


def usuario_colaborador(user):
    return user.is_staff or PerfilUsuario.objects.filter(
        usuario=user,
        tipo=PerfilUsuario.COLABORADOR,
    ).exists()


class UsuarioListView(ListAPIView):
    queryset = User.objects.select_related('perfilusuario').order_by('id')
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAdminUser]


class LivroViewSet(viewsets.ModelViewSet):
    serializer_class = LivroSerializer

    def get_permissions(self):
        if self.action in ('list', 'retrieve'):
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        queryset = Livro.objects.select_related('publicado_por')

        if not self.request.user.is_authenticated:
            queryset = queryset.filter(aprovado=True)
        elif not self.request.user.is_staff:
            queryset = queryset.filter(
                Q(aprovado=True) | Q(publicado_por=self.request.user)
            )

        termo = self.request.query_params.get('q', '').strip()
        categoria = self.request.query_params.get('categoria', '')
        if termo:
            queryset = queryset.filter(
                Q(titulo__icontains=termo)
                | Q(autor__icontains=termo)
                | Q(descricao__icontains=termo)
            )
        if categoria:
            queryset = queryset.filter(categoria=categoria)
        return queryset

    def perform_create(self, serializer):
        user = self.request.user
        if not usuario_colaborador(user):
            raise PermissionDenied(
                'Somente colaboradores ou administradores podem cadastrar livros.'
            )
        serializer.save(publicado_por=user, aprovado=False)

    def perform_update(self, serializer):
        livro = serializer.instance
        user = self.request.user
        if not user.is_staff and livro.publicado_por != user:
            raise PermissionDenied('Voce nao pode editar este livro.')
        serializer.save()

    def perform_destroy(self, instance):
        user = self.request.user
        if not user.is_staff and instance.publicado_por != user:
            raise PermissionDenied('Voce nao pode excluir este livro.')
        instance.delete()
