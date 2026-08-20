# Frontend (templates)

O frontend são **templates Django**: arquivos HTML com marcadores especiais
(`{{ variável }}`, `{% tag %}`) que o Django processa antes de enviar ao navegador.
O recurso central é a **herança de templates**.

## Herança de templates

Um template "filho" estende um "pai" e sobrescreve apenas os **blocos** de que
precisa. A hierarquia do projeto:

```mermaid
flowchart TD
    B["base.html<br/>(estrutura + header público)"]
    L["base_logado.html<br/>(sobrescreve header com menu)"]
    LOGIN["login.html"]
    IDX["index.html (landing)"]
    LIST["medico/listagem.html<br/>paciente/… · consulta/…"]
    FORM["*/formulario.html"]

    B --> LOGIN
    B --> IDX
    B --> L
    L --> LIST
    L --> FORM
```

- **`base.html`** define o esqueleto: `<head>`, o CSS, o header **público** (com
  botão Login) e os blocos `{% block content %}`, `{% block extra_scripts %}` etc.
- **`base_logado.html`** herda de `base.html` e **sobrescreve o header** com o menu
  **CADASTROS** e o menu do usuário logado (com o botão **Sair**).

```django
{% extends 'intranet/base.html' %}   {# herda o esqueleto #}
{% load static %}

{% block header %}
  {# ...cabeçalho com menu de logado... #}
{% endblock %}
```

## Arquivos estáticos nos templates

Sempre carregue `{% load static %}` no topo e referencie os arquivos com
`{% static '...' %}` — **nunca** com caminhos relativos (`../style.css`), porque a
mesma página pode ser servida de várias URLs.

```django
{% load static %}
<link rel="stylesheet" href="{% static 'intranet/style.css' %}">
<img src="{% static 'intranet/assets/logo.svg' %}" alt="Logo">
```

## Página de login

O template de login envia um `POST` com os campos `username` e `password` (nomes que
a `LoginView` do Django espera). O `{% csrf_token %}` é obrigatório e `form.errors`
mostra a mensagem de credenciais inválidas.

```django
<form method="post">
  {% csrf_token %}
  {% if form.errors %}
    <p style="color:#c00;">Usuário ou senha incorretos. Tente novamente.</p>
  {% endif %}
  <input name="username" type="text" required autofocus>
  <input name="password" type="password" required>
  <input type="hidden" name="next" value="{{ next }}">
  <button type="submit">Entrar</button>
</form>
```

## Listagens

As listagens iteram sobre a variável enviada pela view (`{% for medico in medicos %}`)
e tratam o caso vazio com `{% empty %}`. Os links de editar/excluir usam a chave
primária (`medico.pk`) na URL:

```django
{% for medico in medicos %}
<tr>
  <td>{{ medico.nome }} {{ medico.sobrenome }}</td>
  <td>{{ medico.email }}</td>
  <td>{{ medico.crm }}</td>
  <td>{{ medico.especialidade }}</td>
  <td>
    <a href="{% url 'intranet:medico-update' medico.pk %}">editar</a>
    <a href="{% url 'intranet:medico-delete' medico.pk %}">excluir</a>
  </td>
</tr>
{% empty %}
  <tr><td colspan="5">Nenhum médico cadastrado.</td></tr>
{% endfor %}
```

Na **listagem de consultas**, como as FKs guardam objetos, acessamos
`consulta.paciente_id.nome`, formatamos a data com `{{ consulta.horario|date:"d/m/Y H:i" }}`
e mostramos o status por extenso com `{{ consulta.get_status_display }}`.

## O filtro de médicos por especialidade (JavaScript)

O formulário de consulta filtra os médicos **no navegador**. A view injeta a lista
de médicos ativos como JSON (`medicos_json`) e o script filtra o `<select>` conforme
a especialidade escolhida:

```html
<script>
  // JSON de médicos injetado pela view; |escapejs escapa aspas para uso seguro em JS
  const todosOsMedicos = JSON.parse('{{ medicos_json|escapejs }}');

  function filtrarMedicos() {
    const especialidade = document.getElementById('id_especialidade').value;
    const selectMedico  = document.getElementById('id_medico_id');
    const valorAtual    = selectMedico.value;   // guarda a seleção (modo edição)

    selectMedico.innerHTML = '<option value="">---------</option>';

    const lista = especialidade
      ? todosOsMedicos.filter(m => m.especialidade === especialidade)
      : todosOsMedicos;

    lista.forEach(m => {
      const opt = document.createElement('option');
      opt.value = m.id;
      opt.textContent = m.nome + ' ' + m.sobrenome;
      if (String(m.id) === String(valorAtual)) opt.selected = true;
      selectMedico.appendChild(opt);
    });
  }

  document.getElementById('id_especialidade').addEventListener('change', filtrarMedicos);
  window.addEventListener('DOMContentLoaded', filtrarMedicos);  // roda ao abrir (edição)
</script>
```

!!! note "Dois filtros, dois lugares"
    A **especialidade** filtra os médicos no **cliente** (JavaScript), sem ir ao
    servidor. Já o **CPF** é resolvido no **servidor** (no `clean_cpf_paciente` do
    form). Veja [Views e rotas](views-e-rotas.md).

## Detalhe do menu dropdown (CSS)

O menu **CADASTROS** aparece no `:hover`. O truque é `position: relative` no pai e
`position: absolute` no menu:

```css
.header .dropdown { position: relative; }          /* ancora o menu */
.header .dropdown-menu {
  display: none; position: absolute; top: 100%; left: 0;
  z-index: 1; min-width: 150px;
}
.header .dropdown:hover .dropdown-menu { display: block; }  /* mostra no hover */
```
