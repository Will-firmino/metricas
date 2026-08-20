# Vollmed

Documentação técnica e de produto do **Vollmed**, um sistema web de **agendamento
médico** construído com **Django** (Python). O sistema gerencia o cadastro de
**médicos** e **pacientes** e o **agendamento de consultas** entre eles, com área
interna protegida por login.

!!! info "O que é este sistema em uma frase"
    Uma **intranet clínica**: recepção/administrativo cadastra médicos e pacientes e
    agenda consultas (escolhendo a especialidade, o médico e informando o CPF do
    paciente). Todo o acesso às telas de cadastro exige **login**.

!!! note "Nomes no código-fonte"
    A marca do produto é **Vollmed**. No código, o projeto Django se chama `sistema`,
    o app principal é o `intranet` e o layout usa a identidade **Consulta.me**. Onde
    esta documentação cita arquivos (`intranet/models.py`, `sistema/settings.py` etc.),
    ela está se referindo a essa mesma base.

## Para quem é esta documentação

Ela foi escrita para um público misto:

- **Desenvolvedores** que vão manter ou evoluir o código → seções **Técnico** e **Operação**.
- **Produto / ensino** que precisa entender o que o sistema faz e como a jornada
  funciona → seção **Produto**.

## Mapa rápido

<div class="grid cards" markdown>

- :material-lightbulb-on: **[Visão geral do produto](produto/visao-geral.md)**
  O problema que resolve, os três cadastros (médicos, pacientes, consultas) e o vocabulário.

- :material-account-key: **[Jornadas e permissões](produto/jornadas-e-permissoes.md)**
  Como o login protege a área interna e quem enxerga o quê.

- :material-sitemap: **[Arquitetura](tecnico/arquitetura.md)**
  O padrão MVT do Django, a divisão projeto × app e como as peças conversam.

- :material-database: **[Modelo de dados](tecnico/modelo-de-dados.md)**
  As tabelas `Medico`, `Paciente` e `Consulta`, seus campos e relacionamentos.

- :material-function-variant: **[Views e rotas](tecnico/views-e-rotas.md)**
  URLs, formulários (`ModelForm`) e as views baseadas em função e em classe.

- :material-rocket-launch: **[Rodar localmente](operacao/rodar-local.md)**
  Ambiente virtual, migrations, superusuário e servidor de desenvolvimento.

</div>

## Stack em resumo

| Tecnologia | Função no projeto |
|---|---|
| **Python** | Linguagem base de todo o backend |
| **Django** | Framework web: ORM, views, templates, autenticação e admin |
| **SQLite** | Banco de dados relacional (arquivo único, ideal para aprendizado) |
| **HTML + CSS** | Interface visual (templates + arquivos estáticos) |
| **JavaScript** | Filtro dinâmico de médicos por especialidade no formulário de consulta |
