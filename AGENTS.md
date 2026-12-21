# AGENTS.md

API do **agenda-feita**: agendamento de serviços entre clientes e lojistas.

## Stack
- Python >= 3.13, gerenciado com `uv` (`pyproject.toml`, `uv.lock`)
- Django + Django REST Framework
- `drf-yasg` para documentação Swagger (`/swagger/`)
- SQLite em desenvolvimento (`db.sqlite3`, não versionado)

## Estrutura
- `admin/`: pacote de configuração do projeto (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- `caminhu/`: app principal (models, views, admin)
- `manage.py`: entrada de comandos do Django

## Comandos
- Instalar dependências: `uv sync`
- Servidor de desenvolvimento: `uv run python manage.py runserver`
- Criar migrations: `uv run python manage.py makemigrations`
- Aplicar migrations: `uv run python manage.py migrate`
- Checagem do projeto: `uv run python manage.py check`
- Testes: `uv run python manage.py test`

## Domínio (`caminhu/models.py`)
- `Usuario` (`AbstractUser`, `AUTH_USER_MODEL = "caminhu.Usuario"`)
- `Cliente` e `Lojista`: perfis `OneToOne` ligados a `Usuario`
- `Calendario`: pertence a um `Lojista`; tem `from_date`, `to_date` e `especial_dates`
- `Agendamento`: liga um `Calendario` a quem agendou (`Usuario`); tem `data` e `esta_confirmado`
- `Pagamento`: `pago_por` (`Cliente`), `pago_a` (`Lojista`), `valor`, `forma_pagamento`

## Convenções
- Nomes de models, campos e textos de domínio em português, como no diagrama original. Código de infraestrutura em inglês.
- O `AUTH_USER_MODEL` é customizado. Nunca importe `django.contrib.auth.models.User`; use `get_user_model()` ou `settings.AUTH_USER_MODEL`.
- Toda mudança em model vem com a migration correspondente.
- Não commitar `db.sqlite3`, `.env` nem credenciais.

## Em aberto
- Migrations iniciais ainda não geradas. O `db.sqlite3` antigo foi criado com o `User` padrão e precisa ser recriado.
- Definir configuração do DRF (`REST_FRAMEWORK`): autenticação, permissões e paginação.
- Confirmar campos ambíguos das models: tipo de `from_date`/`to_date`, opções de `forma_pagamento` e se `especial_dates` vira tabela.
