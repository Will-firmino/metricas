# Manutenção e dados

Como inspecionar, alterar e administrar os dados do Vollmed no dia a dia.

## Painel administrativo (`/admin/`)

O Django gera um painel pronto em `/admin/`. Os três models são registrados em
`intranet/admin.py`, e `list_display` define as colunas exibidas:

```python
from django.contrib import admin
from intranet import models

@admin.register(models.Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'telefone', 'especialidade', 'ativo')

@admin.register(models.Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'telefone', 'ativo')

@admin.register(models.Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = ('id', 'paciente_id', 'medico_id', 'status')
```

Acesse com o superusuário criado no `createsuperuser`. É a forma mais rápida de
corrigir um registro, marcar alguém como inativo ou conferir dados.

## Alterando a estrutura do banco

Sempre que mudar `intranet/models.py` (novo campo, novo tipo), gere e aplique
migrations:

```bash
python manage.py makemigrations   # cria o arquivo de migration
python manage.py migrate          # aplica no banco
python manage.py sqlmigrate intranet 0002   # (opcional) ver o SQL gerado
```

!!! warning "Migrations fazem parte do código"
    Os arquivos em `intranet/migrations/` devem ser versionados junto com o projeto.
    Eles são o histórico que permite recriar o banco em qualquer máquina.

## Consultando dados pelo shell

O `shell` abre um Python já com o contexto do Django — ótimo para testar queries do
ORM:

```bash
python manage.py shell
```

```python
from intranet.models import Medico, Paciente, Consulta

Medico.objects.all()                 # todos os médicos
Medico.objects.filter(ativo=True)    # apenas ativos
Medico.objects.get(pk=1)             # busca pelo id

# Paciente por CPF (como o formulário de consulta faz)
Paciente.objects.get(cpf='12345678901', ativo=True)

# Consultas mais recentes, com médico e paciente em uma query
Consulta.objects.select_related('paciente_id', 'medico_id').order_by('-horario')
```

## Backup do banco (SQLite)

Com SQLite, o banco é um **arquivo único** (`db.sqlite3`). Fazer backup é copiar o
arquivo:

```bash
cp db.sqlite3 backups/db-$(date +%Y%m%d).sqlite3
```

Para exportar/importar dados de forma independente do motor de banco, use os
utilitários do Django:

```bash
# Exporta todos os dados para um JSON
python manage.py dumpdata intranet --indent 2 > backup.json

# Reimporta a partir do JSON
python manage.py loaddata backup.json
```

## Uploads (pasta `media/`)

As imagens enviadas ficam em `media/img/ANO/MES/`. Inclua essa pasta na sua rotina de
backup, pois ela **não** está no banco — apenas o caminho do arquivo é guardado no
`ImageField`.
