# Rodar localmente

Passo a passo para colocar o Vollmed no ar na sua máquina.

## Pré-requisitos

- **Python 3** instalado.
- Saber ativar um ambiente virtual no seu sistema.

!!! info "Por que ambiente virtual"
    O `.venv` isola as dependências do projeto (Django, Pillow) do resto do sistema,
    evitando conflitos de versão entre projetos.

## Primeira execução

=== "macOS / Linux"
    ```bash
    # 1. Cria e ativa o ambiente virtual
    python -m venv .venv
    source .venv/bin/activate

    # 2. Instala as dependências
    pip install django pillow

    # 3. Cria as tabelas no banco (aplica as migrations)
    python manage.py migrate

    # 4. Cria o usuário administrador (login da área interna)
    python manage.py createsuperuser

    # 5. Sobe o servidor de desenvolvimento
    python manage.py runserver
    ```

=== "Windows"
    ```bat
    python -m venv .venv
    .venv\Scripts\activate

    pip install django pillow

    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver
    ```

Acesse **http://127.0.0.1:8000/** e faça login com o superusuário criado.

!!! tip "Pillow é obrigatório"
    O `ImageField` (foto de médicos/pacientes) exige a biblioteca **Pillow**. Sem
    ela, as migrations que envolvem imagem falham. Por isso `pip install django pillow`.

## Recriar o projeto do zero

Caso precise reconstruir a estrutura Django do zero (referência histórica de como o
projeto foi criado):

```bash
python -m venv .venv
source .venv/bin/activate
pip install django pillow

# Cria o projeto "sistema" na pasta atual e o app "intranet"
django-admin startproject sistema .
python manage.py startapp intranet

python manage.py runserver
```

Depois é preciso registrar o app `intranet` em `INSTALLED_APPS` (em
`sistema/settings.py`) e recriar models, views, forms, urls e templates.

## Comandos do dia a dia

```bash
# Ativar o ambiente virtual (sempre, antes de trabalhar)
source .venv/bin/activate      # macOS/Linux
.venv\Scripts\activate         # Windows

# Subir o servidor
python manage.py runserver     # http://127.0.0.1:8000/

# Depois de alterar models.py
python manage.py makemigrations
python manage.py migrate

# Criar um novo administrador
python manage.py createsuperuser
```

Para inspecionar dados e rodar queries, veja [Manutenção e dados](manutencao.md).
