# Regras de negócio

Reúne, em um só lugar, as decisões que o sistema toma "por trás" das telas — úteis
para quem vai manter ou explicar o comportamento.

## Cadastros (médicos e pacientes)

| Regra | Onde é aplicada |
|---|---|
| Registros nascem **ativos** (`ativo = True`) | `default=True` no model |
| Listagens mostram **apenas ativos**, ordenados por nome | `get_queryset()` das `ListView` |
| O e-mail é validado quanto ao formato | `EmailField` |
| Campos como `criacao_data` e `ativo` são preenchidos automaticamente | não entram no `fields` do form |

!!! note "Ativo ≠ excluído"
    Um médico/paciente com `ativo = False` some das listagens e dos dropdowns, mas
    continua no banco (e suas consultas antigas continuam válidas). Já o botão
    **excluir** apaga o registro de fato.

## Consultas

### Status

- Toda consulta é criada como **Agendada** (`status default = 'A'`).
- Os valores possíveis são fixos: `A` (Agendada), `C` (Confirmada), `X` (Cancelada),
  `R` (Realizada). Na tela, aparecem por extenso via `get_status_display()`.

### Vínculo por CPF

- O paciente **não** é escolhido em um dropdown: o usuário digita o **CPF**, e o
  servidor busca o paciente **ativo** com aquele CPF.
- A busca **remove a formatação** do CPF (`.`, `-`, espaços) antes de consultar.
- Se nenhum paciente ativo tiver aquele CPF, o formulário é **recusado** com a
  mensagem: *"Paciente com este CPF não encontrado. Cadastre o paciente primeiro."*

```mermaid
flowchart LR
    A[CPF digitado] --> B[Remove . - e espaços]
    B --> C{Paciente ativo<br/>com esse CPF?}
    C -- Sim --> D[Vincula o objeto Paciente à consulta]
    C -- Não --> E[ValidationError: cadastre o paciente antes]
```

### Filtro por especialidade

- O campo **especialidade** no formulário de consulta **não é salvo** — serve apenas
  para o JavaScript filtrar quais médicos aparecem no dropdown.
- O dropdown de médicos lista **apenas médicos ativos**, ordenados por nome
  (`Medico.objects.filter(ativo=True).order_by('nome')`).

### Listagem e desempenho

- As consultas são exibidas da **mais recente para a mais antiga** (`order_by('-horario')`).
- A query usa `select_related('paciente_id', 'medico_id')` para trazer médico e
  paciente em **uma só consulta ao banco**, evitando o *problema N+1*.

### Exclusão segura

- Excluir uma consulta (ou médico/paciente) passa por uma **página de confirmação** e
  só efetiva via **POST** com `{% csrf_token %}`.
- `on_delete=CASCADE`: apagar um médico ou paciente apaga também as consultas ligadas
  a ele.

## Autenticação

| Regra | Configuração |
|---|---|
| Sem login, a área interna redireciona para `/login/` | `LOGIN_URL = '/login/'` |
| Após login, vai para a home | `LOGIN_REDIRECT_URL = '/home/'` |
| Após logout, volta à landing | `LOGOUT_REDIRECT_URL = '/'` |
| Logout só por **POST** (proteção CSRF) | `<form method="post">` no template |
| A landing (`/`) redireciona quem **já está logado** para a home | view `index` |

Veja também [Jornadas e permissões](../produto/jornadas-e-permissoes.md).
