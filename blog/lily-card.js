// Lily window for blog posts. After the reader has scrolled about one screen into the article, a window
// opens with the 90-second concept video and an optional early-access email field.
//   Desktop/laptop: a centred window over the dimmed article; closing it returns to the article.
//   Phones (720px and narrower): a panel over the bottom half of the screen, no dimming, so the top half of
//   the article stays visible. It is never a full-screen block on phones.
// Closing it (x, "Keep reading", Esc, or clicking outside on desktop) hides it for 24 hours. Joining hides it
// for good. Nothing video-related loads until it opens. Emails go to the same Google Apps Script list as the
// homepage form. Events go to the GTM dataLayer.
(function () {
  'use strict';
  var WEBHOOK = 'https://script.google.com/macros/s/AKfycbw5tsQ7ir5O4XWNamizgujKOHL7i120w1ewn-y4siOdrtYVkm98EJSWSEh_UW4ciQ/exec';
  var FALLBACK = 'hello@getlyniro.com';
  var HIDE_MS = 24 * 3600 * 1000, SCREENS = 0.9;
  var path = location.pathname;
  var dl = window.dataLayer = window.dataLayer || [];
  function push(ev, extra) { try { var o = { event: ev, video_location: path + '#card' }; for (var k in extra) o[k] = extra[k]; dl.push(o); } catch (e) {} }
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  // Existing site fix, for every reader: on phones, wide article tables scroll inside their own box instead of
  // making the whole page scroll sideways.
  var fix = document.createElement('style');
  fix.textContent = '@media (max-width:720px){.post-table{display:block;max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;}}';
  document.head.appendChild(fix);
  if (get('lyniro_joined')) return;
  var until = Number(get('lyniro_card_hidden_until') || 0);
  if (until && Date.now() < until) return;
  var phone = matchMedia('(max-width:720px)');

  var css = '' +
    '.lyw-back{position:fixed;inset:0;z-index:70;background:rgba(17,24,39,.55);opacity:0;transition:opacity .2s;}' +
    '.lyw-back.on{opacity:1;}' +
    '.lyw{position:fixed;z-index:71;left:50%;top:50%;width:min(560px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;transform:translate(-50%,-46%);opacity:0;transition:opacity .2s,transform .2s;' +
      'background:#fff;border-radius:18px;box-shadow:0 24px 64px rgba(17,24,39,.3);color:#111827;font-family:inherit;}' +
    '.lyw.on{opacity:1;transform:translate(-50%,-50%);}' +
    '.lyw-in{padding:22px 22px 18px;}' +
    '.lyw-x{position:absolute;top:10px;right:10px;width:40px;height:40px;border:0;background:transparent;font-size:26px;line-height:1;color:#6B7280;cursor:pointer;border-radius:10px;}' +
    '.lyw-x:hover,.lyw-x:focus-visible{background:#EEF2FF;color:#111827;}' +
    '.lyw-eyebrow{font-size:12.5px;font-weight:700;color:#2451FF;margin:0 44px 6px 0;}' +
    '.lyw-title{font-size:20px;font-weight:800;line-height:1.3;margin:0 44px 14px 0;}' +
    '.lyw-thumb{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:12px;background:#0B1020 center/cover no-repeat;cursor:pointer;overflow:hidden;}' +
    '.lyw-thumb span{position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:50%;background:rgba(36,81,255,.92);color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;}' +
    '.lyw video{display:block;width:100%;aspect-ratio:16/9;border-radius:12px;background:#0B1020;}' +
    '.lyw-note{font-size:12px;color:#6B7280;line-height:1.5;margin:10px 0 14px;}' +
    '.lyw form{display:flex;gap:8px;}' +
    '.lyw input{flex:1;min-width:0;height:46px;border:1px solid #D1D5DB;border-radius:10px;padding:0 12px;font:inherit;font-size:15px;}' +
    '.lyw .lyw-go{height:46px;border:0;border-radius:10px;background:#2451FF;color:#fff;font:inherit;font-size:15px;font-weight:700;padding:0 16px;cursor:pointer;white-space:nowrap;}' +
    '.lyw-small{font-size:12px;color:#6B7280;margin-top:8px;}' +
    '.lyw-small a{color:#6B7280;}' +
    '.lyw-later{display:block;margin:12px auto 0;border:0;background:transparent;font:inherit;font-size:14px;color:#4B5563;text-decoration:underline;cursor:pointer;padding:8px;}' +
    '.lyw-ok{font-size:15px;font-weight:600;color:#065F46;background:#ECFDF5;border-radius:10px;padding:12px 14px;}' +
    '.lyw-err{font-size:13px;color:#B91C1C;margin-top:8px;}' +
    '@media (max-width:720px){' +
      '.lyw-back{display:none;}' +
      '.lyw{left:0;right:0;top:auto;bottom:0;width:auto;max-height:52vh;border-radius:18px 18px 0 0;transform:translateY(24px);}' +
      '.lyw.on{transform:none;}' +
      '.lyw-in{padding:16px 16px 14px;}' +
      '.lyw-title{font-size:17px;margin-bottom:10px;}' +
    '}';
  var style = document.createElement('style'); style.textContent = css; document.head.appendChild(style);

  var back = document.createElement('div'); back.className = 'lyw-back';
  var box = document.createElement('div');
  box.className = 'lyw'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-labelledby', 'lyw-title');
  box.innerHTML =
    '<button type="button" class="lyw-x" aria-label="Close and keep reading">&times;</button>' +
    '<div class="lyw-in">' +
      '<p class="lyw-eyebrow">Concept preview &middot; 90 seconds &middot; No sign-up needed</p>' +
      '<p class="lyw-title" id="lyw-title">See how Lily is designed to handle the repetitive parts of onboarding</p>' +
      '<div class="lyw-media"><button type="button" class="lyw-thumb" aria-label="Play the 90-second concept video"><span aria-hidden="true">&#9654;</span></button></div>' +
      '<p class="lyw-note">Scripted, AI-generated simulation with a fictional customer. Lyniro is in development.</p>' +
      '<div class="lyw-join">' +
        '<form novalidate><label for="lyw-email" style="position:absolute;left:-9999px;">Work email (optional)</label>' +
        '<input id="lyw-email" type="email" name="email" autocomplete="email" placeholder="Work email (optional)">' +
        '<div aria-hidden="true" style="position:absolute;left:-10000px;top:auto;width:1px;height:1px;overflow:hidden;"><label for="lyw-website">Website</label><input type="text" id="lyw-website" name="website" tabindex="-1" autocomplete="off"></div>' +
        '<button type="submit" class="lyw-go">Get early access</button></form>' +
        '<p class="lyw-small">We\u2019ll email you when early access opens. No sales calls. <a href="/privacy/">Privacy</a></p>' +
        '<div class="lyw-err" role="alert" hidden></div>' +
      '</div>' +
      '<button type="button" class="lyw-later">Keep reading</button>' +
    '</div>';

  var shown = false, lastFocus = null;
  function show() {
    if (shown) return; shown = true;
    window.removeEventListener('scroll', onScroll);
    var modal = !phone.matches;
    box.setAttribute('aria-modal', modal ? 'true' : 'false');
    box.querySelector('.lyw-thumb').style.backgroundImage = 'url(/media/meet-lily-poster.jpg)';
    if (modal) document.body.appendChild(back);
    document.body.appendChild(box);
    if (!modal) fitPanel();
    lastFocus = document.activeElement;
    requestAnimationFrame(function () { back.classList.add('on'); box.classList.add('on'); if (modal) box.querySelector('.lyw-x').focus({ preventScroll: true }); });
    push('lily_card_shown', { card_style: modal ? 'window' : 'panel' });
  }
  // Phones: keep the panel exactly as wide as the visible screen, even if something on the page is wider.
  function fitPanel() {
    var vv = window.visualViewport; if (!vv || !box.isConnected || !phone.matches) return;
    box.style.width = vv.width + 'px'; box.style.left = vv.offsetLeft + 'px'; box.style.right = 'auto';
  }
  if (window.visualViewport) { visualViewport.addEventListener('resize', fitPanel); visualViewport.addEventListener('scroll', fitPanel); }
  // About one screen of reading, then the window.
  function onScroll() { if (scrollY >= innerHeight * SCREENS) show(); }
  window.addEventListener('scroll', onScroll, { passive: true });

  function close() {
    var v = box.querySelector('video'); if (v) v.pause();
    back.classList.remove('on'); box.classList.remove('on');
    setTimeout(function () { back.remove(); box.remove(); }, 220);
    if (lastFocus && lastFocus.focus && !phone.matches) { try { lastFocus.focus({ preventScroll: true }); } catch (e) {} }
  }
  function dismiss() {
    if (get('lyniro_joined')) { close(); return; }   // after joining, closing isn't a dismissal
    set('lyniro_card_hidden_until', String(Date.now() + HIDE_MS)); push('lily_card_dismiss'); close();
  }
  box.querySelector('.lyw-x').addEventListener('click', dismiss);
  box.querySelector('.lyw-later').addEventListener('click', dismiss);
  back.addEventListener('click', dismiss);
  document.addEventListener('keydown', function (e) {
    if (!box.isConnected) return;
    if (e.key === 'Escape') { dismiss(); return; }
    // Keep keyboard focus inside the desktop window while it's open.
    if (e.key === 'Tab' && !phone.matches) {
      var f = box.querySelectorAll('button,input,a[href],video');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  box.querySelector('.lyw-thumb').addEventListener('click', function () {
    push('lily_card_open');
    var v = document.createElement('video');
    v.controls = true; v.playsInline = true; v.preload = 'auto'; v.poster = '/media/meet-lily-poster.jpg';
    v.setAttribute('aria-label', 'Meet Lily, a simulated onboarding session: Lily sets up a 30-day onboarding plan, catches a conflict in the customer\u2019s documents and flags two items for their team');
    v.src = '/media/meet-lily.mp4';
    var started = false, half = false, done = false;
    v.addEventListener('play', function () { window.__lilyWatched = true; if (!started) { started = true; push('lily_video_play'); } });
    v.addEventListener('timeupdate', function () { if (!half && v.duration && v.currentTime / v.duration >= 0.5) { half = true; push('lily_video_50'); } });
    v.addEventListener('ended', function () { if (!done) { done = true; push('lily_video_complete'); } });
    this.replaceWith(v); v.focus({ preventScroll: true });
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  });

  // Optional email: the same list as the homepage form. Success is shown only when the list confirms it.
  var form = box.querySelector('form'), err = box.querySelector('.lyw-err');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var input = form.querySelector('input'), email = input.value.trim();
    err.hidden = true;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { err.textContent = 'Enter a valid email address.'; err.hidden = false; input.focus(); return; }
    var btn = form.querySelector('button'); btn.disabled = true; btn.textContent = 'Joining\u2026';
    var payload = { email: email, currentTool: '', source: path + '#lily-card', referrer: document.referrer || '', timestamp: new Date().toISOString(), userAgent: navigator.userAgent,
      website: (box.querySelector('#lyw-website') || {}).value || '', msOnPage: Math.round(performance.now()), client: 'lyniro-web-2' };
    fetch(WEBHOOK, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(payload), redirect: 'follow' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
      .then(function (t) {
        var d = null; try { d = JSON.parse(t); } catch (x) {}
        if (!d || d.ok !== true) throw new Error('not confirmed');
        set('lyniro_joined', '1');
        box.querySelector('.lyw-join').innerHTML = '<div class="lyw-ok" role="status">&#10003; You\u2019re on the list. We\u2019ll email you when early access opens.</div>';
        box.querySelector('.lyw-later').textContent = 'Back to the article';
        push('waitlist_signup_success', Object.assign({ signup_page: payload.source, watched_video: !!window.__lilyWatched }, window.lyniroResourceContext ? window.lyniroResourceContext() : {}));
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = 'Get early access';
        err.innerHTML = 'That didn\u2019t go through. Try again, or email <a href="mailto:' + FALLBACK + '">' + FALLBACK + '</a>.'; err.hidden = false;
        push('waitlist_signup_error', { signup_page: payload.source, watched_video: !!window.__lilyWatched });
      });
  });
})();
