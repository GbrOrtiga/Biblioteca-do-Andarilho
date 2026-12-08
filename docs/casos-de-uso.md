# Casos de uso

Diagrama: [diagramas/diagrama-casos-de-uso.png](diagramas/diagrama-casos-de-uso.png)

## Atores

- **Visitante**: qualquer pessoa sem login.
- **Leitor**: tem conta e faz login. Faz tudo que o visitante faz.
- **Colaborador** (escritor): faz tudo que o leitor faz e também publica livros.
- **Administrador**: faz tudo que o colaborador faz, aprova livros e gerencia usuários no `/admin`.

## Lista

| ID | Caso de uso | Ator |
| --- | --- | --- |
| UC01 | Criar conta | Visitante |
| UC02 | Autenticar-se | Leitor |
| UC03 | Pesquisar catálogo | Visitante |
| UC04 | Filtrar por categoria (extend UC03) | Visitante |
| UC05 | Visualizar detalhes do livro | Visitante |
| UC06 | Cadastrar livro (include UC02) | Colaborador |
| UC07 | Manter minhas publicações (include UC02) | Colaborador |
| UC08 | Aprovar livro (include UC02) | Administrador |
| UC09 | Gerenciar usuários e perfis (include UC02) | Administrador |

---

## UC01 - Criar conta

**Ator:** Visitante  
**Pré-condição:** não estar logado.

**Fluxo principal**
1. O visitante clica em "Criar conta".
2. Preenche nome de usuário, perfil (Leitor ou Escritor / colaborador), senha e confirmação.
3. O sistema valida os dados.
4. O sistema cria o usuário e o perfil, faz o login e mostra o catálogo.

**Fluxos alternativos**
- 3a. Nome de usuário já existe: o sistema avisa e pede outro.
- 3b. As senhas não são iguais: o sistema mostra o erro.
- 3c. Senha fraca (curta, comum ou só números): o sistema mostra o motivo.

**Exceção**
- Erro ao salvar no banco: a conta não é criada.

**Pós-condição:** usuário criado e logado.

---

## UC02 - Autenticar-se

**Ator:** Leitor (e Colaborador e Administrador)  
**Pré-condição:** ter conta ativa.

**Fluxo principal**
1. O ator clica em "Entrar".
2. Informa usuário e senha.
3. O sistema confere os dados.
4. O sistema abre a sessão e volta para o catálogo.

**Fluxos alternativos**
- 2a. Pela API: o ator envia usuário e senha para `POST /api/token/` e recebe o token JWT.
- 4a. O ator clica em "Sair" e a sessão é encerrada.

**Exceções**
- Usuário ou senha errados: mensagem de erro (na API, 401).
- Token expirado na API: usar `POST /api/token/refresh/`.

**Pós-condição:** ator logado.

---

## UC03 - Pesquisar catálogo

**Ator:** Visitante  
**Pré-condição:** nenhuma.

**Fluxo principal**
1. O visitante abre o catálogo.
2. O sistema mostra os livros aprovados.
3. O visitante digita um termo e clica em "Pesquisar".
4. O sistema mostra os livros aprovados com o termo no título, autor ou descrição.

**Fluxos alternativos**
- 3a. O visitante escolhe uma categoria: vai para o UC04.
- 4a. Nenhum livro encontrado: o sistema avisa.
- Pela API: `GET /api/livros/?q=termo`.

**Pós-condição:** lista de livros na tela.

---

## UC04 - Filtrar por categoria

**Ator:** Visitante  
**Pré-condição:** estar no catálogo (UC03).

**Fluxo principal**
1. O visitante escolhe Estudos, Popular ou Científica.
2. Clica em "Pesquisar".
3. O sistema mostra só os livros aprovados daquela categoria.

**Fluxo alternativo**
- 1a. Escolhe "Todas": nenhum filtro é aplicado.

**Exceção**
- Categoria inválida na URL: o sistema ignora o filtro.

