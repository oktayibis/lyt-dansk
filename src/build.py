# Wraps each body fragment in the shared street, header and footer and writes <out>/<page>.html (python3 src/build.py .).
import re, sys, pathlib
from street import GULL, street
here = pathlib.Path(__file__).parent
out = pathlib.Path(sys.argv[1])
pages = {
  "index":   ("Lyt Dansk – Learn Danish by ear", "Lyt Dansk – Lær dansk med ørerne", "Lyt Dansk – Danca'yı kulaktan öğren",
              "Lyt Dansk teaches Danish by ear, from DU3 Module 1 towards Prøve i Dansk 3."),
  "support": ("Support – Lyt Dansk", "Hjælp – Lyt Dansk", "Destek – Lyt Dansk", "Help, frequently asked questions and contact for the Lyt Dansk app."),
  "privacy": ("Privacy policy – Lyt Dansk", "Privatlivspolitik – Lyt Dansk", "Gizlilik politikası – Lyt Dansk", "What stays on your iPhone, what Lyt Dansk sends and when, and your rights."),
  "terms":   ("Terms of use – Lyt Dansk", "Vilkår – Lyt Dansk", "Kullanım koşulları – Lyt Dansk", "Terms of use for the Lyt Dansk app."),
}
MAIL = "oktayibis@icloud.com"
nav = [("index", "Home", "Forside", "Ana sayfa"), ("support", "Support", "Hjælp", "Destek"),
       ("privacy", "Privacy", "Privatliv", "Gizlilik"), ("terms", "Terms", "Vilkår", "Koşullar")]
def tri(en, da, tr):
    return f'<span data-lang="en">{en}</span><span data-lang="da">{da}</span><span data-lang="tr">{tr}</span>'
def split(body, page):
    """Takes each language's title and the lines under it out of the body, to stand in the sky."""
    heads = []
    for lang in ("en", "da", "tr"):
        pattern = rf'(<div data-lang="{lang}">\n)(  <h1>.*?</h1>\n  <p class="(?:meta|lead)">.*?</p>\n(?:  <div class="btns">.*?</div>\n)?)'
        body, found = re.subn(pattern, lambda m: heads.append(m[2]) or m[1], body, count=1, flags=re.S)
        assert found == 1, f"{page} has no {lang} title"
    return "\n".join(f'<div data-lang="{l}">\n{h}</div>' for l, h in zip(("en", "da", "tr"), heads)), body

def contents(body):
    """Gives numbered headings an id and lists them, for the long pages."""
    lists = []
    def language(match):
        lang, text, items = match[1], match[0], []
        def heading(h):
            number, name = h[1], h[2]
            items.append(f'<li><a href="#{lang}-{number}">{name}</a></li>')
            return f'<h2 id="{lang}-{number}">{name}</h2>'
        text = re.sub(r"<h2>(\d+)\. (.*?)</h2>", heading, text)
        lists.append(f'<ol data-lang="{lang}">{"".join(items)}</ol>')
        return text
    body = re.sub(r'<div data-lang="(\w\w)">.*?(?=\n<!-- |\Z)', language, body, flags=re.S)
    title = tri("On this page", "På denne side", "Bu sayfada")
    return (f'<div class="long">\n<nav class="toc" aria-label="Contents"><strong>{title}</strong>{"".join(lists)}</nav>\n'
            f'<div class="card text">\n{body}\n</div>\n</div>')

def contact():
    form = (here / "contact.html").read_text()
    form = re.sub(r"\{\{(.*?)\|(.*?)\|(.*?)\}\}", lambda m: tri(*m.groups()), form)
    return form.replace("@@MAIL@@", MAIL).replace("@@GULL@@", GULL)

for page, (ten, tda, ttr, desc) in pages.items():
    links = "\n".join(
        f'        <a href="{p}.html" data-page="{p}.html"{" class=\"active\" aria-current=\"page\"" if p == page else ""}>{tri(en, da, tr)}</a>'
        for p, en, da, tr in nav)
    flinks = "\n".join(f'        <a href="{p}.html" data-page="{p}.html">{tri(en, da, tr)}</a>' for p, en, da, tr in nav[1:])
    body = (here / f"{page}.body.html").read_text()
    head, body = split(body.rstrip(), page)
    if page in ("privacy", "terms"): body = contents(body)
    if page == "support": body = contact() + body
    script = '\n  <script src="contact.js" defer></script>' if page == "support" else ""
    html = f'''<!DOCTYPE html>
<html lang="en" data-active-lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{ten}</title>
  <meta name="title-en" content="{ten}">
  <meta name="title-da" content="{tda}">
  <meta name="title-tr" content="{ttr}">
  <meta name="description" content="{desc}">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#8cc7e0">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#16233f">
  <link rel="icon" type="image/png" href="icon.png">
  <link rel="apple-touch-icon" href="icon.png">
  <link rel="stylesheet" href="styles.css">
  <script src="i18n.js"></script>{script}
</head>
<body class="{page}">
<header class="sky">
  <i class="stars" aria-hidden="true"></i>
  <div class="wrap header-inner">
    <a class="brand" href="index.html" data-page="index.html">
      <img class="brand-mark" src="icon.png" alt="" width="30" height="30">
      Lyt Dansk
    </a>
    <nav class="nav" aria-label="Pages">
{links}
    </nav>
    <div class="langs" role="group" aria-label="Language">
      <button type="button" class="lang-btn active" data-set-lang="en">EN</button>
      <button type="button" class="lang-btn" data-set-lang="da">DA</button>
      <button type="button" class="lang-btn" data-set-lang="tr">TR</button>
    </div>
  </div>
  <div class="wrap title">
{head}
  </div>
  {street()}
</header>
<main>
<div class="wrap">
{body}
</div>
</main>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>© 2026 Oktay Ibis · Lyt Dansk – Learn by Ear</div>
    <div class="footer-links">
{flinks}
        <a href="mailto:{MAIL}">{MAIL}</a>
    </div>
  </div>
</footer>
</body>
</html>
'''
    (out / f"{page}.html").write_text(html)
    print("wrote", page)
