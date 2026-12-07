from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CadastroUsuarioForm, LivroForm
from .models import Livro, PerfilUsuario


def cadastro(request):
    form = CadastroUsuarioForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        usuario = form.save()
        messages.success(request, 'Conta criada. Agora você pode entrar.')
        login(request, usuario)
        return redirect('catalogo')

    return render(request, 'livros/cadastro.html', {'form': form})


@login_required
def catalogo_livros(request):
    livros = Livro.objects.filter(aprovado=True)
    termo = request.GET.get('q', '').strip()
    categoria = request.GET.get('categoria', '')

    if termo:
        livros = livros.filter(
            Q(titulo__icontains=termo)
            | Q(autor__icontains=termo)
            | Q(descricao__icontains=termo)
        )

    if categoria in dict(Livro.CATEGORIAS):
        livros = livros.filter(categoria=categoria)

    return render(
        request,
        'livros/catalogo.html',
        {
            'livros': livros,
            'termo': termo,
            'categoria_selecionada': categoria,
            'categorias': Livro.CATEGORIAS,
        },
    )


@login_required
def detalhe_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id, aprovado=True)
    return render(request, 'livros/detalhe.html', {'livro': livro})


def usuario_pode_publicar(usuario):
    if usuario.is_staff:
        return True

    return PerfilUsuario.objects.filter(
        usuario=usuario,
        tipo=PerfilUsuario.COLABORADOR,
    ).exists()


@login_required
def meus_livros(request):
    if not usuario_pode_publicar(request.user):
        messages.error(request, 'Somente colaboradores podem publicar livros.')
        return redirect('catalogo')

    if request.user.is_staff:
        livros = Livro.objects.all()
    else:
        livros = Livro.objects.filter(publicado_por=request.user)

    return render(request, 'livros/meus_livros.html', {'livros': livros})


@login_required
def novo_livro(request):
    if not usuario_pode_publicar(request.user):
        messages.error(request, 'Somente colaboradores podem publicar livros.')
        return redirect('catalogo')

    form = LivroForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        livro = form.save(commit=False)
        livro.publicado_por = request.user
        livro.save()
        messages.success(request, 'Livro cadastrado e enviado para revisão.')
        return redirect('meus_livros')

    return render(request, 'livros/form_livro.html', {'form': form})


@login_required
def editar_livro(request, livro_id):
    if not usuario_pode_publicar(request.user):
        messages.error(request, 'Somente colaboradores podem editar livros.')
        return redirect('catalogo')

    if request.user.is_staff:
        livros = Livro.objects.all()
    else:
        livros = Livro.objects.filter(publicado_por=request.user)
    livro = get_object_or_404(livros, id=livro_id)

    form = LivroForm(request.POST or None, instance=livro)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Livro atualizado.')
        return redirect('meus_livros')

    return render(
        request,
        'livros/form_livro.html',
        {'form': form, 'livro': livro},
    )


@login_required
def excluir_livro(request, livro_id):
    if not usuario_pode_publicar(request.user):
        messages.error(request, 'Somente colaboradores podem excluir livros.')
        return redirect('catalogo')

    if request.user.is_staff:
        livros = Livro.objects.all()
    else:
        livros = Livro.objects.filter(publicado_por=request.user)
    livro = get_object_or_404(livros, id=livro_id)

    if request.method == 'POST':
        livro.delete()
        messages.success(request, 'Livro excluído.')
        return redirect('meus_livros')

    return render(request, 'livros/excluir_livro.html', {'livro': livro})
