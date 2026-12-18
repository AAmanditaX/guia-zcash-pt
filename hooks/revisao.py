"""Acompanhamento das revisões do Guia Zcash PT.

Este hook do MkDocs:

1. lê, em cada página, o tipo (estável ou atualizável, no cabeçalho YAML)
   e a linha "Última revisão: <mês> de <ano>";
2. acrescenta "por <revisor>" a essa linha e, nas páginas atualizáveis,
   a data prevista da próxima revisão;
3. monta a tabela da página acompanhamento.md;
4. avisa (e, com --strict, interrompe o build) quando falta o tipo ou a data.

Intervalos de revisão: estável a cada 6 meses; atualizável a cada 3 meses.
"""

import datetime
import logging
import re

import yaml

log = logging.getLogger("mkdocs.hooks.revisao")

MESES = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]
INTERVALO = {"estável": 6, "atualizável": 3}
SEM_REVISAO = {"index.md", "sobre.md", "galeria.md", "acompanhamento.md"}
RE_REVISAO = re.compile(r"Última revisão: (\w+) de (\d{4})")
RE_TITULO = re.compile(r"^# (.+)$", re.M)
RE_META = re.compile(r"\A---\n(.*?)\n---\n", re.S)
MARCA_TABELA = "<!-- tabela-de-revisoes -->"

_paginas = []


def _somar_meses(ano, mes, n):
    total = ano * 12 + (mes - 1) + n
    return total // 12, total % 12 + 1


def _nome(ano, mes):
    return f"{MESES[mes - 1]} de {ano}"


def _ler(arquivo):
    texto = open(arquivo.abs_src_path, encoding="utf-8").read()
    meta = {}
    m = RE_META.match(texto)
    if m:
        meta = yaml.safe_load(m.group(1)) or {}
    return texto, meta


def on_files(files, config, **kwargs):
    _paginas.clear()
    revisor_padrao = config.get("extra", {}).get("revisor_padrao", "")
    hoje = datetime.date.today()
    for arquivo in files.documentation_pages():
        caminho = arquivo.src_uri
        if caminho in SEM_REVISAO:
            continue
        texto, meta = _ler(arquivo)
        tipo = meta.get("tipo")
        rev = RE_REVISAO.search(texto)
        if tipo not in INTERVALO:
            log.warning("%s: falta 'tipo: estável' ou 'tipo: atualizável' no cabeçalho", caminho)
            continue
        if not rev or rev.group(1).lower() not in MESES:
            log.warning("%s: falta a linha 'Última revisão: <mês> de <ano>'", caminho)
            continue
        mes = MESES.index(rev.group(1).lower()) + 1
        ano = int(rev.group(2))
        prox_ano, prox_mes = _somar_meses(ano, mes, INTERVALO[tipo])
        titulo = RE_TITULO.search(texto)
        _paginas.append({
            "caminho": caminho,
            "titulo": titulo.group(1).strip() if titulo else caminho,
            "tipo": tipo,
            "revisor": meta.get("revisado_por", revisor_padrao),
            "revisao": (ano, mes),
            "proxima": (prox_ano, prox_mes),
            "atrasada": (prox_ano, prox_mes) <= (hoje.year, hoje.month),
        })
    return files


def _tabela(pagina_atual):
    linhas = [
        "| Página | Tipo | Última revisão | Revisado por | Próxima revisão | Situação |",
        "|---|---|---|---|---|---|",
    ]
    for p in sorted(_paginas, key=lambda p: (p["proxima"], p["titulo"])):
        link = _link_relativo(pagina_atual, p["caminho"])
        situacao = "**Revisar**" if p["atrasada"] else "Em dia"
        linhas.append(
            f"| [{p['titulo']}]({link}) | {p['tipo'].capitalize()} | "
            f"{_nome(*p['revisao'])} | {p['revisor']} | {_nome(*p['proxima'])} | {situacao} |"
        )
    return "\n".join(linhas)


def _link_relativo(origem, destino):
    profundidade = origem.count("/")
    return "../" * profundidade + destino


def on_page_markdown(markdown, page, config, files, **kwargs):
    caminho = page.file.src_uri
    if caminho == "acompanhamento.md":
        hoje = datetime.date.today()
        return markdown.replace(MARCA_TABELA, _tabela(caminho)).replace(
            "<!-- data-da-publicacao -->", f"{hoje.day} de {MESES[hoje.month - 1]} de {hoje.year}"
        )
    info = next((p for p in _paginas if p["caminho"] == caminho), None)
    if not info:
        return markdown

    def completar(m):
        extra = f", por {info['revisor']}" if info["revisor"] else ""
        if info["tipo"] == "atualizável":
            extra += f" · Página atualizável: próxima revisão em {_nome(*info['proxima'])}"
        return m.group(0) + extra

    return RE_REVISAO.sub(completar, markdown, count=1)
