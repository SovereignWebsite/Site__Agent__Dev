// lane.js: the programme board's feedback and chat lane client. DRAFT for cl-8.security (lane.md, condition 8).
// No libraries, no third-party code. Runs on the board (programme/) and the connect page (programme/connect/).
//
// lane.md and cl-8.security's conditions (Site__Agent__Security 2c1d557; draft review 469192a):
// - Connect code (QR 1): read once from the address fragment, cleared with history.replaceState; refused when
//   expired, when its key fingerprints do not match the programme manager's key file, or when this device is
//   already enrolled on a lane (Forget first). The lane id's first characters and this device's fingerprint are
//   shown before Connect works.
// - States: none -> sent (enrolment sent, not yet confirmed; nothing else can be sent) -> confirmed (a receipt
//   signed by the programme manager's signing key, given after Dinis confirms the fingerprint in its session,
//   QR 2, has been verified here). Only a confirmed device can answer, decide, comment, ask or chat.
// - Device keys: WebCrypto, private halves non-extractable, in IndexedDB only. One ECDSA P-256 key signs; one
//   RSA-OAEP key is for replies sealed to this device.
// - Sealing: sgit's hybrid v2 payload (RSA-OAEP-SHA256 wraps AES-256-GCM; ECDSA P-256 raw r||s signature over the
//   ciphertext; fields v, w, i, c, s, f). Inside every message: a random id, 'to' (the programme manager's key
//   fingerprint) and 'at', so the reader can refuse replays (rules in the README).
// - Writing: POST <lane host>/api/vault/append/write/<lane id> with {append_token, payload}; no cookies, no referrer.
// - Display: textContent only. The sent log lives in memory only, never in storage. Not run inside a frame.
// - Forget: deletes IndexedDB and local storage.
(function () {
  'use strict';
  if (window.top !== window.self) return;                 // no frame-ancestors on Pages: do nothing when framed
  var LANE_HOST = 'https://dev.send.sgraph.ai';
  var PM_KEY = new URL('../../../../keys/cl-8.programme-manager.json', document.currentScript.src).href;
  var STORE = 'pm-lane';           // local storage: lane id, append token, expected fingerprints, state
  var DB = 'pm-lane', OS = 'keys'; // IndexedDB: the device's key pairs
  var MAX_TEXT = 4000;             // characters per message; the server cap is unknown, so stay small
  var FP = /^sha256:[0-9a-f]{16}$/;
  var enc = new TextEncoder();
  var sentLog = [];                // this page's sent messages, in memory only

  // ---------- small helpers ----------
  function $(sel) { return document.querySelector(sel); }
  function b64(buf) { var s = '', a = new Uint8Array(buf); for (var i = 0; i < a.length; i++) s += String.fromCharCode(a[i]); return btoa(s); }
  function unb64(str) { var s = atob(str), a = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return a; }
  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
  function say(sel, text) { var el = $(sel); if (el) el.textContent = text; }
  function now() { return new Date().toISOString(); }
  function minute(iso) { return iso.slice(0, 16).replace('T', ' ') + 'Z'; }
  function load() { try { return JSON.parse(localStorage.getItem(STORE) || 'null'); } catch (e) { return null; } }
  function save(v) { localStorage.setItem(STORE, JSON.stringify(v)); }
  function laneHint(id) { return String(id).slice(0, 6) + '...'; }
  function msgId() { return hex(crypto.getRandomValues(new Uint8Array(16))); }

  // sgit's fingerprint: sha256 over the SubjectPublicKeyInfo DER, first 16 hex characters.
  async function fingerprint(spki) { return 'sha256:' + hex(await crypto.subtle.digest('SHA-256', spki)).slice(0, 16); }
  function pemBody(pem) { return unb64(pem.replace(/-----[^-]+-----/g, '').replace(/\s+/g, '')); }

  // ---------- IndexedDB for the non-extractable keys ----------
  function db() {
    return new Promise(function (ok, no) {
      var r = indexedDB.open(DB, 1);
      r.onupgradeneeded = function () { r.result.createObjectStore(OS); };
      r.onsuccess = function () { ok(r.result); }; r.onerror = function () { no(r.error); };
    });
  }
  async function idb(mode, fn) {
    var d = await db();
    return new Promise(function (ok, no) {
      var t = d.transaction(OS, mode), req = fn(t.objectStore(OS));
      t.oncomplete = function () { d.close(); ok(req && req.result); }; t.onerror = function () { d.close(); no(t.error); };
    });
  }
  function getKeys() { return idb('readonly', function (s) { return s.get('device'); }); }
  function putKeys(v) { return idb('readwrite', function (s) { return s.put(v, 'device'); }); }

  async function makeKeys() {
    var sign = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign', 'verify']);
    var reply = await crypto.subtle.generateKey({ name: 'RSA-OAEP', modulusLength: 3072, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' },
      false, ['encrypt', 'decrypt']);
    var signSpki = await crypto.subtle.exportKey('spki', sign.publicKey);   // public halves only
    var replySpki = await crypto.subtle.exportKey('spki', reply.publicKey);
    var v = { sign: sign, reply: reply, signSpki: b64(signSpki), replySpki: b64(replySpki),
              signFp: await fingerprint(signSpki), replyFp: await fingerprint(replySpki), made: now() };
    await putKeys(v);
    return v;
  }

  // ---------- the programme manager's keys, checked against the QR's fingerprints ----------
  async function pmKeys(encFp, signFp) {
    var r = await fetch(PM_KEY, { credentials: 'omit', cache: 'no-store' });
    if (!r.ok) throw new Error('The programme manager\'s key could not be read.');
    var j = await r.json(), es = pemBody(j.bundle.encrypt), ss = pemBody(j.bundle.sign);
    var ef = await fingerprint(es), sf = await fingerprint(ss);
    if (ef !== encFp) throw new Error('The programme manager\'s key is ' + ef + ', not ' + encFp + ' as the QR says. Nothing was sent.');
    if (sf !== signFp) throw new Error('The programme manager\'s signing key is ' + sf + ', not ' + signFp + ' as the QR says. Nothing was sent.');
    return {
      enc: await crypto.subtle.importKey('spki', es, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['encrypt']),
      sign: await crypto.subtle.importKey('spki', ss, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify'])
    };
  }

  // ---------- sgit hybrid v2 ----------
  async function seal(recipient, keys, obj) {
    var raw = crypto.getRandomValues(new Uint8Array(32)), iv = crypto.getRandomValues(new Uint8Array(12));
    var aes = await crypto.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
    var c = await crypto.subtle.encrypt({ name: 'AES-GCM', iv: iv }, aes, enc.encode(JSON.stringify(obj)));
    var w = await crypto.subtle.encrypt({ name: 'RSA-OAEP' }, recipient, raw);
    raw.fill(0);
    var s = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, keys.sign.privateKey, c); // raw r||s, as sgit
    return btoa(JSON.stringify({ v: 2, w: b64(w), i: b64(iv), c: b64(c), s: b64(s), f: keys.signFp }));
  }

  async function write(conf, payload) {
    var r = await fetch(LANE_HOST + '/api/vault/append/write/' + encodeURIComponent(conf.lane), {
      method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', cache: 'no-store',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ append_token: conf.tok, payload: payload })
    });
    if (!r.ok) throw new Error('The lane answered ' + r.status + '. Nothing more was sent.');
  }

  // Every sealed message carries id, to and at, so the reader can refuse a replay (README: reader's rules).
  function envelope(conf, keys, fields) {
    var m = { id: msgId(), to: conf.pm, at: now(), device: keys.signFp };
    for (var k in fields) m[k] = fields[k];
    return m;
  }

  async function send(type, item, text) {
    var conf = load(), keys = await getKeys();
    if (!conf || !keys || conf.state !== 'confirmed') throw new Error('This device is not confirmed yet.');
    text = String(text || '').trim();
    if (!text) throw new Error('Write something first.');
    if (text.length > MAX_TEXT) throw new Error('Too long: ' + MAX_TEXT + ' characters at most.');
    var pm = await pmKeys(conf.pm, conf.pms);
    var m = envelope(conf, keys, { type: type, item: item || null, text: text });
    await write(conf, await seal(pm.enc, keys, m));
    sentLog.push(m); sentLog = sentLog.slice(-50); showLog();
  }

  function showLog() {
    var log = $('.chat .log'); if (!log) return;
    log.replaceChildren();
    sentLog.forEach(function (m) {
      var li = document.createElement('li');
      li.textContent = minute(m.at) + ', ' + m.type + (m.item ? ' on ' + m.item : '') + ': ' + m.text;
      log.appendChild(li);
    });
  }

  // ---------- connect page ----------
  // QR 1, connect:  #v=1&lane=<id>&tok=<append token>&enrol=<one-time secret>&exp=<unix s>&pm=<enc fp>&pms=<sign fp>
  // QR 2, receipt:  #v=1&receipt=<base64 raw r||s over "receipt:v1:<lane>:<device sign fp>">
  function readFragment() {
    if (!location.hash || location.hash.length < 2) return null;
    var q = new URLSearchParams(location.hash.slice(1));
    history.replaceState(null, '', location.pathname + location.search); // out of the address bar and history
    if (q.get('v') !== '1') return { bad: true };
    if (q.get('receipt')) return { receipt: q.get('receipt') };
    var v = { lane: q.get('lane'), tok: q.get('tok'), enrol: q.get('enrol'), exp: Number(q.get('exp')), pm: q.get('pm'), pms: q.get('pms') };
    if (!v.lane || !v.tok || !v.enrol || !v.exp || !FP.test(v.pm || '') || !FP.test(v.pms || '')) return { bad: true };
    return v;
  }

  async function connect(fresh, keys) {
    if (Date.now() / 1000 > fresh.exp) throw new Error('This QR has expired. Ask the programme manager for a new one.');
    var pm = await pmKeys(fresh.pm, fresh.pms);           // refuse before anything is sent
    var proof = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, keys.sign.privateKey,
      enc.encode('enrol:' + fresh.enrol + ':' + keys.signFp));
    var conf = { lane: fresh.lane, tok: fresh.tok, pm: fresh.pm, pms: fresh.pms, state: 'none' };
    await write(conf, await seal(pm.enc, keys, envelope(conf, keys, {
      type: 'enrol', enrol_secret: fresh.enrol, enrol_proof: b64(proof),
      device: keys.signFp, device_keys: { sign_fp: keys.signFp, sign_spki: keys.signSpki, reply_fp: keys.replyFp, reply_spki: keys.replySpki }
    })));
    conf.state = 'sent'; conf.sent_at = now(); save(conf); // the enrolment secret is not kept
  }

  async function confirm(receipt) {
    var conf = load(), keys = await getKeys();
    if (!conf || !keys || conf.state !== 'sent') throw new Error('There is no enrolment waiting for a receipt on this device.');
    var pm = await pmKeys(conf.pm, conf.pms), sig;
    try { sig = unb64(receipt); } catch (e) { throw new Error('This receipt is not readable. Nothing changed.'); }
    var ok = await crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, pm.sign, sig,
      enc.encode('receipt:v1:' + conf.lane + ':' + keys.signFp));
    if (!ok) throw new Error('This receipt is not signed by the programme manager for this device. Nothing changed.');
    conf.state = 'confirmed'; conf.confirmed_at = now(); save(conf);
  }

  async function forget() {
    localStorage.removeItem(STORE); sentLog = [];
    await new Promise(function (ok) { var r = indexedDB.deleteDatabase(DB); r.onsuccess = r.onerror = r.onblocked = function () { ok(); }; });
  }

  function status(conf) {
    if (!conf) return 'This device is not connected. Scan the connect QR the programme manager shows you.';
    if (conf.state === 'sent') return 'Enrolment sent ' + minute(conf.sent_at) + ', not yet confirmed. Read the device fingerprint to the programme manager in its session, then scan the receipt QR it shows you.';
    if (conf.state === 'confirmed') return 'Connected and confirmed since ' + minute(conf.confirmed_at) + ', lane ' + laneHint(conf.lane) + '.';
    return 'This device is not connected.';
  }

  async function connectPage() {
    window.addEventListener('hashchange', function () { if (location.hash.length > 1) location.reload(); });
    var fresh = readFragment(), conf = load(), keys = await getKeys(), go = $('#connect-go');
    if (keys) say('#device-fp', keys.signFp);
    if (fresh && fresh.bad) say('#connect-state', 'This link is not a complete code. Nothing was stored.');
    else if (fresh && fresh.receipt) {
      try { await confirm(fresh.receipt); say('#connect-state', status(load())); }
      catch (e) { say('#connect-state', e.message); }
    } else if (fresh && conf) {
      say('#connect-state', 'This device is already enrolled on lane ' + laneHint(conf.lane) + '. Use Forget this device first if you mean to connect it to another lane. Nothing was changed.');
    } else if (fresh) {
      if (Date.now() / 1000 > fresh.exp) { say('#connect-state', 'This QR has expired. Ask the programme manager for a new one.'); }
      else {
        keys = keys || await makeKeys();                    // so the fingerprint shows before Connect works
        say('#device-fp', keys.signFp);
        say('#connect-state', 'Ready to connect to lane ' + laneHint(fresh.lane) + ', programme manager key ' + fresh.pm +
          '. Check the lane and key match what the programme manager shows, then connect. The code expires at ' +
          minute(new Date(fresh.exp * 1000).toISOString()) + '.');
        go.hidden = false;
        go.addEventListener('click', async function () {
          go.disabled = true;
          try { await connect(fresh, keys); say('#connect-state', status(load())); go.hidden = true; }
          catch (e) { say('#connect-state', e.message); go.disabled = false; }
        });
      }
    } else say('#connect-state', status(conf));
    $('#forget').addEventListener('click', async function () {
      await forget(); go.hidden = true; say('#connect-state', 'Forgotten: this device\'s keys and lane details are deleted.'); say('#device-fp', 'none');
    });
  }

  // ---------- board ----------
  async function board() {
    var conf = load(), keys = await getKeys().catch(function () { return null; });
    if (!conf || !keys) return;                           // not connected: the page stays read-only
    if (conf.state !== 'confirmed') {                     // sent, not confirmed: say so, keep every control off
      document.querySelectorAll('.noconnect').forEach(function (el) { el.textContent = 'Enrolment sent, not yet confirmed: answering opens once the programme manager confirms this device.'; });
      return;
    }
    document.querySelectorAll('.actions').forEach(function (el) { el.hidden = false; });
    document.querySelectorAll('.noconnect').forEach(function (el) { el.hidden = true; });
    var chat = $('.chat'); if (chat) { chat.hidden = false; showLog(); }
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest('button.act'); if (!b) return;
      var card = b.closest('.item'), form = card.querySelector('.reply');
      if (!form) {
        form = document.createElement('div'); form.className = 'reply';
        var id = 'r-' + card.dataset.item, lab = document.createElement('label'), ta = document.createElement('textarea'),
          go = document.createElement('button'), st = document.createElement('p');
        lab.htmlFor = id; ta.id = id; ta.rows = 3; go.type = 'button'; go.textContent = 'Send'; st.className = 'muted'; st.setAttribute('aria-live', 'polite');
        form.append(lab, ta, go, st); card.appendChild(form);
        go.addEventListener('click', async function () {
          go.disabled = true;
          try { await send(form.dataset.act, card.dataset.item, ta.value); ta.value = ''; st.textContent = 'Sent.'; }
          catch (e) { st.textContent = e.message; }
          go.disabled = false;
        });
      }
      form.dataset.act = b.dataset.act;
      form.querySelector('label').textContent = b.textContent + ': your words';
      form.querySelector('textarea').focus();
    });
    var cs = $('#chat-send');
    if (cs) cs.addEventListener('click', async function () {
      var ta = $('#chat-text'); cs.disabled = true;
      try { await send('chat', null, ta.value); ta.value = ''; say('#chat-state', 'Sent.'); } catch (e) { say('#chat-state', e.message); }
      cs.disabled = false;
    });
  }

  if (!window.crypto || !crypto.subtle || !window.indexedDB) { say('#connect-state', 'This browser cannot keep keys safely; connect is not available here.'); return; }
  (document.getElementById('connect-go') ? connectPage() : board()).catch(function (e) { say('#connect-state', e.message); });
})();
