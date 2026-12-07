from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils.safestring import mark_safe

from .models import Livro, PerfilUsuario


class CadastroUsuarioForm(UserCreationForm):
    error_messages = {
        'password_mismatch': 'As duas senhas informadas não são iguais.',
    }

    tipo = forms.ChoiceField(
        label='Perfil',
        choices=PerfilUsuario.TIPOS,
    )

    class Meta:
        model = User
        fields = ['username']
        labels = {
            'username': 'Nome de usuário',
        }
        help_texts = {
            'username': 'Importante. Use até 20 caracteres. Letras números.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = 'Senha'
        self.fields['password1'].help_text = mark_safe(
            '<ul>'
            '<li>Não use uma senha parecida com seus dados.</li>'
            '<li>Use pelo menos 8 caracteres.</li>'
            '<li>Evite usar uma senha comum.</li>'
            '</ul>'
        )
        self.fields['password2'].label = 'Confirmação de senha'
        self.fields['password2'].help_text = (
            'Digite a mesma senha novamente para confirmar.'
        )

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
