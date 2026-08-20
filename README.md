# Documentação — Vollmed

Site estático de documentação do **Vollmed** (sistema de agendamento médico em
Django — codinome *Consulta.me*). Feito em **HTML + CSS + JavaScript puro**, sem
framework e sem build de produção — basta subir a pasta em qualquer hospedagem
estática (Netlify, Vercel, GitHub Pages, Railway, Apache/Nginx…).

Usa o mesmo motor de renderização das documentações da EducPay, adaptado para um
**único produto** (sem hub nem seletor de produtos).

## Estrutura

```
documentacao-vollmed/
├── index.html          # página única (SPA por hash: #/vollmed/arquivo.md)
├── assets/
│   ├── styles.css      # estilos (tema claro/escuro, layout)
│   ├── app.js          # roteamento + renderização do Markdown
│   └── data.js         # GERADO — todo o conteúdo embutido
├── docs/               # FONTE — o conteúdo em Markdown
│   ├── index.md
│   ├── produto/        # visão geral, jornadas, fluxos
│   ├── tecnico/        # arquitetura, modelo de dados, views, frontend, regras
│   └── operacao/       # rodar local, deploy, manutenção
├── build.py            # gera assets/data.js a partir de docs/
└── README.md
```

O conteúdo fica **embutido** em `assets/data.js`, então o site funciona sem
servidor de arquivos. Markdown e diagramas são renderizados por
[marked](https://marked.js.org/) e [Mermaid](https://mermaid.js.org/) via CDN.

## Editar / atualizar

1. Edite os arquivos `.md` em `docs/`.
2. Regenere o `data.js`:

```bash
cd documentacao-vollmed
python3 build.py
```

> Ao mexer em `app.js`/`styles.css`, aumente o `?v=` no `index.html` para forçar os
> navegadores a baixar a versão nova (evita cache antigo).

## Prévia local

```bash
cd documentacao-vollmed
python3 -m http.server 8134
```

Acesse http://localhost:8134 .

## Recursos suportados na renderização

Admonitions (`!!! note/tip/warning/info/danger`), diagramas Mermaid, abas
(`=== "Título"`), tabelas, blocos de código com botão "copiar", links entre páginas,
TOC automático, tema claro/escuro e layout responsivo.
