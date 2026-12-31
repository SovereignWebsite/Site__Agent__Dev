// node try-in-a-browser.cjs <site folder> <folder for the pictures> <axe.min.js>: every request is answered from the folder, and nothing leaves.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), crypto = require('crypto'); const [W, O, AXE] = process.argv.slice(2)
const T = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.json': 'application/json', '.css': 'text/css' }
const D = JSON.parse(fs.readFileSync(path.join(W, '../scripts/site/pictures/pictures.json'), 'utf8')); let bad = 0; const ok = (t, c, x = '') => { if (!c) bad++; console.log(c ? 'ok  ' : 'FAIL', t, c ? '' : x) }
;(async () => {
  const b = await chromium.launch()
  for (const [w, h] of [[320, 700], [390, 844], [768, 1024], [1280, 900]]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, acceptDownloads: true, deviceScaleFactor: +(process.env.SCALE || 1) }), err = [], out = [], box = []
    await c.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: 'https://riskmandate.ai' })
    await c.route('**/*', r => { const u = new URL(r.request().url()); if (u.host.endsWith('sgraph.ai')) { box.push(u.href); return r.fulfill({ status: 204 }) } const f = path.join(W, u.pathname); if (u.origin !== 'https://riskmandate.ai' || !fs.existsSync(f)) { out.push(u.href); return r.abort() } r.fulfill({ contentType: T[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) })
    const p = await c.newPage(); p.on('pageerror', e => err.push(e.message)); await p.goto('https://riskmandate.ai/pictures.html'); await p.waitForTimeout(500)
    ok(`${w}: nothing wider than the screen`, await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)) } scrollTo({ top: 0, behavior: 'instant' }); await new Promise(r => setTimeout(r, 400)) }); await p.screenshot({ path: `${O}/pictures-${w}.png`, fullPage: true })
    ok(`${w}: every picture loads`, await p.evaluate(() => [...document.images].every(i => i.naturalWidth)))
    if (w === 390 || w === 1280) {
      for (const x of D.pictures) {
        const card = p.locator(`#${x.id}`); await card.locator('.pp-im').click(); await p.waitForTimeout(700)
        ok(`${w}: ${x.id}, the picture is copied`, /Copied/.test(await card.locator('.pp-tip').textContent()))
        const got = await p.evaluate(async () => { const [i] = await navigator.clipboard.read(), b = await i.getType('image/png'), m = await createImageBitmap(b); return m.width })
        ok(`${w}: ${x.id}, it is the whole picture`, got === 1080, got)
        await card.locator('[data-copy]').click(); await p.waitForTimeout(100); ok(`${w}: ${x.id}, the words are copied`, await p.evaluate(() => navigator.clipboard.readText()) === x.say)
        const a = card.locator('a[download]'); const [d] = await Promise.all([p.waitForEvent('download'), a.click()]); ok(`${w}: ${x.id}, the file is saved under its name`, d.suggestedFilename() === path.basename(x.file)); ok(`${w}: ${x.id}, and is the same file`, await a.evaluate(async a => [...new Uint8Array(await crypto.subtle.digest('SHA-256', await (await fetch(a.href)).arrayBuffer()))].map(n => n.toString(16).padStart(2, '0')).join('')) === x.sha256); await d.cancel().catch(() => 0)
      }
      await p.locator('.pp-ask [data-copy]').click(); await p.waitForTimeout(100); ok(`${w}: the question is copied`, await p.evaluate(() => navigator.clipboard.readText().then(t => t.replace(/\r/g, ''))) === D.debrief)
      const notes = await p.evaluate(() => window.SGObs.sent().filter(n => n.note.type === 'policy.taken' || n.note.name === 'policy.taken' || n.note.type === 'event').map(n => JSON.stringify(n.note))); ok(`${w}: each picture taken is a note, twice`, D.pictures.every(x => notes.filter(n => n.includes(`"${x.count}"`)).length === 2), notes.join())
    }
    await p.evaluate(fs.readFileSync(AXE, 'utf8')); const v = await p.evaluate(() => axe.run('main').then(r => r.violations.map(v => v.id + ' ' + v.nodes.map(n => n.target).join())))
    ok(`${w}: nothing for axe`, !v.length, v.join(' | ')); ok(`${w}: no error, no other address`, !err.length && !out.length, [...err, ...out].join()); await c.close()
  }
  // no clipboard: it says what to do
  const c = await b.newContext({ viewport: { width: 390, height: 844 } }); await c.addInitScript(() => { Object.defineProperty(navigator, 'clipboard', { value: undefined }) })
  await c.route('**/*', r => { const u = new URL(r.request().url()), f = path.join(W, u.pathname); if (u.origin !== 'https://riskmandate.ai' || !fs.existsSync(f)) return r.abort(); r.fulfill({ contentType: T[path.extname(f)], body: fs.readFileSync(f) }) })
  const p = await c.newPage(); await p.goto('https://riskmandate.ai/pictures.html'); await p.locator('.pp-im').first().click(); await p.waitForTimeout(200); ok('without a clipboard it says: save the file', /Save the file/.test(await p.locator('.pp-tip').first().textContent()))
  await b.close(); console.log(bad ? bad + ' FAILED' : 'all ok')
})()
