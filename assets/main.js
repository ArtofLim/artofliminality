/* Art of Liminality — site behaviour */
(function () {
  'use strict';

  /* ---- mobile navigation ---- */
  var toggle = document.querySelector('.nav-toggle');
  var drawer = document.getElementById('mobile-nav');
  if (toggle && drawer) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      drawer.classList.toggle('is-open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
        drawer.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  /* ---- gentle reveal on scroll ---- */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(items, function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    Array.prototype.forEach.call(items, function (el, i) {
      el.style.transitionDelay = Math.min(i % 4, 3) * 90 + 'ms';
      io.observe(el);
    });
  }

  /* ---- inquiry form ----
     Works with Formspree/Basin style endpoints via fetch. If the endpoint is
     still the placeholder, falls back to opening the visitor's email client so
     no inquiry is ever silently lost. */
  var form = document.getElementById('inquiry-form');
  if (form) {
    var status = document.getElementById('form-status');
    var say = function (msg, ok) {
      if (!status) return;
      status.textContent = msg;
      status.style.color = ok ? 'var(--navy)' : '#8c4a3f';
    };

    form.addEventListener('submit', function (e) {
      var action = form.getAttribute('action') || '';
      var fallback = form.getAttribute('data-fallback-email');

      if (action.indexOf('YOUR_FORM_ID') !== -1 || action === '') {
        e.preventDefault();
        var get = function (n) { var f = form.elements[n]; return f ? f.value : ''; };
        var body = [
          'Name: ' + get('name'),
          'Email: ' + get('email'),
          'Phone: ' + get('phone'),
          'Interest: ' + get('interest'),
          'Preferred format: ' + get('format'),
          '',
          get('message')
        ].join('\n');
        window.location.href = 'mailto:' + fallback +
          '?subject=' + encodeURIComponent('Website inquiry — ' + get('name')) +
          '&body=' + encodeURIComponent(body);
        say('Opening your email app so nothing is lost. (Connect a form handler to send directly — see the README.)', true);
        return;
      }

      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      say('Sending…', true);

      fetch(action, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' }
      }).then(function (r) {
        if (r.ok) {
          form.reset();
          say('Thank you — your note has been received. You can expect a reply within two business days.', true);
        } else {
          say('Something went wrong sending your note. Please email ' + fallback + ' or call 719.751.6684.', false);
        }
      }).catch(function () {
        say('Something went wrong sending your note. Please email ' + fallback + ' or call 719.751.6684.', false);
      }).finally(function () {
        if (btn) { btn.disabled = false; btn.textContent = 'Send Inquiry'; }
      });
    });
  }
})();
