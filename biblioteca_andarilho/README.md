# Biblioteca do Andarilho

Protótipo acadêmico de uma biblioteca digital. O catálogo é público e permite pesquisar livros por título, autor, descrição e categoria. Colaboradores podem cadastrar e administrar suas próprias publicações. Um administrador aprova os livros antes de eles aparecerem para todos.

## Executar no Windows

O projeto já inclui um ambiente virtual local em `.venv`. Para iniciar:

```powershell
cd "C:\Users\Denise Ortiga\Downloads\Desenvolvimento Web\biblioteca_andarilho"
.\.venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

Abra `http://127.0.0.1:8000/`.

Para recriar o ambiente em outro computador:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

No VS Code, abra a pasta `biblioteca_andarilho` e selecione o interpretador `.venv\Scripts\python.exe`.

## Como usar

1. Abra **Criar conta** e escolha **Leitor** ou **Escritor / colaborador**.
2. Qualquer pessoa pode pesquisar o catálogo e consultar os livros aprovados.
3. Um colaborador entra em **Minhas publicações** e cadastra um livro.
4. O livro fica como **Aguardando aprovação** e ainda não aparece no catálogo público.
5. Crie uma conta de administração com `python manage.py createsuperuser`.
6. Entre em `/admin/`, abra **Livros** e marque **Aprovado** para publicar a obra.
7. O colaborador pode editar ou excluir seus próprios livros. O administrador pode gerenciar todos.

O protótipo guarda os dados do livro e um link opcional para acessá-lo; ele não faz upload ou hospedagem de arquivos. Só cadastre obras próprias, em domínio público ou com autorização/licença de publicação.

Para consultar e testar os endpoints da API no Postman, veja o [Guia da API no Postman](./POSTMAN.md).

Para executar os testes:

```powershell
python manage.py test livros
```

## Como cada arquivo participa do projeto

### Arquivos principais

- `manage.py`: recebe comandos do Django, como `runserver`, `migrate`, `createsuperuser` e `test`.
- `requirements.txt`: lista a dependência do projeto (Django) e sua versão.
- `db.sqlite3`: banco local criado pelas migrações; guarda contas, perfis e livros.
- `.gitignore`: evita incluir o ambiente virtual e arquivos temporários no controle de versão.

### Configuração Django (`config/`)

- `config/settings.py`: define apps, idioma, fuso horário, banco SQLite, arquivos estáticos e endereços de login.
- `config/urls.py`: liga os endereços do site às páginas do catálogo, cadastro, login, logout e administração.
- `config/wsgi.py` e `config/asgi.py`: pontos de entrada para servidores WSGI e ASGI; não precisam ser editados para executar localmente.
- `config/__init__.py`: identifica `config` como pacote Python.

### Aplicação da biblioteca (`livros/`)

- `livros/models.py`: descreve as tabelas `PerfilUsuario` e `Livro`, incluindo categorias, autoria, licença e aprovação.
- `livros/forms.py`: define os formulários de criação de conta e de livro, reaproveitando os formulários do Django.
- `livros/views.py`: contém as funções que mostram o catálogo, filtram resultados e processam cadastro, edição e exclusão.
- `livros/urls.py`: associa cada endereço de livro à função correspondente em `views.py`.
- `livros/admin.py`: disponibiliza livros e perfis no painel administrativo; o administrador usa esse painel para aprovar publicações.
- `livros/tests.py`: testa catálogo público, filtros, cadastro, permissões e operações CRUD.
- `livros/apps.py`: configura o nome da aplicação Django.
- `livros/migrations/`: guarda as instruções que criam e atualizam as tabelas do app.
- `livros/__init__.py`: identifica `livros` como pacote Python.

### Interface

- `livros/templates/livros/base.html`: estrutura compartilhada, menu, mensagens e rodapé.
- `livros/templates/livros/catalogo.html`: pesquisa e lista os livros aprovados.
- `livros/templates/livros/detalhe.html`: exibe os dados e o link de acesso de um livro.
- `livros/templates/livros/cadastro.html`: formulário para criar uma conta e escolher o perfil.
- `livros/templates/livros/login.html`: formulário de entrada.
- `livros/templates/livros/meus_livros.html`: lista as publicações do colaborador ou do administrador.
- `livros/templates/livros/form_livro.html`: formulário reutilizado para cadastrar e editar livros.
- `livros/templates/livros/excluir_livro.html`: pede confirmação antes de excluir.
- `static/css/estilo.css`: cores, espaçamentos e adaptação visual para telas menores.
- `static/images/logo-andarilho.jpeg`: logo fornecido para o projeto.

`livros/templates/livros/` contém as páginas HTML; as tags entre chaves duplas exibem dados e as tags `{% ... %}` controlam condições, repetições e links do Django.