---

## UC05 - Visualizar detalhes do livro

**Ator:** Visitante  
**Pré-condição:** o livro estar aprovado.

**Fluxo principal**
1. O visitante clica no título de um livro.
2. O sistema mostra título, autor, categoria, descrição e licença.
3. O visitante clica em "Acessar a obra" para abrir o link.

**Fluxo alternativo**
- 2a. O livro não tem link: o botão não aparece.

**Exceção**
- Livro não existe ou não foi aprovado: página não encontrada (404).

---

## UC06 - Cadastrar livro

**Ator:** Colaborador  
**Pré-condição:** estar logado com perfil Colaborador (ou ser administrador).

**Fluxo principal**
1. O colaborador abre "Minhas publicações" e clica em "Cadastrar livro".
2. Preenche título, autor, descrição, categoria, subcategoria, link e licença.
3. O sistema valida os campos.
4. O sistema salva o livro como "Aguardando aprovação".
5. O sistema mostra a mensagem de que o livro foi enviado para revisão.

**Fluxos alternativos**
- 1a. Quem tenta é Leitor: o sistema avisa que só colaboradores podem publicar.
- 3a. Campo obrigatório vazio ou link inválido: o sistema mostra o erro.
- Pela API: `POST /api/livros/` com o token.

**Exceções**
- Leitor tentando pela API: 403. Sem token: 401.

**Pós-condição:** livro salvo com `aprovado = falso`. Só aparece no catálogo depois do UC08.

**Regra:** só cadastrar obra própria, de domínio público ou com autorização do autor (Lei 9.610/98). O sistema guarda só o link, não o arquivo.

---

## UC07 - Manter minhas publicações

**Ator:** Colaborador  
**Pré-condição:** estar logado como colaborador (ou administrador).

**Fluxo principal**
1. O colaborador abre "Minhas publicações".
2. O sistema lista os livros dele com a situação (Publicado ou Aguardando aprovação).
3. O colaborador clica em "Editar", muda os dados e salva.
4. O sistema salva e mostra "Livro atualizado".

**Fluxos alternativos**
- 3a. Clica em "Excluir": o sistema pede confirmação e apaga o livro.
- 3b. Clica em "Ver no catálogo": vai para o UC05.
- Pela API: `PUT`, `PATCH` ou `DELETE /api/livros/{id}/`.

**Exceção**
- Tentar mexer no livro de outra pessoa: 404 no site, 403 na API.

**Observação:** o administrador vê e mantém os livros de todos.

---

## UC08 - Aprovar livro

**Ator:** Administrador  
**Pré-condição:** estar logado no `/admin` e ter livro aguardando aprovação.

**Fluxo principal**
1. O administrador abre Livros no painel.
2. Usa o filtro "Por aprovado" para achar os pendentes.
3. Confere os dados e a licença.
4. Marca "Aprovado" e salva (ou seleciona vários e usa "Aprovar livros selecionados").
5. O livro passa a aparecer no catálogo.

**Fluxos alternativos**
- 3a. O livro não respeita direitos autorais: o administrador não aprova ou exclui.
- Pela API: `PATCH /api/livros/{id}/` com `{"aprovado": true}`.

**Exceção**
- Quem não é administrador tenta aprovar pela API: erro de validação.

---

## UC09 - Gerenciar usuários e perfis

**Ator:** Administrador  
**Pré-condição:** estar logado como administrador.

**Fluxo principal**
1. O administrador abre Usuários ou Perfil usuarios no painel.
2. Escolhe um registro.
3. Muda os dados (por exemplo, troca Leitor por Colaborador ou desativa a conta) e salva.

**Fluxo alternativo**
- Pela API: `GET /api/usuarios/` lista os usuários com o perfil.

**Exceção**
- Quem não é administrador: o painel pede login de admin e a API responde 403.

**Observação:** excluir um usuário apaga também o perfil e os livros dele. Melhor desativar.
