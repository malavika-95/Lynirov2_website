// First-party GTM dataLayer events, no network requests, no personal data.
// Attribution lasts 30 minutes in the same browser tab. Downloads record click intent, not a completed transfer.
(function () {
  'use strict';
  var key = 'lyniro_resource_context_v1';
  var validPages = ['/blog/customer-onboarding-checklist-saas/', '/blog/client-collaboration-tools-comparison/'];
  var validActions = ['download', 'product', 'early_access'];
  function read() {
    try {
      var state = JSON.parse(sessionStorage.getItem(key) || 'null');
      if (!state || validPages.indexOf(state.page) < 0 || validActions.indexOf(state.action) < 0 ||
          !Number.isFinite(state.at) || Date.now() - state.at < 0 || Date.now() - state.at > 30 * 60 * 1000 ||
          (state.format !== '' && state.format !== 'xlsx' && state.format !== 'csv')) return {};
      return { resource_page: state.page, resource_action: state.action, resource_format: state.format };
    } catch (_) { return {}; }
  }
  window.lyniroResourceContext = read;
  function push(event, fields) {
    try { (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: event }, fields)); } catch (_) {}
  }
  var page = location.pathname.replace(/\/?$/, '/');
  if (validPages.indexOf(page) < 0) return;
  document.addEventListener('click', function (e) {
    var link = e.target.closest && e.target.closest('a[data-resource-action]');
    if (!link || e.defaultPrevented) return;
    var action = link.dataset.resourceAction, format = link.dataset.resourceFormat || '';
    if (validActions.indexOf(action) < 0 || (action === 'download' && ['csv','xlsx'].indexOf(format) < 0)) return;
    var previous = read();
    var carried = action === 'download' ? format : (previous.resource_page === page ? previous.resource_format : '');
    try { sessionStorage.setItem(key, JSON.stringify({ page: page, action: action, format: carried, at: Date.now() })); } catch (_) {}
    var fields = { resource_page: page, resource_action: action, resource_format: carried || '', link_path: new URL(link.href, location.origin).pathname };
    push(action === 'download' ? 'lyniro_template_download' : action === 'product' ? 'lyniro_product_click' : 'lyniro_early_access_click', fields);
  });
})();
