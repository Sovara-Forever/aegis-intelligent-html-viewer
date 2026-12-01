/**
 * Carsignment Agency Ops Tracker: client-tab rules (v1, 11/30/2026, Alpha).
 * Install: Extensions > Apps Script > paste this file > Save > run setup() once > approve.
 * After that it runs on every edit and every morning at 6 AM ET, and from the menu "Alpha rules".
 * It never deletes rows or tabs. Every change it makes is written to the Run Log.
 */
const CFG = {
  template: 'Generations Ford',            // client tab every new tab is copied from
  lists: 'Lists', intake: 'Intake', actions: 'Actions', halsey: 'Halsey View', runlog: 'Run Log',
  clientFirstRow: 3, clientLastRow: 30,     // Lists!A3:G30 = clients
  skipClients: ['All clients'],
  tz: 'America/New_York'
};
const DONE_STATES = ['DONE', 'CANCELLED'];
const LIVE_STATES = ['VERIFIED LIVE', 'CANCELLED'];

function setup() {
  const ss = SpreadsheetApp.getActive();
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('onEditRules').forSpreadsheet(ss).onEdit().create();
  ScriptApp.newTrigger('runAllRules').timeBased().atHour(6).everyDays(1).inTimezone(CFG.tz).create();
  runAllRules();
}

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Alpha rules')
    .addItem('Run all rules now', 'runAllRules')
    .addItem('Check client tabs only', 'checkClientTabs')
    .addToUi();
}

function now_() { return Utilities.formatDate(new Date(), CFG.tz, 'M/d/yyyy h:mm a'); }

/** Time stamps when a status changes (Intake K, Actions H). */
function onEditRules(e) {
  if (!e || !e.range) return;
  const sh = e.range.getSheet(), name = sh.getName(), row = e.range.getRow(), col = e.range.getColumn();
  if (row < 2 || e.range.getNumRows() > 1) return;
  const v = String(e.range.getValue()).trim().toUpperCase();
  if (name === CFG.intake && col === 11) {               // K = Status
    if (DONE_STATES.includes(v) && !sh.getRange(row, 13).getValue()) sh.getRange(row, 13).setValue(now_());   // M = Done
    if (['ACKNOWLEDGED', 'IN PLAY'].includes(v) && !sh.getRange(row, 12).getValue()) sh.getRange(row, 12).setValue(now_()); // L
  }
  if (name === CFG.actions && col === 8) {               // H = Status
    if (v === 'PASTED' && !sh.getRange(row, 11).getValue()) sh.getRange(row, 11).setValue(now_());          // K = Pasted
    if (v === 'VERIFIED LIVE' && !sh.getRange(row, 12).getValue()) sh.getRange(row, 12).setValue(now_());   // L = Verified
  }
}

function clients_() {
  const sh = SpreadsheetApp.getActive().getSheetByName(CFG.lists);
  const n = CFG.clientLastRow - CFG.clientFirstRow + 1;
  return sh.getRange(CFG.clientFirstRow, 1, n, 7).getValues()
    .filter(r => r[0] && !CFG.skipClients.includes(r[0]))
    .map(r => ({ name: String(r[0]).trim(), business: r[1], oem: r[2], cms: r[3], site: r[4], place: r[5], note: String(r[6] || ''),
                 cancelled: /CANCELLED/i.test(String(r[6] || '')) }));
}

function runAllRules() {
  const log = [];
  closeCancelledClients_(log);
  closeCallHeld_(log);
  checkClientTabs(log);
  syncHalseyClients_(log);
  extendValidation_(log);
  writeLog_('Client-tab rules (Apps Script)', log);
}

/** Rule 1: a cancelled client (Lists G says CANCELLED) has no open Intake or Actions rows. */
function closeCancelledClients_(log) {
  const ss = SpreadsheetApp.getActive(), dead = clients_().filter(c => c.cancelled).map(c => c.name);
  if (!dead.length) return;
  const ik = ss.getSheetByName(CFG.intake), iv = ik.getDataRange().getValues();
  for (let r = 1; r < iv.length; r++) {
    if (dead.includes(iv[r][4]) && iv[r][10] && !DONE_STATES.includes(String(iv[r][10]).toUpperCase())) {
      ik.getRange(r + 1, 11).setValue('CANCELLED'); if (!iv[r][12]) ik.getRange(r + 1, 13).setValue(now_());
      log.push('Intake ' + iv[r][0] + ' -> CANCELLED (client cancelled)');
    }
  }
  const ac = ss.getSheetByName(CFG.actions), av = ac.getDataRange().getValues();
  for (let r = 1; r < av.length; r++) {
    if (dead.includes(av[r][1]) && av[r][7] && !LIVE_STATES.includes(String(av[r][7]).toUpperCase())) {
      ac.getRange(r + 1, 8).setValue('CANCELLED'); log.push('Actions ' + av[r][0] + ' -> CANCELLED (client cancelled)');
    }
  }
}

