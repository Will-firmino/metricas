# Visão geral do produto

## O problema que o Vollmed resolve

Uma clínica precisa manter, em um só lugar, **quem são seus médicos**, **quem são
seus pacientes** e **quais consultas estão agendadas** entre eles. O Vollmed
oferece exatamente isso: uma área interna onde a equipe cadastra médicos e
pacientes e agenda consultas, com listagens, edição e exclusão de cada registro.

## Os três cadastros (módulos)

O sistema gira em torno de três entidades, cada uma com um CRUD completo
(**C**riar, **L**er/listar, **U**pdate/editar, **D**elete/excluir):

<div class="grid cards" markdown>

- :material-doctor: **Médicos**
  Nome, e-mail, telefone, CRM e especialidade. Só médicos **ativos** aparecem para agendamento.

- :material-account-injury: **Pacientes**
  Nome, e-mail, telefone e CPF. O CPF é a chave usada para vincular o paciente a uma consulta.

- :material-calendar-clock: **Consultas**
  Ligam um paciente a um médico em uma data/hora, com um **status** (Agendada, Confirmada, Cancelada, Realizada).

</div>

## Vocabulário do sistema

| Termo | O que significa |
|---|---|
| **Médico** | Profissional cadastrado, com uma **especialidade** (Cardiologia, Ortopedia, etc.) e um **CRM**. |
| **Paciente** | Pessoa atendida, identificada de forma única pelo **CPF**. |
| **Consulta** | Agendamento que une um paciente e um médico em um **horário**, com um **status**. |
| **Especialidade** | Área médica. Serve para **filtrar** quais médicos podem ser escolhidos numa consulta. |
| **Status da consulta** | Situação atual: `Agendada`, `Confirmada`, `Cancelada` ou `Realizada`. |
| **Ativo** | Marcador (verdadeiro/falso) que "esconde" médicos e pacientes sem apagá-los do banco. |

!!! tip "Exclusão lógica vs. exclusão real"
    Médicos e pacientes têm um campo `ativo`. As listagens mostram apenas os ativos —
    então é possível "remover" alguém da operação sem perder o histórico. Já a
    **exclusão** (botão *excluir*) apaga o registro de fato. Veja
    [Regras de negócio](../tecnico/regras-de-negocio.md).

## Como o sistema se apresenta ao usuário

- **Página inicial pública** (`/`): quando ninguém está logado, mostra uma landing
  page com botão de **Login**. Se o usuário já estiver logado, é redirecionado
  direto para a área interna.
- **Área interna** (`/home/` e telas de cadastro): protegida por login. O cabeçalho
  ganha um menu **CADASTROS** (Médicos, Pacientes, Consultas) e o nome do usuário
  com a opção **Sair**.

Para o passo a passo de cada operação, veja [Fluxos principais](fluxos.md).
