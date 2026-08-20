# Deploy

O projeto nasce configurado para **desenvolvimento** (SQLite, `DEBUG = True`). Esta
página lista o que precisa mudar para colocá-lo em produção com segurança.

!!! warning "Nunca suba com a configuração de desenvolvimento"
    `DEBUG = True` expõe páginas de erro detalhadas (com trechos de código e
    variáveis) e a `SECRET_KEY` do repositório é pública. Ambos são riscos sérios de
    segurança em produção.

## Checklist de segurança (`sistema/settings.py`)

```python
# 1. Desligue o modo debug
DEBUG = False

# 2. Informe os domínios/IPs que podem servir o site
ALLOWED_HOSTS = ['seu-dominio.com', 'www.seu-dominio.com']

# 3. Nunca deixe a SECRET_KEY no código — leia de variável de ambiente
import os
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
```

| Item | Desenvolvimento | Produção |
|---|---|---|
| `DEBUG` | `True` | **`False`** |
| `SECRET_KEY` | fixa no arquivo | **variável de ambiente** |
| `ALLOWED_HOSTS` | `[]` | **lista dos domínios reais** |
| Banco | SQLite | PostgreSQL/MySQL (recomendado) |
| Arquivos estáticos | servidos pelo `runserver` | `collectstatic` + servidor web/CDN |

## Banco de dados

O SQLite é ótimo para aprender, mas para produção troca-se o motor — **sem mexer nos
models**:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME':     os.environ['DB_NAME'],
        'USER':     os.environ['DB_USER'],
        'PASSWORD': os.environ['DB_PASSWORD'],
        'HOST':     os.environ['DB_HOST'],
        'PORT':     '5432',
    }
}
```

Depois de configurar, rode `python manage.py migrate` no ambiente de produção.

## Arquivos estáticos e mídia

Em produção, o Django **não** serve estáticos sozinho. Reúna todos em uma pasta e
sirva-a pelo servidor web (Nginx, Whitenoise, CDN…):

```python
STATIC_ROOT = BASE_DIR / 'staticfiles'   # destino do collectstatic
```

```bash
python manage.py collectstatic
```

Os **uploads** (`media/`, fotos) também precisam ser servidos por fora do Django e,
idealmente, guardados em armazenamento persistente (ex.: um bucket de objetos).

## Servidor de aplicação

Use um servidor WSGI de produção (Gunicorn/uWSGI) atrás de um proxy reverso, em vez
do `runserver` (que é só para desenvolvimento):

```bash
pip install gunicorn
gunicorn sistema.wsgi
```

!!! tip "Um requirements.txt ajuda"
    Congele as dependências com `pip freeze > requirements.txt` para reproduzir o
    ambiente no servidor com `pip install -r requirements.txt`.
