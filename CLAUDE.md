# tdd

API de produtos (CRUD) com FastAPI, SQLAlchemy 2 e Alembic, banco SQLite. Projeto de estudo de TDD.

## Como preparar numa máquina nova

Requer Python 3.14 (versão usada no desenvolvimento).

```bash
gh repo clone jmilheiro73/tdd
cd tdd
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head          # cria o app.db (ele não vai para o Git)
fastapi dev src/main.py       # API em http://127.0.0.1:8000/docs
```

## Estrutura

```
src/
├── main.py              # cria o app e registra os routers
├── database/            # engine, SessionLocal, Base (conexão)
├── dependencies/        # funções usadas com Depends() — ex.: get_db
├── models/              # modelos SQLAlchemy
├── schemas/             # schemas Pydantic (entrada/saída)
└── routes/              # routers (endpoints)
alembic/                 # migrações
tests/                   # testes (pytest) — ainda vazio
```

Convenções combinadas:
- `src/__init__.py` precisa existir; sem ele o `fastapi dev src/main.py` falha com `No module named 'src'`.
- Dependências do FastAPI (`Depends`) ficam em `src/dependencies/`.
- Middleware: o CORS já vem pronto (configurar no `main.py`). Middleware próprio, quando existir, vai num `src/middlewares.py`; não criar antes de precisar.

## Como trabalhar comigo neste projeto

- Responder em português, de forma direta.
- O dono do projeto está aprendendo Git e GitHub na prática: ensinar os comandos e deixar que ele rode; depois conferir o resultado (`git status`, `git log`, GitHub via `gh api`). Só executar comandos git de escrita (commit, push) quando ele pedir.
- Mensagens de commit em inglês, no imperativo ("Add ...", "Fix ...", "Move ...").
- Não usar `git commit --amend` em commit que já foi enviado com push.

## Próximos passos

1. Instalar o pytest e atualizar o `requirements.txt` (`pip install pytest && pip freeze > requirements.txt`).
2. Escrever os testes das rotas de produto em `tests/`, usando `TestClient` e `app.dependency_overrides[get_db]` para usar um banco só de teste, sem tocar no `app.db`.
3. Opcional: enxugar o `requirements.txt` para só as dependências diretas (fastapi[standard], SQLAlchemy, alembic, pytest).
