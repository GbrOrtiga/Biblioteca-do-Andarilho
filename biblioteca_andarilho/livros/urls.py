from django.urls import path

from . import views

urlpatterns = [
    path('', views.catalogo_livros, name='catalogo_livros'),
    path('meus-livros/', views.meus_livros, name='meus_livros'),
    path('novo/', views.novo_livro, name='novo_livro'),
    path('<int:livro_id>/', views.detalhe_livro, name='detalhe_livro'),
    path('<int:livro_id>/editar/', views.editar_livro, name='editar_livro'),
    path('<int:livro_id>/excluir/', views.excluir_livro, name='excluir_livro'),
]
