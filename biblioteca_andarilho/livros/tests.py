from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Livro, PerfilUsuario


class BibliotecaTests(TestCase):
    def setUp(self):
        self.colaborador = User.objects.create_user(
            username='autora',
            password='SenhaSegura!2026',
        )
        PerfilUsuario.objects.create(
            usuario=self.colaborador,
            tipo=PerfilUsuario.COLABORADOR,
        )
        self.outro_colaborador = User.objects.create_user(
            username='outro',
            password='SenhaSegura!2026',
        )
        PerfilUsuario.objects.create(
            usuario=self.outro_colaborador,
            tipo=PerfilUsuario.COLABORADOR,
        )
        self.leitor = User.objects.create_user(
            username='leitor',
            password='SenhaSegura!2026',
        )
        PerfilUsuario.objects.create(
            usuario=self.leitor,
            tipo=PerfilUsuario.LEITOR,
        )
        self.publicado = Livro.objects.create(
            titulo='Introdução à ciência',
            autor='Ana Autora',
            descricao='Material científico para consulta.',
            categoria=Livro.CIENTIFICA,
            licenca='Autorização da autora',
            aprovado=True,
            publicado_por=self.colaborador,
        )
        self.pendente = Livro.objects.create(
            titulo='Livro em revisão',
            autor='Ana Autora',
            descricao='Aguardando aprovação.',
            categoria=Livro.ESTUDOS,
            licenca='Obra própria',
            publicado_por=self.colaborador,
        )

    def test_catalogo_publico_mostra_apenas_livros_aprovados(self):
        resposta = self.client.get(reverse('catalogo'))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, self.publicado.titulo)
        self.assertNotContains(resposta, self.pendente.titulo)

    def test_catalogo_filtra_por_busca_e_categoria(self):
        resposta = self.client.get(
            reverse('catalogo'),
            {'q': 'ciência', 'categoria': Livro.CIENTIFICA},
        )

        self.assertContains(resposta, self.publicado.titulo)
        self.assertNotContains(resposta, self.pendente.titulo)

    def test_colaborador_cria_edita_e_exclui_livro(self):
        self.client.force_login(self.colaborador)
        dados = {
            'titulo': 'Novo livro',
            'autor': 'Autora Colaboradora',
            'descricao': 'Uma descrição.',
            'categoria': Livro.POPULAR,
            'subcategoria': 'Fantasia',
            'link_acesso': '',
            'licenca': 'Obra própria',
        }

        resposta = self.client.post(reverse('novo_livro'), dados)
        livro = Livro.objects.get(titulo='Novo livro')
        self.assertRedirects(resposta, reverse('meus_livros'))
        self.assertEqual(livro.publicado_por, self.colaborador)
        self.assertFalse(livro.aprovado)

        dados['titulo'] = 'Livro atualizado'
        resposta = self.client.post(
            reverse('editar_livro', args=[livro.id]),
            dados,
        )
        self.assertRedirects(resposta, reverse('meus_livros'))
        livro.refresh_from_db()
        self.assertEqual(livro.titulo, 'Livro atualizado')

        resposta = self.client.post(
            reverse('excluir_livro', args=[livro.id]),
        )
        self.assertRedirects(resposta, reverse('meus_livros'))
        self.assertFalse(Livro.objects.filter(id=livro.id).exists())

    def test_leitor_nao_pode_publicar(self):
        self.client.force_login(self.leitor)

        resposta = self.client.get(reverse('novo_livro'))

        self.assertRedirects(resposta, reverse('catalogo'))

    def test_colaborador_nao_edita_livro_de_outra_pessoa(self):
        self.client.force_login(self.outro_colaborador)

        resposta = self.client.get(
            reverse('editar_livro', args=[self.publicado.id]),
        )

        self.assertEqual(resposta.status_code, 404)

    def test_livro_nao_aprovado_nao_abre_publicamente(self):
        resposta = self.client.get(
            reverse('detalhe_livro', args=[self.pendente.id]),
        )

        self.assertEqual(resposta.status_code, 404)

    def test_cadastro_cria_o_perfil_escolhido(self):
        resposta = self.client.post(
            reverse('cadastro'),
            {
                'username': 'novacolaboradora',
                'tipo': PerfilUsuario.COLABORADOR,
                'password1': 'Biblioteca!2026',
                'password2': 'Biblioteca!2026',
            },
        )

        self.assertRedirects(resposta, reverse('catalogo'))
        perfil = PerfilUsuario.objects.get(usuario__username='novacolaboradora')
        self.assertEqual(perfil.tipo, PerfilUsuario.COLABORADOR)
