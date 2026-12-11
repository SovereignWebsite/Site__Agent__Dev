// lane.js: the programme board's feedback and chat lane client. DRAFT for cl-8.security (lane.md, condition 8).
// No libraries, no third-party code. Runs on the board (programme/) and the connect page (programme/connect/).
//
// What it does (lane.md and cl-8.security's conditions, Site__Agent__Security 2c1d557):
// - Connect: reads the QR's address fragment once, clears it with history.replaceState (5), refuses an
//   expired enrolment (2), checks cl-8.programme-manager's key fingerprint against the QR's before sealing (4).
// - Device keys: WebCrypto, private halves non-extractable, kept in IndexedDB only (5). One ECDSA P-256 key
//   signs; one RSA-OAEP key is for replies sealed to this device.
// - Sealing: sgit's hybrid v2 payload (RSA-OAEP-SHA256 wraps AES-256-GCM; ECDSA P-256 raw r||s signature over
//   the ciphertext; fields v, w, i, c, s, f), so the programme manager opens it with sgit as it is.
// - Writing: POST <lane host>/api/vault/append/write/<lane id> with {append_token, payload}; no cookies, no referrer.
// - Display: textContent only, never innerHTML (5). Forget: deletes IndexedDB and local storage (5).
(function () {
  'use strict';
  var LANE_HOST = 'https://dev.send.sgraph.ai';
  var PM_KEY = new URL('../../../../keys/cl-8.programme-manager.json', document.currentScript.src).href;
  var STORE = 'pm-lane';           // local storage: lane id, append token, expected key fingerprint
  var DB = 'pm-lane', OS = 'keys'; // IndexedDB: the device's key pairs
  var MAX_TEXT = 4000;             // characters per message; the server cap is unknown, so stay small
  var enc = new TextEncoder();

  // ---------- small helpers ----------
  function $(sel) { return document.querySelector(sel); }
  function b64(buf) { var s = '', a = new Uint8Array(buf); for (var i = 0; i < a.length; i++) s += String.fromCharCode(a[i]); return btoa(s); }
  function unb64(str) { var s = atob(str), a = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return a; }
  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
  function say(sel, text) { var el = $(sel); if (el) el.textContent = text; }
  function now() { return new Date().toISOString(); }
  function load() { try { return JSON.parse(localStorage.getItem(STORE) || 'null'); } catch (e) { return null; } }
  function save(v) { localStorage.setItem(STORE, JSON.stringify(v)); }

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

  // ---------- the programme manager's key, checked against the QR's fingerprint ----------
  async function pmKey(expected) {
    var r = await fetch(PM_KEY, { credentials: 'omit', cache: 'no-store' });
    if (!r.ok) throw new Error('The programme manager\'s key could not be read.');
    var j = await r.json(), spki = pemBody(j.bundle.encrypt), fp = await fingerprint(spki);
    if (fp !== expected) throw new Error('The programme manager\'s key is ' + fp + ', not ' + expected + ' as the QR says. Nothing was sent.');
    return crypto.subtle.importKey('spki', spki, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['encrypt']);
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

  async function send(type, item, text) {
    var conf = load(), keys = await getKeys();
    if (!conf || !keys || !conf.enrolled) throw new Error('This device is not connected.');
    text = String(text || '').trim();
    if (!text) throw new Error('Write something first.');
    if (text.length > MAX_TEXT) throw new Error('Too long: ' + MAX_TEXT + ' characters at most.');
    var pm = await pmKey(conf.pm);
    await write(conf, await seal(pm, keys, { type: type, item: item || null, text: text, at: now(), device: keys.signFp }));
    remember({ type: type, item: item, text: text, at: now() });
  }

  // What this device sent, kept on this device only, for the log on the page.
  function remember(m) {
    var conf = load(); if (!conf) return;
    conf.sent = (conf.sent || []).concat([m]).slice(-50); save(conf); showLog();
  }
  function showLog() {
    var log = $('.chat .log'), conf = load(); if (!log || !conf) return;
    log.replaceChildren();
    (conf.sent || []).forEach(function (m) {
      var li = document.createElement('li');
      li.textContent = m.at.slice(0, 16).replace('T', ' ') + 'Z, ' + m.type + (m.item ? ' on ' + m.item : '') + ': ' + m.text;
      log.appendChild(li);
    });
  }

  // ---------- connect page ----------
  function readFragment() {
    if (!location.hash || location.hash.length < 2) return null;
    var q = new URLSearchParams(location.hash.slice(1));
    history.replaceState(null, '', location.pathname + location.search); // the fragment leaves the address bar and history
    var v = { lane: q.get('lane'), tok: q.get('tok'), enrol: q.get('enrol'), exp: Number(q.get('exp')), pm: q.get('pm') };
    if (q.get('v') !== '1' || !v.lane || !v.tok || !v.enrol || !v.exp || !/^sha256:[0-9a-f]{16}$/.test(v.pm || '')) return { bad: true };
    return v;
  }

  async function connect(fresh) {
    if (Date.now() / 1000 > fresh.exp) throw new Error('This QR has expired. Ask the programme manager for a new one.');
    var pm = await pmKey(fresh.pm);                       // refuse before anything is made or sent
    var keys = (await getKeys()) || await makeKeys();
    var proof = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, keys.sign.privateKey,
      enc.encode('enrol:' + fresh.enrol + ':' + keys.signFp));
    var conf = { lane: fresh.lane, tok: fresh.tok, pm: fresh.pm, enrolled: false };
    await write(conf, await seal(pm, keys, {
      type: 'enrol', at: now(), enrol_secret: fresh.enrol, enrol_proof: b64(proof),
      device: { sign_fp: keys.signFp, sign_spki: keys.signSpki, reply_fp: keys.replyFp, reply_spki: keys.replySpki }
    }));
    conf.enrolled = now(); save(conf);                    // the enrolment secret is not kept
    return keys;
  }

  async function forget() {
    localStorage.removeItem(STORE);
    await new Promise(function (ok) { var r = indexedDB.deleteDatabase(DB); r.onsuccess = r.onerror = r.onblocked = function () { ok(); }; });
  }

  async function connectPage() {
    // A new code opened while this page is open changes only the fragment: read it afresh.
    window.addEventListener('hashchange', function () { if (location.hash.length > 1) location.reload(); });
    var fresh = readFragment(), keys = await getKeys(), conf = load();
    var go = $('#connect-go'), out = $('#forget');
    if (fresh && fresh.bad) say('#connect-state', 'This link is not a complete connect code. Nothing was stored.');
    else if (fresh) {
      say('#connect-state', 'Ready to connect. Expected programme manager key: ' + fresh.pm + '. The code expires at ' +
        new Date(fresh.exp * 1000).toISOString().slice(0, 16).replace('T', ' ') + 'Z.');
      go.hidden = false;
      go.addEventListener('click', async function () {
        go.disabled = true;
        try {
          var k = await connect(fresh);
          say('#connect-state', 'Sent. Read this device fingerprint to the programme manager in its session: nothing from this device is acted on until you confirm it there.');
          say('#device-fp', k.signFp); go.hidden = true;
        } catch (e) { say('#connect-state', e.message); go.disabled = false; }
      });
    } else if (conf && conf.enrolled && keys) {
      say('#connect-state', 'This device is connected (since ' + conf.enrolled.slice(0, 16).replace('T', ' ') + 'Z).');
      say('#device-fp', keys.signFp);
    } else say('#connect-state', 'This device is not connected. Scan the QR the programme manager shows you.');
    out.addEventListener('click', async function () {
      await forget(); say('#connect-state', 'Forgotten: this device\'s keys and lane details are deleted.'); say('#device-fp', 'none');
    });
  }

  // ---------- board ----------
  async function board() {
    var conf = load(), keys = await getKeys().catch(function () { return null; });
    if (!conf || !conf.enrolled || !keys) return;         // not connected: the page stays read-only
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
