# Biblioteca do Andarilho

<img src="biblioteca_andarilho/static/images/logo-andarilho.jpeg" alt="Logo da Biblioteca do Andarilho" width="250">

Biblioteca digital gratuita feita como trabalho da disciplina de Desenvolvimento Web (CEUB). A ideia é juntar livros, materiais de estudo e trabalhos científicos num lugar só, e deixar que estudantes e autores independentes publiquem as próprias obras.

## Problema e público

Muito material de estudo é difícil de achar ou fica espalhado, e nem sempre dá pra saber se pode ser compartilhado. A Biblioteca do Andarilho organiza esse conteúdo por categoria e só publica obras com licença ou autorização.

Público: estudantes de escola e faculdade, concurseiros, pesquisadores, professores e escritores independentes.

## Funcionalidades

- Criar conta como **Leitor** ou **Escritor / colaborador**
- Pesquisar livros por título, autor ou descrição e filtrar por categoria (Estudos, Popular, Científica)
- Ver os detalhes de um livro e o link para acessar a obra
- Colaborador cadastra, edita e exclui os próprios livros
- Livro novo fica "Aguardando aprovação" até o administrador aprovar no `/admin`
- API REST com login por token (JWT)

## Integrantes

- Pedro Henrique Monteiro Bulhões do Nascimento 
- Gabriel Ortiga Vassallo Fernandez
- Arthur Amaral dos Santos
- Lucas Ferreira de Sousa

## Tecnologias

- Python e Django
- Django REST Framework
- Simple JWT (autenticação da API)
- SQLite
- HTML e CSS

## Como rodar

```bash
cd biblioteca_andarilho
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Depois é só abrir http://127.0.0.1:8000/.

## Variáveis de ambiente

Ainda não configuradas. Hoje a `SECRET_KEY` e o `DEBUG` estão direto no `config/settings.py` e vão passar para variáveis de ambiente antes da publicação:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`

## API

- Guia e coleção do Postman: [POSTMAN.md](biblioteca_andarilho/POSTMAN.md)

## Diagramas

Ficam na pasta [docs/diagramas](docs/diagramas). Cada um tem o arquivo `.drawio` (abre no draw.io) e a imagem `.png`.

- [Casos de uso](docs/diagramas/diagrama-casos-de-uso.png)
- [Classes](docs/diagramas/diagrama-de-classes.png)
- [Modelo conceitual (DER)](docs/diagramas/diagrama-er.png)
- [Modelo lógico do banco](docs/diagramas/modelo-logico.png)
- [Componentes](docs/diagramas/diagrama-componentes.png)
- [Implantação](docs/diagramas/diagrama-implantacao.png)

## Documentos

- [Documento 2.0](Documento%202.0%20%281%29.pdf)
- [Explicação do projeto](Explica%C3%A7%C3%A3o.pdf)
- [Mapa de empatia](WhatsApp%20Image%202026-12-04%20at%2022.33.31.jpeg)
- [Detalhes de cada arquivo do código](biblioteca_andarilho/README.md)
