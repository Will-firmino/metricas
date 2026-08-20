# Modelo de dados

Os dados vivem em três tabelas, definidas como classes em `intranet/models.py`.
Cada classe herda de `models.Model` e vira uma tabela; cada atributo vira uma
coluna. O Django converte isso em SQL automaticamente.

## Diagrama de entidades

```mermaid
erDiagram
    MEDICO ||--o{ CONSULTA : "atende"
    PACIENTE ||--o{ CONSULTA : "é atendido em"

    MEDICO {
        int id PK
        string nome
        string sobrenome
        string email
        string telefone
        string crm
        string especialidade
        bool ativo
        datetime criacao_data
    }
    PACIENTE {
        int id PK
        string nome
        string sobrenome
        string email
        string telefone
        string cpf
        bool ativo
        datetime criacao_data
    }
    CONSULTA {
        int id PK
        int paciente_id FK
        int medico_id FK
        datetime horario
        string status
        text observacao
    }
```

Uma **consulta** referencia **um** médico e **um** paciente (relação N:1 via
`ForeignKey`). Um médico ou paciente pode estar em **várias** consultas.

## As três tabelas

```python
from django.utils import timezone  # data/hora com fuso horário correto
from django.db import models


# ─── TABELA: medico ───────────────────────────────────────────────
class Medico(models.Model):
    nome          = models.CharField(max_length=30)
    sobrenome     = models.CharField(max_length=30)
    email         = models.EmailField()               # valida formato de e-mail
    criacao_data  = models.DateTimeField(default=timezone.now)
    telefone      = models.CharField(max_length=15)
    crm           = models.CharField(max_length=6)    # registro médico
    especialidade = models.CharField(max_length=20)   # ex: ORTOPEDIA
    ativo         = models.BooleanField(default=True)  # esconde sem apagar
    mensagem      = models.TextField(blank=True)       # opcional
    imagem        = models.ImageField(upload_to='img/%Y/%m', blank=True)

    def __str__(self):                        # como aparece no admin/terminal
        return f'{self.nome} {self.sobrenome}'


# ─── TABELA: paciente ─────────────────────────────────────────────
class Paciente(models.Model):
    nome         = models.CharField(max_length=50)
    sobrenome    = models.CharField(max_length=50)
    email        = models.EmailField()
    telefone     = models.CharField(max_length=15)
    cpf          = models.CharField(max_length=11)     # 11 dígitos sem formatação
    criacao_data = models.DateTimeField(default=timezone.now)
    mensagem     = models.TextField(blank=True)
    ativo        = models.BooleanField(default=True)
    imagem       = models.ImageField(upload_to='img/%Y/%m', blank=True)

    def __str__(self):
        return f'{self.nome} {self.sobrenome}'


# ─── TABELA: consulta ─────────────────────────────────────────────
class Consulta(models.Model):
    # ForeignKey = relação "muitos para um" (N:1)
    # on_delete=CASCADE: apagar o paciente/médico apaga suas consultas
    paciente_id = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    medico_id   = models.ForeignKey(Medico,   on_delete=models.CASCADE)

    horario     = models.DateTimeField(default=timezone.now)
    observacao  = models.TextField(blank=True)

    status = models.CharField(
        default='A', max_length=1,       # salva 1 caractere: A, X, C ou R
        choices=(
            ('A', 'Agendada'),
            ('X', 'Cancelada'),
            ('C', 'Confirmada'),
            ('R', 'Realizada'),
        )
    )

    def __str__(self):
        # get_status_display() devolve o texto ("Agendada"), não o código ("A")
        return f'Consulta {self.get_status_display()} — {self.paciente_id}'
```

!!! warning "Atenção ao nome das ForeignKeys"
    Os campos se chamam `paciente_id` e `medico_id`, mas **guardam o objeto inteiro**,
    não apenas o número. Por isso, no template escrevemos `consulta.paciente_id.nome`
    (acessando o objeto Paciente relacionado), e não só o id.

## Tipos de campo mais usados

| Campo | Tipo Python | Uso típico |
|---|---|---|
| `CharField` | `str` | Textos curtos com limite (nome, telefone, CRM) |
| `TextField` | `str` | Textos longos sem limite (observação) |
| `EmailField` | `str` | E-mail — valida o formato automaticamente |
| `IntegerField` | `int` | Números inteiros |
| `BooleanField` | `bool` | Ativo/inativo, verdadeiro/falso |
| `DateTimeField` | `datetime` | Data e hora (`horario`, `criacao_data`) |
| `ImageField` | `str` (caminho) | Upload de imagem — exige **Pillow** instalado |
| `ForeignKey` | objeto | Relacionamento N:1 com outra tabela |

## O campo `status` e seus valores

O status é armazenado como **um único caractere** e exibido por extenso graças ao
par `choices` (código no banco, texto na tela):

=== "A — Agendada"
    Estado inicial de toda consulta recém-criada (`default='A'`).

=== "C — Confirmada"
    Consulta cujo comparecimento foi confirmado.

=== "X — Cancelada"
    Consulta cancelada.

=== "R — Realizada"
    Consulta que já aconteceu.

## Migrations — versionamento do banco

Você **não escreve SQL**: edita os models e o Django gera as *migrations* (arquivos
Python que descrevem as mudanças) e as aplica no banco.

```bash
# Gera o arquivo de migration a partir dos models (não altera o banco ainda)
python manage.py makemigrations

# Aplica as migrations pendentes no banco
python manage.py migrate

# (opcional) Ver o SQL que será executado
python manage.py sqlmigrate intranet 0001
```

A primeira migration (`intranet/migrations/0001_initial.py`) cria as três tabelas,
incluindo o campo `id` (`BigAutoField`) que o Django adiciona automaticamente como
chave primária. Veja mais em [Manutenção e dados](../operacao/manutencao.md).
