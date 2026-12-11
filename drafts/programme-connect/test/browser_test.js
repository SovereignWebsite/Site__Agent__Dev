// End-to-end test of the connect page and lane client. node browser_test.js <built _site> (in a folder holding
// test_key.json from make_test_key.py and lane_tool.py). The lane host is intercepted; nothing leaves the machine.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const http = require('http');
const { execFileSync } = require('child_process');
const SITE = process.argv[2], KEY = fs.readFileSync('test_key.json', 'utf8'), K = JSON.parse(KEY);
const tool = (...a) => execFileSync('python3', ['-I', 'lane_tool.py', ...a]).toString();
const srv = http.createServer((q, r) => { let p = path.join(SITE, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html';
  if (q.url.startsWith('/keys/cl-8.programme-manager.json')) { r.writeHead(200, {'content-type': 'application/json'}); return r.end(KEY); }
  if (q.url.startsWith('/frame.html')) { r.writeHead(200, {'content-type': 'text/html'}); return r.end('<iframe src="/factory/dinis-cruz/cl-8/programme/connect/#v=1&lane=FRAMED&tok=T&enrol=E&exp=9999999999&pm=' + K.fingerprint + '&pms=' + K.signing_fingerprint + '"></iframe>'); }
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, {'content-type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.css') ? 'text/css' : 'text/html'}); r.end(d); }); }).listen(8765);
const out = {}; const check = (name, ok) => { out[name] = ok ? 'pass' : 'FAIL'; };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext(); const pg = await ctx.newPage();
  const posts = [], csp = [], errs = [];
  pg.on('console', m => { if (/Content Security Policy|Refused/.test(m.text())) csp.push(m.text()); if (m.type() === 'error') errs.push(m.text()); });
  pg.on('pageerror', e => errs.push(String(e)));
  await ctx.route('https://dev.send.sgraph.ai/**', async rt => { posts.push(rt.request().postDataJSON()); await rt.fulfill({ status: 200, contentType: 'application/json', headers: {'access-control-allow-origin': '*'}, body: '{}' }); });
  const C = 'http://localhost:8765/factory/dinis-cruz/cl-8/programme/connect/', B = 'http://localhost:8765/factory/dinis-cruz/cl-8/programme/';
  const conn = JSON.parse(tool('connect', '--lane', 'TESTLANE01', '--token', 'TOKEN123', '--key-file', 'test_key.json'));
  const frag = conn.url.split('#')[1], exp = Math.floor(Date.now() / 1000) + 600;
  const state = async () => (await pg.textContent('#connect-state')).trim();
  // framed: does nothing
  await pg.goto('http://localhost:8765/frame.html'); await pg.waitForTimeout(800);
  check('framed page does nothing', (await pg.frames()[1].textContent('#connect-state')).includes('Reading the connect code') && posts.length === 0);
  // wrong key fingerprint, wrong signing fingerprint, expired: refused, nothing sent
  await pg.goto(C + '#' + frag.replace(K.fingerprint, 'sha256:0000000000000000')); await pg.click('#connect-go'); await pg.waitForTimeout(800);
  check('wrong key refused', (await state()).includes('not sha256:0000000000000000') && posts.length === 0);
  await pg.goto(C + '#' + frag.replace(K.signing_fingerprint, 'sha256:1111111111111111')); await pg.click('#connect-go'); await pg.waitForTimeout(800);
  check('wrong signing key refused', (await state()).includes('signing key') && posts.length === 0);
  await pg.goto(C + '#' + frag.replace(/exp=\d+/, 'exp=1000')); await pg.waitForTimeout(500);
  check('expired refused, no Connect button', (await state()).includes('expired') && await pg.isHidden('#connect-go') && posts.length === 0);
  // good code: lane hint and device fingerprint shown before Connect
  await pg.goto(C + '#' + frag); await pg.waitForFunction(() => document.querySelector('#device-fp').textContent.startsWith('sha256:'));
  check('fragment cleared', !(await pg.evaluate(() => location.href)).includes('#'));
  check('lane and fingerprint shown before connect', (await state()).includes('TESTLA...') && posts.length === 0);
  const dev = (await pg.textContent('#device-fp')).trim();
  await pg.click('#connect-go'); await pg.waitForFunction(() => document.querySelector('#connect-state').textContent.includes('not yet confirmed'));
  check('enrol sent, state says not confirmed', posts.length === 1);
  check('private keys non-extractable', await pg.evaluate(() => new Promise(ok => { const r = indexedDB.open('pm-lane'); r.onsuccess = () => { const g = r.result.transaction('keys').objectStore('keys').get('device'); g.onsuccess = async () => { const k = g.result; try { await crypto.subtle.exportKey('pkcs8', k.sign.privateKey); ok(false); } catch (e) { ok(!k.sign.privateKey.extractable && !k.reply.privateKey.extractable); } }; }; })));
  // unconfirmed board: no actions, no chat
  await pg.goto(B); await pg.waitForTimeout(600);
  check('unconfirmed board keeps controls off', (await pg.locator('.actions:not([hidden])').count()) === 0 && await pg.isHidden('.chat') && (await pg.locator('.noconnect').first().textContent()).includes('not yet confirmed'));
  // a second connect code while enrolled: refused
  await pg.goto(C + '#' + frag.replace('TESTLANE01', 'OTHERLANE9')); await pg.waitForTimeout(600);
  check('replacing an enrolled lane refused', (await state()).includes('already enrolled') && await pg.isHidden('#connect-go') && posts.length === 1);
  // forged receipt refused; real receipt confirms
  await pg.goto(C + '#v=1&receipt=' + encodeURIComponent(Buffer.alloc(64, 7).toString('base64'))); await pg.waitForTimeout(600);
  check('forged receipt refused', (await state()).includes('not signed by the programme manager'));
  const rec = tool('receipt', '--lane', 'TESTLANE01', '--device', dev, '--sign-key', 'test_sign.pem').trim();
  await pg.goto(C + '#' + rec.split('#')[1]); await pg.waitForFunction(() => document.querySelector('#connect-state').textContent.includes('confirmed since'));
  check('signed receipt confirms', true);
  // confirmed board: send comment with markup, and chat
  await pg.goto(B); await pg.waitForTimeout(600);
  check('confirmed board shows controls', (await pg.locator('.actions:not([hidden])').count()) > 0 && !(await pg.isHidden('.chat')));
  await pg.locator('button.act[data-act="comment"]').first().click();
  await pg.locator('.reply textarea').first().fill('<img src=x onerror=alert(1)> looks fine'); await pg.locator('.reply button').first().click();
  await pg.waitForFunction(() => document.querySelector('.reply p').textContent === 'Sent.');
  await pg.fill('#chat-text', 'hello <b>there</b>'); await pg.click('#chat-send'); await pg.waitForFunction(() => document.querySelector('#chat-state').textContent === 'Sent.');
  check('markup shown as text', (await pg.locator('.chat .log img, .chat .log b').count()) === 0 && (await pg.locator('.chat .log li').count()) === 2);
  check('sent log not in storage', !(await pg.evaluate(() => localStorage.getItem('pm-lane'))).includes('hello'));
  // forget
  await pg.goto(C); await pg.click('#forget'); await pg.waitForTimeout(500);
  check('forget clears', (await pg.evaluate(() => localStorage.getItem('pm-lane'))) === null && (await pg.textContent('#device-fp')) === 'none');
  check('no CSP violations or errors', csp.length === 0 && errs.length === 0);
  fs.writeFileSync('posts.txt', posts.map(p => p.payload).join('\n') + '\n'); fs.writeFileSync('device.txt', dev);
  check('every post is {append_token, payload} with the token', posts.every(p => Object.keys(p).sort().join() === 'append_token,payload' && p.append_token === 'TOKEN123'));
  fs.writeFileSync('enrol_secret.txt', conn.enrol_secret);
  console.log(JSON.stringify(out, null, 1)); if (csp.length || errs.length) console.log(csp, errs);
  await b.close(); srv.close();
})();
