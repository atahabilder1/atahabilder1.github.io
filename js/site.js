/* tahabilder.com: small enhancements shared by every page. Each part checks that its element exists. */
(function () {

  // Header: a rule appears once the page scrolls
  var head = document.querySelector('.site-head');
  if (head) {
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Hero: the highlighter marks the two faulty lines once, shortly after load (CSS skips the motion for reduced-motion users)
  var sheet = document.getElementById('sheet');
  if (sheet) setTimeout(function () { sheet.classList.add('marked'); }, 350);

  // Phone menu
  var toggle = document.querySelector('.nav-toggle'), nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open'); toggle.setAttribute('aria-expanded', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false'); toggle.focus(); }
    });
  }

  // Copy the email address
  document.querySelectorAll('.copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var text = b.getAttribute('data-copy');
      var label = b.querySelector('span') || b;
      var done = function () { label.textContent = 'Copied'; b.setAttribute('data-done', ''); setTimeout(function () { label.textContent = 'Copy'; b.removeAttribute('data-done'); }, 2000); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, function () { label.textContent = 'Select and copy'; });
      else {
        var addr = document.getElementById('addr'); if (!addr) return;
        var r = document.createRange(); r.selectNodeContents(addr);
        var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
        try { document.execCommand('copy'); done(); } catch (e) { label.textContent = 'Press Ctrl+C'; }
      }
    });
  });

  // Projects page: filter by keyword
  var q = document.getElementById('proj-q');
  if (q) {
    var items = Array.prototype.slice.call(document.querySelectorAll('#projects .plist > li'));
    var groups = Array.prototype.slice.call(document.querySelectorAll('#projects .pgroup'));
    var fStatus = document.querySelector('.finder-status'), clearBtn = document.querySelector('.clear-q'), none = document.querySelector('#projects .none');
    var idle = items.length + ' projects.';
    fStatus.textContent = idle;
    var norm = function (t) { return ' ' + t.toLowerCase().replace(/[^a-z0-9+#]+/g, ' ').trim() + ' '; };
    items.forEach(function (li) { li._hay = norm((li.getAttribute('data-tags') || '') + ' ' + li.textContent); });
    var apply = function () {
      var raw = q.value.trim(), terms = norm(raw).trim().split(' ').filter(Boolean), shown = 0;
      items.forEach(function (li) {
        var hit = terms.every(function (t) { return li._hay.indexOf(' ' + t) !== -1; });
        li.hidden = !hit; if (hit) shown++;
      });
      groups.forEach(function (g) { g.hidden = !g.querySelector('.plist > li:not([hidden])'); });
      none.hidden = shown !== 0;
      clearBtn.hidden = !raw;
      fStatus.textContent = raw ? (shown === 1 ? '1 project matches' : shown + ' projects match') + ' “' + raw + '”.' : idle;
      if (window.history.replaceState) {
        var u = new URL(window.location.href);
        if (raw) u.searchParams.set('q', raw); else u.searchParams.delete('q');
        window.history.replaceState(null, '', u);
      }
    };
    q.addEventListener('input', apply);
    q.form.addEventListener('submit', function (e) { e.preventDefault(); apply(); });
    clearBtn.addEventListener('click', function () { q.value = ''; apply(); q.focus(); });
    var initial = new URLSearchParams(window.location.search).get('q');
    if (initial) { q.value = initial; apply(); }
  }

  // Contact form: send without leaving the page
  var form = document.querySelector('.contact-form');
  if (form) {
    var status = form.querySelector('.form-status'), button = form.querySelector('button');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      button.disabled = true; button.textContent = 'Sending…';
      status.className = 'form-status'; status.textContent = '';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (d) {
          if (!d.success) throw new Error(d.message || 'The form service refused the message.');
          form.reset();
          status.className = 'form-status ok';
          status.textContent = 'Sent. Thanks, I\'ll get back to you by email.';
        })
        .catch(function (err) {
          status.className = 'form-status err';
          status.textContent = 'Not sent: ' + err.message + ' You can email tahabilderanik@gmail.com directly.';
        })
        .finally(function () { button.disabled = false; button.textContent = 'Send message'; });
    });
  }
})();
