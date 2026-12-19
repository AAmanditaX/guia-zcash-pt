"""Indicação "Passo N de X" nas páginas da Porta de entrada.

A ordem vem do menu (nav no mkdocs.yml). Quando uma página entra ou sai
da seção "Porta de entrada", a numeração se ajusta sozinha.
"""

import re

SECAO = "Porta de entrada"
RE_TITULO = re.compile(r"^# .+$", re.M)

_ordem = {}


def _paginas(item):
    if getattr(item, "is_page", False):
        return [item]
    paginas = []
    for filho in getattr(item, "children", None) or []:
        paginas.extend(_paginas(filho))
    return paginas


def on_nav(nav, config, files):
    _ordem.clear()
    for item in nav.items:
        if getattr(item, "title", None) == SECAO:
            paginas = _paginas(item)
            for i, pagina in enumerate(paginas, 1):
                _ordem[pagina.file.src_uri] = (i, len(paginas))
    return nav


def on_page_markdown(markdown, page, config, files):
    posicao = _ordem.get(page.file.src_uri)
    if not posicao:
        return markdown
    i, total = posicao
    marca = "\n\n*{} · passo {} de {}*".format(SECAO, i, total)
    m = RE_TITULO.search(markdown)
    if not m:
        return markdown
    return markdown[: m.end()] + marca + markdown[m.end():]
