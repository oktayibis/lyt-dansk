// The contact form on the support page: sends the message to General Contact, our own server, where the developer reads it.
(function () {
  var ENDPOINT = 'https://contact.okib.cloud/api/v1/projects/lyt-dansk/contact';
  // Names the project and can only send; it is not a secret.
  var PROJECT_KEY = 'pk_h0vXuzjbXN5at5r3rOk3_y1G';

  document.addEventListener('DOMContentLoaded', function () {
    var form = document.getElementById('contact-form');
    if (!form || !window.fetch || !window.crypto || !crypto.randomUUID) return;
    var failed = document.getElementById('contact-failed');
    var sent = document.getElementById('contact-sent');
    var byMail = document.getElementById('contact-by-mail');
    var address = byMail.getAttribute('href');
    var id = null;
    form.hidden = false;

    function check(field, ok) {
      document.getElementById(field.id + '-error').hidden = ok;
      field.setAttribute('aria-invalid', ok ? 'false' : 'true');
      return ok;
    }
    function emailOK() { return /^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]+$/.test(form.email.value.trim()); }
    function messageOK() { return form.message.value.trim() !== ''; }

    form.addEventListener('input', function (event) {
      // A changed message is a new one; the same one sent twice arrives once.
      id = null;
      if (event.target === form.email && emailOK()) check(form.email, true);
      if (event.target === form.message && messageOK()) check(form.message, true);
    });

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (form.classList.contains('sending')) return;
      var emailFine = check(form.email, emailOK());
      var messageFine = check(form.message, messageOK());
      if (!emailFine || !messageFine) { (emailFine ? form.message : form.email).focus(); return; }

      id = id || crypto.randomUUID();
      failed.hidden = true;
      form.classList.add('sending');
      var stop = new AbortController();
      var timer = setTimeout(function () { stop.abort(); }, 15000);
      fetch(ENDPOINT, {
        method: 'POST', headers: { 'content-type': 'application/json', 'x-project-key': PROJECT_KEY }, signal: stop.signal,
        body: JSON.stringify({
          id: id, category: form.topic.value, name: form.elements.name.value, email: form.email.value.trim(),
          message: form.message.value, website: form.website.value,
        }),
      }).then(function (response) {
        if (!response.ok) throw new Error(String(response.status));
        form.reset();
        id = null;
        form.hidden = true;
        sent.hidden = false;
        sent.focus();
      }).catch(function () {
        byMail.href = address + '?subject=Lyt%20Dansk&body=' + encodeURIComponent(form.message.value.slice(0, 1500));
        failed.hidden = false;
      }).finally(function () {
        clearTimeout(timer);
        form.classList.remove('sending');
      });
    });

    document.getElementById('contact-again').addEventListener('click', function () {
      sent.hidden = true;
      form.hidden = false;
      form.message.focus();
    });
  });
})();
