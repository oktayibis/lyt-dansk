# Wraps each body fragment in the shared header and footer and writes <out>/<page>.html (python3 src/build.py .).
import sys, pathlib
here = pathlib.Path(__file__).parent
out = pathlib.Path(sys.argv[1])
pages = {
  "index":   ("Lyt Dansk – Learn Danish by ear", "Lyt Dansk – Lær dansk med ørerne", "Lyt Dansk – Danca'yı kulaktan öğren",
              "Lyt Dansk teaches Danish by ear, from DU3 Module 1 towards Prøve i Dansk 3."),
  "support": ("Support – Lyt Dansk", "Hjælp – Lyt Dansk", "Destek – Lyt Dansk", "Help, frequently asked questions and contact for the Lyt Dansk app."),
  "privacy": ("Privacy policy – Lyt Dansk", "Privatlivspolitik – Lyt Dansk", "Gizlilik politikası – Lyt Dansk", "Lyt Dansk collects no personal data. What stays on your iPhone and what the app downloads."),
  "terms":   ("Terms of use – Lyt Dansk", "Vilkår – Lyt Dansk", "Kullanım koşulları – Lyt Dansk", "Terms of use for the Lyt Dansk app."),
}
nav = [("index", "Home", "Forside", "Ana sayfa"), ("support", "Support", "Hjælp", "Destek"),
       ("privacy", "Privacy", "Privatliv", "Gizlilik"), ("terms", "Terms", "Vilkår", "Koşullar")]
def tri(en, da, tr):
    return f'<span data-lang="en">{en}</span><span data-lang="da">{da}</span><span data-lang="tr">{tr}</span>'
for page, (ten, tda, ttr, desc) in pages.items():
    links = "\n".join(
        f'        <a href="{p}.html" data-page="{p}.html"{" class=\"active\" aria-current=\"page\"" if p == page else ""}>{tri(en, da, tr)}</a>'
        for p, en, da, tr in nav)
    flinks = "\n".join(f'        <a href="{p}.html" data-page="{p}.html">{tri(en, da, tr)}</a>' for p, en, da, tr in nav[1:])
    body = (here / f"{page}.body.html").read_text()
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
  <meta name="theme-color" content="#c60c30">
  <link rel="icon" type="image/png" href="icon.png">
  <link rel="apple-touch-icon" href="icon.png">
  <link rel="stylesheet" href="styles.css">
  <script src="i18n.js"></script>
</head>
<body>
<header class="site-header">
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
</header>
<main class="wrap">
{body.rstrip()}
</main>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>© 2026 Oktay Ibis · Lyt Dansk – Learn by Ear</div>
    <div class="footer-links">
{flinks}
        <a href="mailto:oktayibis@icloud.com">oktayibis@icloud.com</a>
    </div>
  </div>
</footer>
</body>
</html>
'''
    (out / f"{page}.html").write_text(html)
    print("wrote", page)
