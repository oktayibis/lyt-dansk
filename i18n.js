// Language switch for the Lyt Dansk web pages: ?lang=en|da|tr, then the last choice, then the browser language.
(function () {
  var SUPPORTED = ['en', 'da', 'tr'];
  var KEY = 'lytdansk_lang';

  function initialLang() {
    var q = (new URLSearchParams(window.location.search).get('lang') || '').toLowerCase().slice(0, 2);
    if (SUPPORTED.indexOf(q) !== -1) return q;
    try {
      var saved = localStorage.getItem(KEY);
      if (SUPPORTED.indexOf(saved) !== -1) return saved;
    } catch (e) {}
    var nav = (navigator.language || 'en').toLowerCase().slice(0, 2);
    if (nav === 'nb' || nav === 'no') nav = 'da';
    return SUPPORTED.indexOf(nav) !== -1 ? nav : 'en';
  }

  function apply(lang, remember) {
    var root = document.documentElement;
    root.setAttribute('data-active-lang', lang);
    root.setAttribute('lang', lang);
    if (remember) {
      try { localStorage.setItem(KEY, lang); } catch (e) {}
      try {
        var url = new URL(window.location.href);
        url.searchParams.set('lang', lang);
        window.history.replaceState({}, '', url.toString());
      } catch (e) {}
    }
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      var on = btn.getAttribute('data-set-lang') === lang;
      btn.classList.toggle('active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var title = document.querySelector('meta[name="title-' + lang + '"]');
    if (title) document.title = title.getAttribute('content');
    document.querySelectorAll('a[data-page]').forEach(function (link) {
      link.setAttribute('href', link.getAttribute('data-page') + '?lang=' + lang);
    });
  }

  var lang = initialLang();
  document.documentElement.setAttribute('data-active-lang', lang);
  document.documentElement.setAttribute('lang', lang);

  document.addEventListener('DOMContentLoaded', function () {
    apply(lang, false);
    document.querySelectorAll('.lang-btn').forEach(function (btn) {
      btn.addEventListener('click', function () { apply(btn.getAttribute('data-set-lang'), true); });
    });
  });
})();
