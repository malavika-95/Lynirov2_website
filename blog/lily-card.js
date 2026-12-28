// Lily card for blog posts: a small, closable card offering the 90-second concept video and an optional
// early-access email field. Never covers the article: a slim corner bar that opens only when clicked, or the
// full card on screens wide enough (1520px+) for it to sit beside the article. Appears after the reader has scrolled a third of the page or spent 25 seconds.
// Closing it hides it for 14 days; joining hides it for good. Nothing loads (poster, video) until it's opened.
// Emails go to the same Google Apps Script list as the homepage form. Events go to the GTM dataLayer.
(function () {
  'use strict';
  var WEBHOOK = 'https://script.google.com/macros/s/AKfycbw5tsQ7ir5O4XWNamizgujKOHL7i120w1ewn-y4siOdrtYVkm98EJSWSEh_UW4ciQ/exec';
  var FALLBACK = 'hello@getlyniro.com';
  var HIDE_DAYS = 14, SCROLL_SHARE = 0.33, DELAY_MS = 25000;
  var path = location.pathname;
  var dl = window.dataLayer = window.dataLayer || [];
  function push(ev, extra) { try { var o = { event: ev, video_location: path + '#card' }; for (var k in extra) o[k] = extra[k]; dl.push(o); } catch (e) {} }
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  if (get('lyniro_joined')) return;
  var until = Number(get('lyniro_card_hidden_until') || 0);
  if (until && Date.now() < until) return;
  var inline = document.querySelector('.lily-embed-video'); // pages that already show the video in the article

  var css = '' +
    '.lcard{position:fixed;z-index:60;right:20px;bottom:20px;width:340px;max-width:calc(100vw - 32px);background:#fff;border:1px solid #C7D2FE;border-radius:16px;box-shadow:0 12px 40px rgba(17,24,39,.18);font-family:inherit;color:#111827;transform:translateY(12px);opacity:0;transition:opacity .25s,transform .25s;}' +
    '.lcard.on{opacity:1;transform:none;}' +
    '.lcard-x{position:absolute;top:8px;right:8px;width:36px;height:36px;border:0;background:transparent;font-size:22px;line-height:1;color:#6B7280;cursor:pointer;border-radius:8px;}' +
    '.lcard-x:hover,.lcard-x:focus-visible{background:#EEF2FF;color:#111827;}' +
    '.lcard-in{padding:16px 16px 14px;}' +
    '.lcard-eyebrow{font-size:12px;font-weight:700;color:#2451FF;margin:0 36px 6px 0;}' +
    '.lcard-title{font-size:16px;font-weight:700;line-height:1.35;margin:0 36px 10px 0;}' +
    '.lcard-thumb{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:10px;background:#0B1020 center/cover no-repeat;cursor:pointer;overflow:hidden;}' +
    '.lcard-thumb span{position:absolute;inset:0;margin:auto;width:52px;height:52px;border-radius:50%;background:rgba(36,81,255,.92);color:#fff;font-size:20px;display:flex;align-items:center;justify-content:center;}' +
    '.lcard video{display:block;width:100%;aspect-ratio:16/9;border-radius:10px;background:#0B1020;}' +
    '.lcard-note{font-size:11.5px;color:#6B7280;line-height:1.5;margin:8px 0 12px;}' +
    '.lcard form{display:flex;gap:8px;}' +
    '.lcard input{flex:1;min-width:0;height:44px;border:1px solid #D1D5DB;border-radius:10px;padding:0 12px;font:inherit;font-size:14px;}' +
    '.lcard button.lcard-go{height:44px;border:0;border-radius:10px;background:#2451FF;color:#fff;font:inherit;font-size:14px;font-weight:700;padding:0 14px;cursor:pointer;white-space:nowrap;}' +
    '.lcard-small{font-size:11.5px;color:#6B7280;margin-top:8px;}' +
    '.lcard-small a{color:#6B7280;}' +
    '.lcard-ok{font-size:14px;font-weight:600;color:#065F46;background:#ECFDF5;border-radius:10px;padding:10px 12px;}' +
    '.lcard-err{font-size:13px;color:#B91C1C;margin-top:8px;}' +
    '.lcard-bar{display:none;}' +
    // Collapsed bar until opened, except on screens wide enough for the full card to sit in the margin.
    '.lcard:not(.open) .lcard-in{display:none;}' +
    '.lcard:not(.open){width:300px;}' +
    '.lcard:not(.open) .lcard-bar{display:flex;align-items:center;gap:10px;padding:10px 52px 10px 12px;min-height:44px;}' +
    '.lcard-bar button{flex:1;display:flex;align-items:center;gap:10px;border:0;background:transparent;font:inherit;font-size:14px;font-weight:700;color:#111827;text-align:left;cursor:pointer;padding:4px 0;}' +
    '.lcard-bar b{flex:none;width:32px;height:32px;border-radius:50%;background:#2451FF;color:#fff;display:flex;align-items:center;justify-content:center;font-size:13px;}' +
    '.lcard.open{max-height:calc(100vh - 40px);overflow:auto;}' +
    '.lcard-min{position:absolute;top:8px;right:46px;width:36px;height:36px;border:0;background:transparent;font-size:20px;line-height:1;color:#6B7280;cursor:pointer;border-radius:8px;}' +
    '.lcard-min:hover,.lcard-min:focus-visible{background:#EEF2FF;color:#111827;}' +
    '.lcard:not(.open) .lcard-min{display:none;}' +
    '.lcard.open .lcard-eyebrow,.lcard.open .lcard-title{margin-right:80px;}' +
    '@media (max-width:720px){' +
      '.lcard:not(.open){left:auto;right:12px;bottom:12px;width:auto;max-width:calc(100vw - 24px);}' +
      '.lcard:not(.open) .lcard-bar{padding:6px 44px 6px 8px;min-height:44px;}' +
      '.lcard:not(.open) .lcard-bar span{font-size:13px;}' +
      '.lcard:not(.open) .lcard-x{top:4px;right:4px;}' +
      '.lcard.open{left:12px;right:12px;bottom:12px;width:auto;max-width:none;max-height:80vh;}' +
    '}';
  var style = document.createElement('style'); style.textContent = css; document.head.appendChild(style);

  var card = document.createElement('aside');
  card.className = 'lcard'; card.setAttribute('aria-label', 'Meet Lily, Lyniro\u2019s AI onboarding specialist'); card.hidden = true;
  card.innerHTML =
    '<button type="button" class="lcard-x" aria-label="Close">&times;</button>' +
    '<button type="button" class="lcard-min" aria-label="Minimise">&minus;</button>' +
    '<div class="lcard-bar"><button type="button" class="lcard-expand"><b aria-hidden="true">&#9654;</b><span>Meet Lily &middot; 90s preview</span></button></div>' +
    '<div class="lcard-in">' +
      '<p class="lcard-eyebrow">Concept preview &middot; 90 seconds</p>' +
      '<p class="lcard-title">See how Lily is designed to handle the repetitive parts of onboarding</p>' +
      '<div class="lcard-media"><button type="button" class="lcard-thumb" aria-label="Play the 90-second concept video"><span aria-hidden="true">&#9654;</span></button></div>' +
      '<p class="lcard-note">Scripted, AI-generated simulation with a fictional customer. Lyniro is in development.</p>' +
      '<div class="lcard-join">' +
        '<form novalidate><label class="sr" for="lcard-email" style="position:absolute;left:-9999px;">Work email (optional)</label>' +
        '<input id="lcard-email" type="email" name="email" autocomplete="email" placeholder="Work email (optional)">' +
        '<button type="submit" class="lcard-go">Get early access</button></form>' +
        '<p class="lcard-small">We\u2019ll email you when early access opens. No sales calls. <a href="/privacy/">Privacy</a></p>' +
        '<div class="lcard-err" role="alert" hidden></div>' +
      '</div>' +
    '</div>';

  var shown = false;
  function show() {
    if (shown) return; shown = true;
    document.body.appendChild(card); card.hidden = false;
    requestAnimationFrame(function () { card.classList.add('on'); });
    push('lily_card_shown');
    window.removeEventListener('scroll', onScroll);
  }
  function onScroll() {
    var h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0 && scrollY / h >= SCROLL_SHARE) show();
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  setTimeout(show, DELAY_MS);

  function close(reason) {
    card.classList.remove('on');
    var v = card.querySelector('video'); if (v) v.pause();
    setTimeout(function () { card.remove(); }, 250);
    if (reason === 'dismiss') { set('lyniro_card_hidden_until', String(Date.now() + HIDE_DAYS * 86400000)); push('lily_card_dismiss'); }
  }
  card.querySelector('.lcard-x').addEventListener('click', function () { close('dismiss'); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && shown && card.isConnected) close('dismiss'); });
  card.querySelector('.lcard-min').addEventListener('click', function () {
    card.classList.remove('open'); var v = card.querySelector('video'); if (v) v.pause(); push('lily_card_minimise');
  });
  card.querySelector('.lcard-expand').addEventListener('click', function () {
    card.classList.add('open'); if (!card.dataset.opened) { card.dataset.opened = '1'; push('lily_card_open'); }
    var t = card.querySelector('.lcard-thumb'); if (t) t.style.backgroundImage = 'url(/media/meet-lily-poster.jpg)';
  });
  // Wide screens show the card open (it fits beside the article); the poster loads only once the card is on screen.
  if (matchMedia('(min-width:1520px)').matches) { card.classList.add('open'); card.querySelector('.lcard-thumb').style.backgroundImage = 'url(/media/meet-lily-poster.jpg)'; }

  // Play: in the card, or jump to the video already in the article.
  card.querySelector('.lcard-thumb').addEventListener('click', function () {
    if (!card.dataset.opened) { card.dataset.opened = '1'; push('lily_card_open'); }
    if (inline) {
      close('used');
      if (!inline.dataset.loaded) {   // the in-article video loads lazily; load it now if the reader hasn't reached it
        inline.dataset.loaded = '1'; inline.poster = inline.dataset.poster;
        var src = inline.querySelector('source'); if (src && !src.src) src.src = src.dataset.src;
        inline.load();
      }
      inline.scrollIntoView({ behavior: 'smooth', block: 'center' });
      var ip = inline.play(); if (ip && ip.catch) ip.catch(function () {});
      return;
    }
    var v = document.createElement('video');
    v.controls = true; v.playsInline = true; v.preload = 'auto'; v.poster = '/media/meet-lily-poster.jpg';
    v.setAttribute('aria-label', 'Meet Lily, a simulated onboarding session: Lily sets up a 30-day onboarding plan, catches a conflict in the customer\u2019s documents and flags two items for their team');
    v.src = '/media/meet-lily.mp4';
    var started = false, half = false, done = false;
    v.addEventListener('play', function () { window.__lilyWatched = true; if (!started) { started = true; push('lily_video_play'); } });
    v.addEventListener('timeupdate', function () { if (!half && v.duration && v.currentTime / v.duration >= 0.5) { half = true; push('lily_video_50'); } });
    v.addEventListener('ended', function () { if (!done) { done = true; push('lily_video_complete'); } });
    this.replaceWith(v);
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  });

  // Optional email: the same list as the homepage form. Success is shown only when the list confirms it.
  var form = card.querySelector('form'), err = card.querySelector('.lcard-err');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var input = form.querySelector('input'), email = input.value.trim();
    err.hidden = true;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { err.textContent = 'Enter a valid email address.'; err.hidden = false; input.focus(); return; }
    var btn = form.querySelector('button'); btn.disabled = true; btn.textContent = 'Joining\u2026';
    var payload = { email: email, currentTool: '', source: path + '#lily-card', referrer: document.referrer || '', timestamp: new Date().toISOString(), userAgent: navigator.userAgent };
    fetch(WEBHOOK, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(payload), redirect: 'follow' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
      .then(function (t) {
        var d = null; try { d = JSON.parse(t); } catch (x) {}
        if (!d || d.ok !== true) throw new Error('not confirmed');
        set('lyniro_joined', '1');
        card.querySelector('.lcard-join').innerHTML = '<div class="lcard-ok" role="status">&#10003; You\u2019re on the list. We\u2019ll email you when early access opens.</div>';
        push('waitlist_signup_success', { signup_page: payload.source, watched_video: !!window.__lilyWatched });
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = 'Get early access';
        err.innerHTML = 'That didn\u2019t go through. Try again, or email <a href="mailto:' + FALLBACK + '">' + FALLBACK + '</a>.'; err.hidden = false;
        push('waitlist_signup_error', { signup_page: payload.source, watched_video: !!window.__lilyWatched });
      });
  });
})();
