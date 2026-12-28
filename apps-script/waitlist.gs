// Lyniro waitlist web app (Google Apps Script, bound to the "Lyniro Waitlist" sheet).
// Real signups go to Sheet1, with the same columns as before. Anything suspicious goes to a "Rejected" tab with
// the reason, so nothing is lost and a real person caught by mistake can be moved back.
//
// What the site is told:
//   - hidden trap field filled (only bots do this): {"ok": true}, quietly, so bots learn nothing.
//   - already on the list (same address within 10 minutes): {"ok": true}, and no second row. True: they're on it.
//   - anything else suspicious: {"ok": false}. The page then shows an error with hello@getlyniro.com, so a real
//     person is never told they joined when they didn't.
// The "client" marker the site sends is a weak signal only (anyone can copy it from the page source), so it is
// recorded but never trusted on its own. Pages still open from before this change don't send it and are accepted.
// Every value is written as plain text, so nothing a visitor types can run as a spreadsheet formula.
var MAIN_SHEET = 'Sheet1';
var REJECTED_SHEET = 'Rejected';
var MIN_MS_ON_PAGE = 2500;       // only checked when the page reports it (new pages do)
var DUPLICATE_MINUTES = 10;

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var data = {};
    try { data = JSON.parse((e && e.postData && e.postData.contents) || '{}') || {}; } catch (x) { data = {}; }
    if (typeof data !== 'object') data = {};
    var book = SpreadsheetApp.getActiveSpreadsheet();
    var main = book.getSheetByName(MAIN_SHEET);
    var check = review(data, main);
    if (check.reason) {
      var rej = book.getSheetByName(REJECTED_SHEET) || book.insertSheet(REJECTED_SHEET);
      if (rej.getLastRow() === 0) rej.appendRow(['Timestamp', 'Email', 'Reason', 'Source Page', 'Referrer', 'User Agent', 'Ms On Page', 'Client']);
      rej.appendRow([new Date(), text(data.email), check.reason, text(data.source), text(data.referrer), text(data.userAgent), text(data.msOnPage), text(data.client)]);
      return json(check.quiet ? { ok: true } : { ok: false, error: 'review' });
    }
    main.appendRow([new Date(), text(data.email), text(data.currentTool), text(data.source), text(data.referrer), text(data.userAgent)]);
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

// Decides where a signup goes. reason '' = the list; quiet = answer ok anyway.
function review(d, main) {
  var email = str(d.email).trim().toLowerCase();
  if (str(d.website) !== '') return { reason: 'hidden_field_filled', quiet: true };
  if (str(d.userAgent) === '' || /^\s*"/.test(str(d.userAgent))) return { reason: 'fake_browser' };   // real browsers never send this
  if (d.msOnPage !== undefined && !(Number(d.msOnPage) >= MIN_MS_ON_PAGE)) return { reason: 'too_fast' };
  if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(email)) return { reason: 'invalid_email' };
  if (recentDuplicate(email, main)) return { reason: 'duplicate', quiet: true };
  return { reason: '' };
}

// Gmail ignores dots and anything after "+" in the name, so those count as the same address here.
function sameAddress(email) {
  var at = email.lastIndexOf('@'); if (at < 1) return email;
  var name = email.slice(0, at), domain = email.slice(at + 1);
  if (domain === 'gmail.com' || domain === 'googlemail.com') { name = name.split('+')[0].replace(/\./g, ''); domain = 'gmail.com'; }
  return name + '@' + domain;
}

function recentDuplicate(email, main) {
  var last = main.getLastRow();
  if (last < 2) return false;
  var n = Math.min(50, last - 1);
  var rows = main.getRange(last - n + 1, 1, n, 2).getValues();
  var since = Date.now() - DUPLICATE_MINUTES * 60000, key = sameAddress(email);
  for (var i = 0; i < rows.length; i++) {
    var t = rows[i][0] instanceof Date ? rows[i][0].getTime() : Date.parse(rows[i][0]);
    var other = str(rows[i][1]).replace(/^'/, '').trim().toLowerCase();
    if (t >= since && sameAddress(other) === key) return true;
  }
  return false;
}

function str(v) { return v === undefined || v === null ? '' : String(v); }
// Plain text in the sheet: a leading apostrophe stops Sheets reading =, +, - or @ (and tabs or line breaks
// at the start) as a formula. The apostrophe itself isn't shown in the cell.
function text(v) { var s = str(v).slice(0, 1000); return /^[=+\-@\t\r\n]/.test(s) ? "'" + s : s; }
function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

// Lets you check the deployment by opening its URL in a browser.
function doGet() {
  return ContentService.createTextOutput('Lyniro waitlist webhook is alive.').setMimeType(ContentService.MimeType.TEXT);
}
