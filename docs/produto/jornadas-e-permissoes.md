# Jornadas e permissões

O Vollmed tem um modelo de acesso simples: existe uma **parte pública** (a landing
page) e uma **área interna** que só abre para quem está **autenticado**. Toda a
autenticação usa o sistema pronto do Django (`django.contrib.auth`).

## Quem acessa o quê

| Área | Rota | Exige login? |
|---|---|---|
| Landing page | `/` | Não |
| Login | `/login/` | Não |
| Home interna | `/home/` | **Sim** |
| Médicos (listar/criar/editar/excluir) | `/medicos/...` | **Sim** |
| Pacientes (listar/criar/editar/excluir) | `/pacientes/...` | **Sim** |
| Consultas (listar/criar/editar/excluir) | `/consultas/...` | **Sim** |
| Painel administrativo | `/admin/` | **Sim** (usuário staff) |

!!! note "Um único tipo de usuário logado"
    O sistema não separa perfis (ex.: recepcionista × gestor). Existe apenas a
    distinção **logado × não logado**. Qualquer usuário autenticado enxerga e opera
    todos os cadastros. O `/admin/` é a exceção: usa a conta **superusuária/staff**
    criada com `createsuperuser`.

## A jornada de login

```mermaid
flowchart TD
    A[Usuário acessa /] --> B{Está logado?}
    B -- Sim --> C[Redireciona para /home/]
    B -- Não --> D[Mostra landing com botão Login]
    D --> E[/login/ — formulário usuário e senha/]
    E --> F{Credenciais válidas?}
    F -- Não --> G[Mensagem: usuário ou senha incorretos]
    G --> E
    F -- Sim --> H[Vai para LOGIN_REDIRECT_URL = /home/]
    H --> I[Menu CADASTROS liberado]
```

## Proteção das telas

A área interna é protegida de duas formas equivalentes, dependendo do tipo de view:

- **Views de função** usam o decorator `@login_required` (ex.: `home`).
- **Views de classe** herdam de `LoginRequiredMixin` (ex.: todas as telas de CRUD).

Se um visitante não logado tentar abrir `/medicos/`, o Django o envia para
`/login/` e guarda o destino em `?next=/medicos/`, para retornar exatamente àquela
página após o login.

!!! tip "Onde isso é configurado"
    As rotas de redirecionamento ficam em `sistema/settings.py`:
    `LOGIN_URL = '/login/'`, `LOGIN_REDIRECT_URL = '/home/'` e
    `LOGOUT_REDIRECT_URL = '/'`. Detalhes em
    [Regras de negócio](../tecnico/regras-de-negocio.md) e
    [Views e rotas](../tecnico/views-e-rotas.md).

## Logout

O botão **Sair** fica no menu do usuário logado. Por segurança, o logout é enviado
por **POST** (com `{% csrf_token %}`), nunca por um link `GET` — isso evita que um
link malicioso deslogue o usuário sem sua ação.
