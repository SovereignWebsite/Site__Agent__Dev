const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const SITE = process.argv[2], FP = fs.readFileSync('fp.txt','utf8').trim(), KEY = fs.readFileSync('test_key.json','utf8');
const http = require('http');
const srv = http.createServer((q, r) => { let p = path.join(SITE, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html';
  if (q.url.startsWith('/keys/cl-8.programme-manager.json')) { r.writeHead(200,{'content-type':'application/json'}); return r.end(KEY); }
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, {'content-type': p.endsWith('.js')?'text/javascript':p.endsWith('.css')?'text/css':p.endsWith('.json')?'application/json':'text/html'}); r.end(d); }); }).listen(8765);
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext(); const pg = await ctx.newPage();
  const posts = [], csp = [], errs = [];
  pg.on('console', m => { if (/Content Security Policy|Refused/.test(m.text())) csp.push(m.text()); if (m.type()==='error') errs.push(m.text()); });
  pg.on('pageerror', e => errs.push(String(e)));
  await ctx.route('https://dev.send.sgraph.ai/**', async rt => { const q = rt.request(); posts.push({ url: q.url(), body: q.postDataJSON(), headers: q.headers() }); await rt.fulfill({ status: 200, contentType:'application/json', headers: {'access-control-allow-origin':'*'}, body: '{}' }); });
  const C = 'http://localhost:8765/factory/dinis-cruz/cl-8/programme/connect/';
  const exp = Math.floor(Date.now()/1000) + 600;
  const out = {};
  // 1. wrong fingerprint refused, nothing sent
  await pg.goto(C + `#v=1&lane=TESTLANE&tok=TOKEN123&enrol=SECRET1&exp=${exp}&pm=sha256:0000000000000000`);
  out.fragment_cleared = !(await pg.evaluate(() => location.href)).includes('#');
  await pg.click('#connect-go'); await pg.waitForTimeout(800);
  out.wrong_fp_msg = await pg.textContent('#connect-state'); out.posts_after_wrong = posts.length;
  // 2. expired refused
  await pg.goto(C + `#v=1&lane=TESTLANE&tok=TOKEN123&enrol=SECRET1&exp=1000&pm=${FP}`);
  await pg.click('#connect-go'); await pg.waitForTimeout(500);
  out.expired_msg = await pg.textContent('#connect-state'); out.posts_after_expired = posts.length;
  // 3. good enrol
  await pg.goto(C + `#v=1&lane=TESTLANE&tok=TOKEN123&enrol=SECRET1&exp=${exp}&pm=${FP}`);
  await pg.click('#connect-go'); await pg.waitForFunction(() => document.querySelector('#device-fp').textContent.startsWith('sha256:'), null, {timeout: 20000});
  out.device_fp = await pg.textContent('#device-fp'); out.state = await pg.textContent('#connect-state');
  out.history_has_fragment = await pg.evaluate(() => location.hash);
  out.stored = await pg.evaluate(() => localStorage.getItem('pm-lane'));
  out.extractable = await pg.evaluate(() => new Promise(ok => { const r = indexedDB.open('pm-lane'); r.onsuccess = () => { const g = r.result.transaction('keys').objectStore('keys').get('device'); g.onsuccess = async () => { const k = g.result; let x; try { await crypto.subtle.exportKey('pkcs8', k.sign.privateKey); x = 'EXPORTED'; } catch (e) { x = 'refused: ' + e.name; } ok({ sign: k.sign.privateKey.extractable, reply: k.reply.privateKey.extractable, export: x }); }; }; }));
  // 4. board: actions and chat visible, send a comment with markup in it
  await pg.goto('http://localhost:8765/factory/dinis-cruz/cl-8/programme/');
  out.actions_visible = await pg.locator('.actions:not([hidden])').count();
  await pg.locator('button.act[data-act="comment"]').first().click();
  await pg.locator('.reply textarea').first().fill('<img src=x onerror=alert(1)> looks fine');
  await pg.locator('.reply button').first().click(); await pg.waitForTimeout(1500);
  out.reply_status = await pg.locator('.reply p').first().textContent();
  await pg.fill('#chat-text', 'hello <b>there</b>'); await pg.click('#chat-send'); await pg.waitForTimeout(1500);
  out.chat_log_html = await pg.innerHTML('.chat .log');
  out.img_injected = await pg.locator('.chat .log img, .chat .log b').count();
  // 5. forget
  await pg.goto(C); await pg.click('#forget'); await pg.waitForTimeout(500);
  out.after_forget = await pg.evaluate(() => [localStorage.getItem('pm-lane'), document.querySelector('#device-fp').textContent]);
  // 6. not connected board: read-only
  await pg.goto('http://localhost:8765/factory/dinis-cruz/cl-8/programme/');
  out.actions_visible_after_forget = await pg.locator('.actions:not([hidden])').count();
  out.posts = posts.length; out.csp = csp; out.errs = errs;
  fs.writeFileSync('posts.json', JSON.stringify(posts)); console.log(JSON.stringify(out, null, 1));
  await b.close(); srv.close();
})();
