# Visão do projeto (complemento)

Este arquivo completa o [Documento 2.0](../Documento%202.0%20%281%29.pdf) e a [Explicação](../Explica%C3%A7%C3%A3o.pdf) com o que faltava: escopo, envolvidos, restrições, riscos e critérios de sucesso.

## Problema

Material de estudo fica espalhado pela internet, é difícil de achar e nem sempre dá para saber se pode ser compartilhado. Quem escreve livros ou trabalhos acadêmicos também tem poucos lugares gratuitos para divulgar.

## Objetivo

Uma biblioteca digital gratuita onde qualquer pessoa pesquisa livros e materiais, e escritores publicam as próprias obras depois da aprovação de um administrador.

## Público-alvo

- Estudantes de escola e faculdade
- Concurseiros
- Pesquisadores e professores
- Escritores independentes e leitores em geral

## Envolvidos (stakeholders)

| Quem | O que espera |
| --- | --- |
| Leitores e visitantes | Achar material confiável e gratuito rápido |
| Escritores / colaboradores | Divulgar as próprias obras |
| Administrador da biblioteca | Manter o catálogo organizado e dentro da lei |
| Autores das obras | Ter os direitos autorais respeitados |
| Professor (CEUB) | Avaliar o sistema pela especificação da disciplina |

## Escopo

Entra nesta versão:

- Criar conta escolhendo o perfil (Leitor ou Escritor / colaborador)
- Login e logout
- Catálogo com busca e filtro por categoria (Estudos, Popular, Científica)
- Página de detalhes do livro com link para a obra
- Colaborador cadastra, edita e exclui os próprios livros
- Administrador aprova livros e gerencia usuários no `/admin`
- API REST com login por token JWT

## Fora do escopo

- Upload ou hospedagem dos arquivos das obras (o sistema guarda só o link)
- Comunidades, comentários e avaliação de livros (ideias para depois)
- Recomendações por área de interesse
- Aplicativo de celular e qualquer tipo de pagamento

## Restrições

- Back-end em Python com Django (exigência da disciplina)
- Banco SQLite nesta versão
- Equipe de 4 pessoas e prazo do semestre
- Só obras próprias, de domínio público ou com autorização do autor (Lei 9.610/98)

## Premissas

- O usuário tem internet e um navegador atualizado
- Sempre vai ter pelo menos um administrador para aprovar os livros
- O autor informa a licença de boa-fé e o administrador confere antes de aprovar

## Riscos

| Risco | Chance | Impacto | O que fazer |
| --- | --- | --- | --- |
| Publicarem obra sem autorização | Média | Alto | Campo de licença obrigatório e aprovação manual do admin |
| `SECRET_KEY` e `DEBUG` ligados irem para produção | Alta | Alto | Passar para variáveis de ambiente antes de publicar |
| Banco `db.sqlite3` versionado no GitHub | Alta | Médio | Colocar no `.gitignore` |
| Link de uma obra sair do ar | Média | Médio | Admin revisa os links e o colaborador pode editar |
| Muitos livros esperando aprovação | Baixa | Médio | Filtro "Por aprovado" e aprovar vários de uma vez no admin |
| Atraso nas entregas | Média | Alto | Dividir as tarefas e fazer commits frequentes |

## Critérios de sucesso

- Um visitante acha um livro pela busca ou pela categoria sem precisar de login
- Colaborador consegue cadastrar, editar e excluir os próprios livros; leitor não consegue
- Nenhum livro aparece no catálogo antes de ser aprovado
- A API responde em JSON com os códigos certos (200, 201, 401, 403, 404)
- Os diagramas e a documentação batem com o código
