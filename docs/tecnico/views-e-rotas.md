# Views e rotas

Esta página cobre o caminho do backend: como as **URLs** mapeiam para **views**, e
como os **forms** validam e gravam os dados.

## Roteamento

Há dois arquivos de URLs: o **global** (do projeto) distribui as rotas; o **do app**
define as rotas específicas.

### URLs globais (`sistema/urls.py`)

```python
from django.contrib import admin
from django.contrib.auth import views as auth_views  # login/logout prontos
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Login usa a LoginView pronta, mas com nosso template
    path('login/',  auth_views.LoginView.as_view(template_name='intranet/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Tudo que não é admin/login/logout vai para o app intranet
    path('', include('intranet.urls')),

# Em DEBUG=True, serve os uploads de /media/
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### URLs do app (`intranet/urls.py`)

O `app_name = 'intranet'` cria um **namespace**, usado nos templates como
`{% url 'intranet:medico-list' %}`. O trecho `<int:pk>` é um parâmetro dinâmico:
captura o número da URL e o entrega à view como `pk`.

```python
app_name = 'intranet'

urlpatterns = [
    path('',      views.index, name='index'),   # landing (não logado)
    path('home/', views.home,  name='home'),    # home (logado)

    # CRUD de Médicos
    path('medicos/',                  views.MedicoListView.as_view(),   name='medico-list'),
    path('medicos/novo/',             views.MedicoCreateView.as_view(), name='medico-create'),
    path('medicos/<int:pk>/editar/',  views.MedicoUpdateView.as_view(), name='medico-update'),
    path('medicos/<int:pk>/excluir/', views.MedicoDeleteView.as_view(), name='medico-delete'),

    # CRUD de Pacientes e Consultas seguem o mesmo padrão
    # pacientes/ ... consultas/ ...
]
```

Cada entidade tem quatro rotas: **listar**, **criar**, **editar** (`<int:pk>`) e
**excluir** (`<int:pk>`).

## Formulários (`intranet/forms.py`)

Um **`ModelForm`** é um formulário gerado a partir de um Model: ele já sabe os
campos, quais são obrigatórios e como validar cada tipo.

O `MedicoForm` e o `PacienteForm` são diretos. O `ConsultaForm` é o mais rico
porque tem **dois campos extras** que não existem no model:

```python
class ConsultaForm(forms.ModelForm):

    # Campo extra: só filtra os médicos no frontend (não é salvo)
    especialidade = forms.ChoiceField(
        choices=[('', 'Selecione uma especialidade')] + ESPECIALIDADES,
        required=False, label='Especialidade',
    )

    # Campo extra: recebe o CPF digitado e busca o paciente
    cpf_paciente = forms.CharField(max_length=14, label='CPF do Paciente')

    class Meta:
        model  = Consulta
        fields = ['medico_id', 'horario', 'observacao']  # sem paciente_id: vem do CPF
        widgets = {
            'horario': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Só médicos ativos entram no dropdown
        self.fields['medico_id'].queryset = Medico.objects.filter(ativo=True).order_by('nome')
        self.fields['medico_id'].empty_label = 'Selecione um médico'
        self.fields['observacao'].required = False

    def clean_cpf_paciente(self):
        # clean_<campo>: validação automática ao chamar form.is_valid()
        cpf = self.cleaned_data.get('cpf_paciente', '')
        cpf_limpo = cpf.replace('.', '').replace('-', '').replace(' ', '')
        try:
            # Retorna o OBJETO Paciente (não o CPF!)
            return Paciente.objects.get(cpf=cpf_limpo, ativo=True)
        except Paciente.DoesNotExist:
            raise forms.ValidationError(
                'Paciente com este CPF não encontrado. Cadastre o paciente primeiro.'
            )

    def save(self, commit=True):
        instance = super().save(commit=False)
        # associa o paciente encontrado por CPF à consulta
        instance.paciente_id = self.cleaned_data['cpf_paciente']
        if commit:
            instance.save()
        return instance
```

!!! tip "O truque do CPF"
    `clean_cpf_paciente` devolve o **objeto** `Paciente` em vez de uma string. No
    `save`, esse objeto é atribuído a `instance.paciente_id`. Assim o usuário digita
    um CPF e o sistema resolve o vínculo com o paciente sozinho.

## Views (`intranet/views.py`)

O projeto usa dois estilos de view.

### Views de função (lógica simples)

```python
def index(request):
    if request.user.is_authenticated:      # já logado?
        return redirect('intranet:home')   # vai para a home
    return render(request, 'intranet/index.html')

@login_required                            # exige login; senão, vai para /login/
def home(request):
    return render(request, 'intranet/home.html')
```

### Views de classe (CRUD padrão)

As telas de CRUD herdam das *generic views* do Django (`ListView`, `CreateView`,
`UpdateView`, `DeleteView`) e do `LoginRequiredMixin` (que deve vir **primeiro** na
herança). Assim, quase não escrevemos lógica:

```python
class MedicoListView(LoginRequiredMixin, ListView):
    model               = Medico
    template_name       = 'intranet/medico/listagem.html'
    context_object_name = 'medicos'        # variável {{ medicos }} no template

    def get_queryset(self):
        return Medico.objects.filter(ativo=True).order_by('nome')  # só ativos


class MedicoCreateView(LoginRequiredMixin, CreateView):
    model         = Medico
    form_class    = MedicoForm
    template_name = 'intranet/medico/formulario.html'
    success_url   = reverse_lazy('intranet:medico-list')  # para onde ir ao salvar

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Cadastro de Médico'
        return ctx
```

A `ConsultaListView` usa `select_related('paciente_id', 'medico_id')` para trazer
paciente e médico em **uma única query** (evita o *problema N+1*) e ordena por
`-horario` (mais recentes primeiro).

### Function-based × Class-based

| Aspecto | Function-based (`def`) | Class-based (`class`) |
|---|---|---|
| Quando usar | Lógica simples e personalizada | Operações padrão de CRUD |
| Código | Explícito — você escreve tudo | Conciso — herda comportamentos |
| Proteção de login | `@login_required` | `LoginRequiredMixin` |
| Exemplos | `index`, `home` | `ListView`, `CreateView`… |

Para as regras que essas views aplicam (ativos, status, ordenação), veja
[Regras de negócio](regras-de-negocio.md).
