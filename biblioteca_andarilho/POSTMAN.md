# Guia da API no Postman

Este guia mostra como consultar e gerenciar livros pela API do Biblioteca do Andarilho.

## 1. Iniciar o servidor

Abra um terminal na pasta do projeto e execute:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

O endereço local da API é:

```text
http://127.0.0.1:8000
```

Se estiver usando o Postman Web e ele bloquear esse endereço local, instale e selecione o **Postman Desktop Agent** ou use o aplicativo Postman Desktop.

Para importar todas as requisições já montadas, use **Import** no Postman e selecione o arquivo `Biblioteca-do-Andarilho.postman_collection.json`. Na coleção, configure `usuario`, `senha` e `access_token`; altere `livro_id` para o ID do livro que deseja consultar ou modificar.

## 2. Criar uma conta com permissão

- Para cadastrar livros, a conta precisa ser de **colaborador** ou **administrador**.
- Para criar um administrador, execute `.\.venv\Scripts\python.exe manage.py createsuperuser` e siga as instruções.
- Para criar uma conta colaboradora, use o cadastro do site e escolha **Escritor / colaborador**.
- Não existe uma rota da API para criar usuários; o endpoint de token autentica contas já existentes.

## 3. Obter um token

No Postman, crie uma requisição:

- Método: `POST`
- URL: `http://127.0.0.1:8000/api/token/`
- Em **Body → raw → JSON**, envie as credenciais da conta:

```json
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

Na resposta, copie o valor de `access`. Não use esses textos de exemplo como credenciais.

Para as requisições que alteram dados, abra **Authorization**, escolha **Bearer Token** e cole o token `access`. O Postman envia o cabeçalho:

```text
Authorization: Bearer SEU_ACCESS_TOKEN
```

O token de acesso expira em 15 minutos. Para obter outro usando o token de renovação, faça:

- Método: `POST`
- URL: `http://127.0.0.1:8000/api/token/refresh/`
- Body → raw → JSON:

```json
{
  "refresh": "SEU_REFRESH_TOKEN"
}
```

## 4. Consultar livros (GET)

As consultas são públicas e mostram livros aprovados.

| O que fazer | Método e URL |
|---|---|
| Listar livros | `GET http://127.0.0.1:8000/api/livros/` |
| Ver um livro pelo ID | `GET http://127.0.0.1:8000/api/livros/1/` |
| Pesquisar título, autor ou descrição | `GET http://127.0.0.1:8000/api/livros/?q=machado` |
| Filtrar por categoria | `GET http://127.0.0.1:8000/api/livros/?categoria=estudos` |
| Combinar pesquisa e categoria | `GET http://127.0.0.1:8000/api/livros/?q=historia&categoria=estudos` |

Substitua `1` pelo ID desejado. Os valores válidos de `categoria` são:

- `estudos`
- `popular`
- `cientifica`

## 5. Cadastrar livro (POST)

- Método: `POST`
- URL: `http://127.0.0.1:8000/api/livros/`
- Em **Authorization**, configure o token `access`.
- Em **Body → raw → JSON**, envie:

```json
{
  "titulo": "Meu livro",
  "autor": "Nome do autor",
  "descricao": "Descrição do livro.",
  "categoria": "estudos",
  "subcategoria": "História",
  "link_acesso": "https://exemplo.com/livro",
  "licenca": "Domínio público"
}
```

Campos obrigatórios: `titulo`, `autor`, `descricao`, `categoria` e `licenca`. `subcategoria` e `link_acesso` podem ficar vazios. O livro é criado como não aprovado e não aparece nas consultas públicas até um administrador aprová-lo.

### Confirmar que o cadastro deu certo

- Confira a resposta do `POST`: o esperado é `201 Created`, com os dados do livro e seu `id`.
- Copie o `id` e faça `GET http://127.0.0.1:8000/api/livros/ID/`, substituindo `ID` pelo valor recebido.
- Mantenha o token em **Authorization → Bearer Token**. Sem aprovação, o livro só pode ser visto pelo usuário que o publicou ou por um administrador autenticado; consultas públicas mostram apenas livros aprovados.

## 6. Editar livro (PATCH ou PUT)

Para alterar apenas alguns campos, use `PATCH`:

- Método: `PATCH`
- URL: `http://127.0.0.1:8000/api/livros/1/`
- Authorization: token `access`
- Body → raw → JSON:

```json
{
  "descricao": "Descrição atualizada."
}
```

Para substituir os dados do livro, use `PUT` no mesmo endereço e envie todos os campos obrigatórios do cadastro. `PATCH` é a opção mais simples para alterações parciais.

## 7. Aprovar livro

Somente um administrador pode aprovar. Faça uma requisição `PATCH` com o token de administrador:

- URL: `http://127.0.0.1:8000/api/livros/1/`
- Body → raw → JSON:

```json
{
  "aprovado": true
}
```

Para retirar a aprovação, envie `"aprovado": false`.

## 8. Excluir livro (DELETE)

- Método: `DELETE`
- URL: `http://127.0.0.1:8000/api/livros/1/`
- Authorization: token `access`
- Não é necessário enviar Body.

Substitua `1` pelo ID do livro.

## 9. Permissões

- **GET:** público; sem autenticação, só lista ou mostra livros aprovados. Um usuário autenticado também pode ver os próprios livros ainda não aprovados.
- **POST:** exige autenticação e perfil colaborador ou administrador.
- **PATCH, PUT e DELETE:** exigem autenticação; somente quem publicou o livro ou um administrador pode alterá-lo ou excluí-lo.
- **Aprovar:** somente administrador.

## 10. Códigos de resposta comuns

| Código | Significado |
|---|---|
| `200 OK` | Consulta, autenticação ou edição realizada. |
| `201 Created` | Livro cadastrado. |
| `204 No Content` | Livro excluído com sucesso. |
| `400 Bad Request` | Dados ausentes ou inválidos, como uma categoria não permitida. |
| `401 Unauthorized` | Credenciais inválidas ou token ausente, inválido ou expirado em uma operação protegida. |
| `403 Forbidden` | Usuário autenticado, mas sem permissão para a operação. |
| `404 Not Found` | Livro com esse ID não encontrado. |

## Documentação interativa

Com o servidor ligado, consulte os endpoints e o esquema da API em:

- Swagger: `http://127.0.0.1:8000/api/docs/swagger/`
- ReDoc: `http://127.0.0.1:8000/api/docs/redoc/`

Não salve senhas ou tokens reais neste arquivo nem os compartilhe em capturas de tela.
