#!/usr/bin/env python3
"""
Gera assets/data.js a partir da pasta docs/ (documentacao do sistema Vollmed).

Le todos os arquivos .md de docs/, embute o conteudo em um objeto JavaScript
(window.DOCS) que o site consome no navegador.

Uso:  python3 build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"

# Produto unico: Vollmed (sistema medico em Django).
PRODUCT = {
    "id": "vollmed",
    "name": "Vollmed",
    "subtitle": "Sistema de agendamento médico em Django",
    "accent": "#1f7fd4",
    "accent_dark": "#57a8ef",
    "nav": [
        {"section": None, "items": [["Início", "index.md"]]},
        {"section": "Produto", "items": [
            ["Visão geral", "produto/visao-geral.md"],
            ["Jornadas e permissões", "produto/jornadas-e-permissoes.md"],
            ["Fluxos principais", "produto/fluxos.md"],
        ]},
        {"section": "Técnico", "items": [
            ["Arquitetura", "tecnico/arquitetura.md"],
            ["Modelo de dados", "tecnico/modelo-de-dados.md"],
            ["Views e rotas", "tecnico/views-e-rotas.md"],
            ["Frontend (templates)", "tecnico/frontend.md"],
            ["Regras de negócio", "tecnico/regras-de-negocio.md"],
        ]},
        {"section": "Operação", "items": [
            ["Rodar localmente", "operacao/rodar-local.md"],
            ["Deploy", "operacao/deploy.md"],
            ["Manutenção e dados", "operacao/manutencao.md"],
        ]},
    ],
}


def main():
    if not DOCS.is_dir():
        raise SystemExit(f"Pasta nao encontrada: {DOCS}")

    content = {}
    for md in sorted(DOCS.rglob("*.md")):
        rel = md.relative_to(DOCS).as_posix()
        content[f"{PRODUCT['id']}/{rel}"] = md.read_text(encoding="utf-8")

    products_meta = [{
        "id": PRODUCT["id"],
        "name": PRODUCT["name"],
        "subtitle": PRODUCT["subtitle"],
        "accent": PRODUCT["accent"],
        "accentDark": PRODUCT["accent_dark"],
        "nav": PRODUCT["nav"],
        "pdfs": [],
    }]

    data = {"products": products_meta, "content": content}
    out = ROOT / "assets" / "data.js"
    out.write_text("window.DOCS = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")

    kb = out.stat().st_size / 1024
    print(f"OK  {len(content)} paginas  |  data.js {kb:.0f} KB")


if __name__ == "__main__":
    main()
