from rest_framework import serializers

from django.contrib.auth.models import User

from livros.models import Livro


class LivroSerializer(serializers.ModelSerializer):
    publicado_por = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Livro
        fields = [
            'id',
            'titulo',
            'autor',
            'descricao',
            'categoria',
            'subcategoria',
            'link_acesso',
            'licenca',
            'aprovado',
            'publicado_por',
            'criado_em',
        ]
        read_only_fields = ['id', 'publicado_por', 'criado_em']

    def validate_aprovado(self, value):
        request = self.context['request']
        if value and not request.user.is_staff:
            raise serializers.ValidationError(
                'Somente administradores podem aprovar livros.'
            )
        return value


class UsuarioSerializer(serializers.ModelSerializer):
    perfil = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'perfil', 'is_staff']

    def get_perfil(self, usuario):
        perfil = getattr(usuario, 'perfilusuario', None)
        return perfil.get_tipo_display() if perfil else 'Sem perfil'
