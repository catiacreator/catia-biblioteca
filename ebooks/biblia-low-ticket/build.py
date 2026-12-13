"""Gera index.html a partir de pesquisas/biblia-do-low-ticket.md e template.html."""
import pathlib
here = pathlib.Path(__file__).parent
md = (here / "../../pesquisas/biblia-do-low-ticket.md").read_text(encoding="utf-8")
md = md[md.index("# Livro 1 —"):]
W = lambda k: f'\n<div class="w" data-w="{k}"></div>\n\n'
for marker, widget in [("## 2.4 ", "calc"), ("## 3.7 ", "score"), ("## 4.2 ", "promise"), ("## 14.4 ", "diag")]:
    assert md.count(marker) == 1, marker
    md = md.replace(marker, W(widget) + marker)
assert "</script" not in md.lower()
html = (here / "template.html").read_text(encoding="utf-8").replace("%%MD%%", md)
(here / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html))
