# Plano do harness

Harness é o conjunto de guias, checagens e limites que permite a agentes (e pessoas) trabalhar neste projeto com segurança.

**Princípio:** o guia diz o que fazer; as checagens mostram quando algo está errado. Sempre que possível, uma regra deve virar checagem automática.

**Status:** rascunho. Nada abaixo foi implementado ainda.

## Ordem de execução

| Fase | Seção | Pronto quando |
|---|---|---|
| 0 | Base funcionando | `uv sync`, `check` e `migrate` rodam em um clone limpo |
| 1 | Qualidade de código | Ruff e mypy passam sem erros |
| 2 | Testes | A primeira regra de domínio tem teste passando |
| 3 | Checagem única | Um comando roda tudo, localmente e no CI |
| 4 | Limites de segurança | Ações críticas estão bloqueadas ou pedem confirmação |
| 5 | Guia do projeto | `AGENTS.md` descreve comandos e estrutura que já existem |
| 6 | Práticas de código | Há um endpoint real para usar como exemplo |

O guia e as práticas ficam por último porque devem descrever código que existe, não suposições.

## Fase 0: Base funcionando

- [X] Instalar `uv` e criar o `.venv` com `uv sync`
- [X] Remover `db.sqlite3` do git, mantendo o arquivo local
- [X] Adicionar `db.sqlite3` e `.env` ao `.gitignore`
- [ ] Mover `SECRET_KEY` para variável de ambiente e gerar uma nova (a atual está no histórico do git)
- [ ] Criar `.env.example`
- [X] Resolver as decisões em aberto sobre as models
- [X] Gerar as migrations iniciais e recriar o banco local

## Fase 1: Qualidade de código

- [ ] Ruff para lint e formatação
- [ ] mypy com `django-stubs` e `djangorestframework-stubs`
- [ ] Confirmar que os stubs são compatíveis com a versão do Django em uso
- [ ] Configuração centralizada no `pyproject.toml`

## Fase 2: Testes

- [ ] pytest com `pytest-django`
- [ ] Factories para as models principais
- [ ] Primeira regra: não permitir dois agendamentos no mesmo horário do mesmo calendário
- [ ] Permissões: um lojista não acessa a agenda de outro

## Fase 3: Checagem única

Um só comando, usado por agentes, pessoas e CI:

1. Lint e formatação
2. Tipos
3. `manage.py check`
4. Migrations faltando (`makemigrations --check --dry-run`)
5. Testes

- [ ] Criar o comando
- [ ] Rodar no GitHub Actions em cada pull request
- [ ] Hook do Claude Code para formatar os arquivos editados

## Fase 4: Limites de segurança

Um agente não deve, sem autorização:

- commitar segredos, `.env` ou bancos de dados
- apagar ou recriar o banco
- editar migrations já aplicadas
- fazer push direto na `main`
- adicionar dependências

- [ ] Configurar permissões em `.claude/settings.json`
- [ ] Proteger a `main` no GitHub

## Fase 5: Guia do projeto

- [ ] Atualizar o `AGENTS.md` com arquitetura e comandos finais
- [ ] Definir "pronto": a checagem única passa e o comportamento novo tem teste
- [ ] Listar o que exige confirmação antes de fazer
- [ ] Garantir que o Claude Code e outros agentes leiam o mesmo guia

## Fase 6: Práticas de código

- [ ] Construir um endpoint completo de `Agendamento` como referência
- [ ] Definir onde fica cada coisa: validação, regras de negócio, consultas e permissões
- [ ] Regra de reutilização: procurar código existente antes de criar algo novo

## Decisões em aberto

- [ ] Ambiente de desenvolvimento: Windows ou WSL?
- [ ] `from_date`/`to_date`: só datas ou também horários?
- [ ] `especial_dates`: continua como JSON ou vira tabela?
- [ ] Quais são as opções de `forma_pagamento`?
- [ ] Como é definida a duração de um agendamento? Isso muda a regra de conflito de horário.
- [ ] Autenticação, permissões padrão e paginação do DRF
- [ ] Fuso horário e idioma: hoje `UTC` e `en-us`

## Fora do escopo por enquanto

Subagentes próprios, skills e guias por pasta. Só adicionar quando um agente repetir o mesmo erro.
