// Pacha Environmental Solutions — small site behaviours (no dependencies)
(function () {
  // Mobile navigation
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.nav-toggle');
  if (header && toggle) {
    toggle.addEventListener('click', function () {
      var open = header.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Insights "Ask to subscribe" reveals the sign-up form
  document.querySelectorAll('.subscribe-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.subscribe');
      box.classList.add('open');
      var first = box.querySelector('input');
      if (first) first.focus();
    });
  });

  // Forms post straight to Google Forms through a hidden iframe,
  // then show a confirmation in place.
  document.querySelectorAll('form[data-gform]').forEach(function (form) {
    var wrap = form.closest('[data-form-wrap]') || form.parentNode;
    var status = wrap.querySelector('.form-status');
    var frameName = 'gf-' + Math.random().toString(36).slice(2);
    var frame = document.createElement('iframe');
    frame.name = frameName;
    frame.title = 'Form submission';
    frame.hidden = true;
    document.body.appendChild(frame);
    form.target = frameName;

    var submitted = false;
    frame.addEventListener('load', function () {
      if (!submitted) return;
      submitted = false;
      wrap.classList.add('form-done');
      if (status) {
        status.className = 'form-status ok';
        status.textContent = form.getAttribute('data-success') || 'Thank you — your message has been sent.';
        status.setAttribute('tabindex', '-1');
        status.focus();
      }
    });

    form.addEventListener('submit', function (e) {
      if (!form.checkValidity()) {
        e.preventDefault();
        form.reportValidity();
        return;
      }
      submitted = true;
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      if (status) { status.className = 'form-status'; status.textContent = ''; }
    });
  });
})();