/** Rule 2: a request whose Notes (Q) say "call held" is DONE (meeting answered by a call). */
function closeCallHeld_(log) {
  const ik = SpreadsheetApp.getActive().getSheetByName(CFG.intake), iv = ik.getDataRange().getValues();
  for (let r = 1; r < iv.length; r++) {
    const st = String(iv[r][10]).toUpperCase(), notes = String(iv[r][15]) + ' ' + String(iv[r][16]);
    if (iv[r][0] && !DONE_STATES.includes(st) && /call held/i.test(notes)) {
      ik.getRange(r + 1, 11).setValue('DONE'); if (!iv[r][12]) ik.getRange(r + 1, 13).setValue(now_());
      log.push('Intake ' + iv[r][0] + ' -> DONE (call held)');
    }
  }
}

/** Rule 3: every active client has a tab copied from the template, with the right name, header and format.
 *  Cancelled clients' tabs are hidden (never deleted). */
function checkClientTabs(log) {
  log = log || [];
  const ss = SpreadsheetApp.getActive(), tpl = ss.getSheetByName(CFG.template);
  clients_().forEach(c => {
    let sh = ss.getSheetByName(c.name);
    if (c.cancelled) { if (sh && !sh.isSheetHidden()) { sh.hideSheet(); log.push('Hid tab ' + c.name + ' (cancelled)'); } return; }
    if (!sh) {
      sh = tpl.copyTo(ss).setName(c.name); ss.setActiveSheet(sh); ss.moveActiveSheet(tpl.getIndex() + 1);
      log.push('Created tab ' + c.name + ' from ' + CFG.template);
    }
    const meta = [c.oem, c.cms, c.site, c.place, c.business].filter(x => x && x !== 'Confirm').join('   |   ');
    if (sh.getRange('B1').getValue() !== c.name) { sh.getRange('B1').setValue(c.name); log.push('Fixed B1 on ' + c.name); }
    if (meta && sh.getRange('B2').getValue() !== meta) { sh.getRange('B2').setValue(meta); log.push('Updated header line on ' + c.name); }
    if (c.name !== CFG.template) tpl.getRange('A1:R7').copyTo(sh.getRange('A1:R7'), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
  });
  return log;
}

/** Rule 4: Halsey View "By client" lists every active client once (formulas copied from the first client row). */
function syncHalseyClients_(log) {
  const sh = SpreadsheetApp.getActive().getSheetByName(CFG.halsey);
  const colB = sh.getRange('B1:B80').getValues().map(r => String(r[0]));
  const head = colB.indexOf('Client') + 1, end = colB.indexOf('All clients') + 1;   // 1-based rows
  if (head < 1 || end <= head) { log.push('Halsey View: "By client" table not found, skipped'); return; }
  const want = clients_().filter(c => !c.cancelled).map(c => c.name);
  let have = end - head - 1;
  if (want.length > have) {
    sh.insertRowsBefore(end, want.length - have);
    const first = sh.getRange(head + 1, 2, 1, 7);
    first.copyTo(sh.getRange(head + 1, 2, want.length, 7));
    log.push('Halsey View: added ' + (want.length - have) + ' client row(s)');
  } else if (want.length < have) {
    sh.getRange(head + 1 + want.length, 2, have - want.length, 7).clearContent();
    log.push('Halsey View: cleared ' + (have - want.length) + ' extra row(s)');
  }
  sh.getRange(head + 1, 2, want.length, 1).setValues(want.map(n => [n]));
}

/** Rule 5: Actions dropdowns always cover the whole Lists columns. */
function extendValidation_(log) {
  const ss = SpreadsheetApp.getActive(), L = ss.getSheetByName(CFG.lists), A = ss.getSheetByName(CFG.actions);
  const last = col => { const v = L.getRange(col + '3:' + col + '40').getValues(); let n = 0; v.forEach((r, i) => { if (r[0] !== '') n = i + 3; }); return n; };
  const set = (col, listCol) => {
    const rule = SpreadsheetApp.newDataValidation().requireValueInRange(L.getRange('$' + listCol + '$3:$' + listCol + '$' + last(listCol)), true).setAllowInvalid(true).build();
    A.getRange(col + '2:' + col + A.getMaxRows()).setDataValidation(rule);
  };
  set('B', 'A'); set('D', 'P'); set('H', 'N');
  log.push('Actions dropdowns synced to Lists');
}

function writeLog_(process, log) {
  const sh = SpreadsheetApp.getActive().getSheetByName(CFG.runlog);
  sh.appendRow([now_(), process, log.length ? 'OK' : 'OK, nothing to change', log.length + ' change(s)', log.join(' | ').slice(0, 4000)]);
}
