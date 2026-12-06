from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Livro, PerfilUsuario


class CadastroUsuarioForm(UserCreationForm):
    tipo = forms.ChoiceField(
        label='Perfil',
        choices=PerfilUsuario.TIPOS,
    )

    class Meta:
        model = User
        fields = ['username']

    def save(self, commit=True):
        usuario = super().save(commit=commit)
        if commit:
            PerfilUsuario.objects.create(
                usuario=usuario,
                tipo=self.cleaned_data['tipo'],
            )
        return usuario


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            'titulo',
            'autor',
            'descricao',
            'categoria',
            'subcategoria',
            'link_acesso',
            'licenca',
        ]
        labels = {
            'titulo': 'Título',
            'autor': 'Autor',
            'descricao': 'Descrição',
            'categoria': 'Categoria',
            'subcategoria': 'Subcategoria',
            'link_acesso': 'Link para acessar a obra (opcional)',
            'licenca': 'Licença ou autorização de publicação',
        }
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
        }
