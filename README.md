# Carros

Aplicação web para cadastro e consulta de veículos, feita com Django. Usuários podem pesquisar carros e, após autenticação, cadastrar, editar e excluir veículos. O sistema também registra resumos do inventário.

## Requisitos

- Python 3.12 ou superior
- PostgreSQL
- Chave da API OpenAI para cadastrar carros sem descrição

## Instalação e configuração

No PowerShell, crie e ative um ambiente virtual e instale as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copie `.env.example` para `.env` e preencha `DJANGO_SECRET_KEY`, `DB_PASSWORD` e `OPENAI_API_KEY`. Ajuste também as demais variáveis de banco se necessário. O arquivo `.env` local não deve ser versionado.

Crie no PostgreSQL o banco indicado por `DB_NAME` (por padrão, `carros`) e execute as migrações:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

## Executar

```powershell
python manage.py runserver
```

Abra `http://127.0.0.1:8000/cars/`. Rotas principais:

| Caminho | Uso |
| --- | --- |
| `/cars/` | Listagem e pesquisa |
| `/cars/newcar/` | Cadastro (requer login) |
| `/cars/<id>/` | Detalhes |
| `/cars/<id>/update/` | Edição (requer login) |
| `/cars/<id>/delete/` | Exclusão (requer login) |
| `/cars/resume` | Resumo do inventário (requer login) |
| `/register/` e `/login/` | Cadastro e autenticação |
| `/admin/` | Administração Django |

Quando um carro é salvo sem descrição, um sinal do Django solicita a geração de uma descrição pela integração em `openai_api/client.py`. Fotos ficam em `media/cars/`.

## Estrutura

- `app/`: configuração e rotas do projeto.
- `cars/`: modelos, formulários, telas e sinais de carros e inventário.
- `accounts/`: cadastro e autenticação.
- `openai_api/`: integração com a API OpenAI.
