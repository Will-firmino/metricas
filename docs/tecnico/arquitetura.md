# Arquitetura

O Vollmed é uma aplicação **Django** que segue o padrão **MVT** (Model – View –
Template), a variação do Django para o clássico MVC.

## O padrão MVT

| Camada | Responsabilidade | No nosso projeto |
|---|---|---|
| **Model** | Define a estrutura do banco de dados | `intranet/models.py` |
| **View** | Recebe a requisição, processa e retorna a resposta | `intranet/views.py` |
| **Template** | A interface HTML exibida ao usuário | `intranet/templates/` |

O Django resolve automaticamente os problemas mais comuns da web (banco de dados,
autenticação, formulários, roteamento), deixando o foco na lógica do projeto.

## Projeto × App

Um projeto Django é composto por um **projeto** (configurações globais) e um ou
mais **apps** (módulos de funcionalidade):

- **Projeto `sistema`** — configurações globais em `sistema/settings.py` e o
  roteamento raiz em `sistema/urls.py`.
- **App `intranet`** — onde vive toda a funcionalidade: models, views, forms,
  urls, admin e templates.

```
sistema_medico_django/
├── manage.py              # utilitário de linha de comando do Django
├── db.sqlite3             # banco de dados (arquivo único SQLite)
├── media/                 # uploads dos usuários (imagens)
├── sistema/               # o PROJETO (configuração global)
│   ├── settings.py        # configurações
│   └── urls.py            # roteamento raiz
└── intranet/              # o APP (funcionalidade)
    ├── models.py          # tabelas do banco
    ├── admin.py           # registro no painel /admin/
    ├── forms.py           # formulários (ModelForm)
    ├── views.py           # lógica (function e class-based views)
    ├── urls.py            # rotas do app
    ├── migrations/        # histórico de alterações do banco
    ├── templates/intranet # HTML
    └── static/intranet    # CSS, JS e imagens do projeto
```

## O caminho de uma requisição

```mermaid
flowchart LR
    U[Navegador] -->|GET /medicos/| RU[sistema/urls.py]
    RU -->|include| AU[intranet/urls.py]
    AU -->|resolve o name| V[View: MedicoListView]
    V -->|consulta via ORM| M[(Model / SQLite)]
    M --> V
    V -->|render com contexto| T[Template listagem.html]
    T -->|HTML pronto| U
```

1. O navegador pede uma URL.
2. `sistema/urls.py` distribui: `/admin/`, `/login/`, `/logout/` são tratados
   direto; todo o resto é delegado (`include`) para `intranet/urls.py`.
3. A rota do app aponta para uma **view**.
4. A view usa o **ORM** para consultar/gravar no banco e monta um **contexto**.
5. O **template** é renderizado com esse contexto e o HTML volta ao navegador.

## Arquivos estáticos × mídia

O Django separa dois tipos de arquivo:

- **Estáticos** (`static/`): CSS, JavaScript e imagens **do projeto** (logo, ícones).
  Servidos pela URL `STATIC_URL = 'static/'`.
- **Mídia** (`media/`): **uploads feitos pelo usuário** (ex.: foto do médico via
  `ImageField`). Configurados por `MEDIA_URL` e `MEDIA_ROOT`; em desenvolvimento,
  são servidos por `static(settings.MEDIA_URL, ...)` no `urls.py`.

!!! info "Por que SQLite"
    O banco é o **SQLite** (`django.db.backends.sqlite3`), um arquivo único
    (`db.sqlite3`) — perfeito para desenvolvimento e aprendizado, sem servidor de
    banco separado. Para produção, o motor pode ser trocado por PostgreSQL/MySQL sem
    mudar os models. Veja [Deploy](../operacao/deploy.md).

## Próximas leituras

- [Modelo de dados](modelo-de-dados.md) — as três tabelas e seus relacionamentos.
- [Views e rotas](views-e-rotas.md) — URLs, forms e views.
- [Frontend (templates)](frontend.md) — herança de templates e o filtro em JS.
