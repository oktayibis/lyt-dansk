# Lyt Dansk – Learn by Ear

Public home of the iOS app **Lyt Dansk**: its web pages, its remote switches and its open data. The app's source is
kept elsewhere.

- Website: <https://oktayibis.github.io/lyt-dansk/> · [Support](https://oktayibis.github.io/lyt-dansk/support.html) ·
  [Privacy](https://oktayibis.github.io/lyt-dansk/privacy.html) · [Terms](https://oktayibis.github.io/lyt-dansk/terms.html)
- Report a mistake in a word or sentence: [open an issue](https://github.com/oktayibis/lyt-dansk/issues/new).

## What is here

| Path | What |
| --- | --- |
| `*.html`, `styles.css`, `i18n.js`, `contact.js`, `icon.png` | The web pages in English, Danish and Turkish, served by GitHub Pages from `main`. Built from `src/` with `python3 src/build.py .`; edit `src/*.body.html` and `src/contact.html`, not the HTML. The contact form sends to the developer's own server (`contact.okib.cloud`), which keeps the message until it is dealt with. |
| `switches.json` | What the app shows: module states (`off`, `preview`, `on`), feature switches and the minimum app version. Apps fetch it from `raw.githubusercontent.com` at launch and at most every 10 minutes. The `check` workflow validates it. |
| `data/dictionary.json` | The app's Danish–English dictionary, from Wiktionary, under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). |
| `data/extra_words.json` | 47 everyday words Wiktionary lacks, CC BY-SA 4.0. |
| `ATTRIBUTION.md`, `LICENSE` | Credits and licences. The app's own texts are MIT. |

Changing a switch reaches installed apps within minutes (GitHub caches the file for about five minutes). Keep
Module 1 `on`.
