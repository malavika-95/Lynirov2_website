// Lyniro waitlist web app (Google Apps Script, bound to the "Lyniro Waitlist" sheet).
// Real signups go to Sheet1, with the same columns as before. Anything that looks like a bot goes to a
// "Rejected" tab with the reason, so nothing is lost and a real person caught by mistake can be moved back.
// Every request gets {"ok": true}, so bots can't tell they were filtered.
var MAIN_SHEET = 'Sheet1';
var REJECTED_SHEET = 'Rejected';
var CLIENT = 'lyniro-web-2';     // sent by the site's own forms
var MIN_MS_ON_PAGE = 2500;       // people take longer than 2.5 seconds to read and type
var DUPLICATE_MINUTES = 10;

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var data = {};
    try { data = JSON.parse((e && e.postData && e.postData.contents) || '{}') || {}; } catch (x) { data = {}; }
    var book = SpreadsheetApp.getActiveSpreadsheet();
    var main = book.getSheetByName(MAIN_SHEET);
    var reason = botReason(data, main);
    if (reason) {
      var rej = book.getSheetByName(REJECTED_SHEET) || book.insertSheet(REJECTED_SHEET);
      if (rej.getLastRow() === 0) rej.appendRow(['Timestamp', 'Email', 'Reason', 'Source Page', 'Referrer', 'User Agent', 'Ms On Page', 'Client']);
      rej.appendRow([new Date(), str(data.email), reason, str(data.source), str(data.referrer), str(data.userAgent), str(data.msOnPage), str(data.client)]);
    } else {
      main.appendRow([new Date(), str(data.email), str(data.currentTool), str(data.source), str(data.referrer), str(data.userAgent)]);
    }
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

// Returns why a signup looks like a bot, or '' for a real one. Checked in this order.
function botReason(d, main) {
  var email = str(d.email).trim().toLowerCase();
  if (str(d.website) !== '') return 'hidden_field_filled';
  if (d.client !== CLIENT) return 'not_from_site_form';
  if (!(Number(d.msOnPage) >= MIN_MS_ON_PAGE)) return 'too_fast';
  if (/^\s*"/.test(str(d.userAgent))) return 'fake_browser';
  if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/.test(email)) return 'invalid_email';
  var at = email.split('@');
  if ((at[1] === 'gmail.com' || at[1] === 'googlemail.com') && (at[0].match(/\./g) || []).length >= 4) return 'dotted_gmail';
  if (recentDuplicate(email, main)) return 'duplicate';
  return '';
}

function recentDuplicate(email, main) {
  var last = main.getLastRow();
  if (last < 2) return false;
  var n = Math.min(50, last - 1);
  var rows = main.getRange(last - n + 1, 1, n, 2).getValues();
  var since = Date.now() - DUPLICATE_MINUTES * 60000;
  for (var i = 0; i < rows.length; i++) {
    var t = rows[i][0] instanceof Date ? rows[i][0].getTime() : Date.parse(rows[i][0]);
    if (t >= since && str(rows[i][1]).trim().toLowerCase() === email) return true;
  }
  return false;
}

function str(v) { return v === undefined || v === null ? '' : String(v); }
function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

// Lets you check the deployment by opening its URL in a browser.
function doGet() {
  return ContentService.createTextOutput('Lyniro waitlist webhook is alive.').setMimeType(ContentService.MimeType.TEXT);
}
