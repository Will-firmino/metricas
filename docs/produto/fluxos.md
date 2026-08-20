# Fluxos principais

Esta página descreve os caminhos que o usuário percorre nas operações do dia a dia.
Todos exigem login (veja [Jornadas e permissões](jornadas-e-permissoes.md)).

## Cadastrar um médico

1. Menu **CADASTROS → Médicos** (`/medicos/`).
2. Botão **Novo Médico** (`/medicos/novo/`).
3. Preencher nome, sobrenome, e-mail, telefone, CRM e escolher a **especialidade**
   em um dropdown fixo.
4. **Salvar** → volta para a listagem, agora com o novo médico.

O médico já nasce com `ativo = True`, então passa a aparecer para agendamento.

## Cadastrar um paciente

Mesmo padrão do médico, em `/pacientes/`: nome, sobrenome, e-mail, telefone e
**CPF**. O CPF é o dado que depois liga o paciente a uma consulta.

## Agendar uma consulta

Este é o fluxo mais rico do sistema, porque combina filtragem no navegador (JavaScript)
com busca no servidor (o CPF).

```mermaid
flowchart TD
    A[/consultas/nova/] --> B[Escolher especialidade]
    B --> C[JS filtra o dropdown de médicos<br/>só os daquela especialidade]
    C --> D[Escolher o médico]
    D --> E[Digitar o CPF do paciente]
    E --> F[Escolher data e hora]
    F --> G[Salvar]
    G --> H{CPF encontra paciente ativo?}
    H -- Não --> I[Erro: paciente não encontrado<br/>cadastre o paciente primeiro]
    I --> E
    H -- Sim --> J[Consulta criada com status Agendada]
    J --> K[Volta para a lista de consultas]
```

Passo a passo:

1. Menu **CADASTROS → Consultas** → **Nova consulta** (`/consultas/nova/`).
2. Selecionar a **especialidade**. Isso não é salvo — serve apenas para o
   JavaScript **filtrar** a lista de médicos.
3. Selecionar o **médico** (a lista já vem filtrada).
4. Digitar o **CPF do paciente**. O servidor usa esse CPF para localizar o
   paciente cadastrado.
5. Escolher **data e hora** em um seletor `datetime-local`.
6. **Salvar**. A consulta é criada com status **Agendada**.

!!! warning "O paciente precisa existir antes"
    Se o CPF informado não corresponder a nenhum paciente **ativo**, o formulário
    recusa o envio com a mensagem *"Paciente com este CPF não encontrado. Cadastre o
    paciente primeiro."*. Ou seja: cadastre o paciente antes de agendar.

## Editar e excluir

- **Editar**: cada linha das listagens tem o ícone de edição, que abre o mesmo
  formulário do cadastro já preenchido. No caso da consulta, a especialidade e o
  CPF do paciente vêm pré-selecionados.
- **Excluir**: abre uma **página de confirmação**. A exclusão só acontece via
  **POST** (proteção contra bots e cliques acidentais).

## Listar consultas

A tela `/consultas/` mostra as consultas ordenadas da **mais recente para a mais
antiga**, exibindo paciente, médico, data/hora formatada (`dd/mm/aaaa hh:mm`) e o
status por extenso (ex.: *Agendada*).
