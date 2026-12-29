// Peak memory for a 100 MB file sent in parts and opened again, on a phone-sized Chromium with the CPU slowed 4x.
// Made-up bytes. Run: node measure.mjs <release dir> [MB]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { execSync } from 'node:child_process'
const rel = path.resolve(process.argv[2]), MB = Number(process.argv[3] || 100)
const { startServer } = await import(path.join(rel, 'tests/server.mjs'))
const { chromium, devices } = (await import('module')).createRequire(import.meta.url)('playwright')
const api = await startServer({ partSize: 10 * 1024 * 1024 })
const page0 = `<!doctype html><meta charset=utf-8><title>m</title><input type=file><script type=module>
import { SendTransfers } from './send/send-transfers.js'
window.run = async (base, token, mb, how, eager) => {
  const mark = s => console.log('PHASE ' + s + ' ' + Date.now()); const tick = eager ? setInterval(() => gc(), 50) : 0
  let file = document.querySelector('input').files[0]
  gc(); await new Promise(r => setTimeout(r, 1500)); mark('picked')
  const api = new SendTransfers({ endpoint: base, accessToken: token }), anon = new SendTransfers({ endpoint: base })
  mark('read')
  const sent = await api.send({ ...(how === 'bytes' ? { bytes: new Uint8Array(await file.arrayBuffer()) } : { file }), filename: 'made-up.bin', onProgress: s => mark('send:' + s), revocable: false })
  file = null; mark('sent')
  gc(); await new Promise(r => setTimeout(r, 2000)); mark('rest')
  let got = await anon.receive({ transferId: sent.transferId, keyString: sent.keyString, onProgress: s => mark('open:' + s) }); mark('opened')
  let blob = new Blob([got.bytes]); const url = URL.createObjectURL(blob); mark('saved-blob')
  const n = got.bytes.length; got = null; await new Promise(r => setTimeout(r, 1500)); mark('end'); clearInterval(tick)
  return n
}
</script>`
const web = http.createServer((q, r) => { const p = q.url.split('?')[0]; if (p === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(page0) }
  const f = path.join(rel, p); if (!f.startsWith(rel) || !fs.existsSync(f)) { r.writeHead(404); return r.end() }
  r.writeHead(200, { 'content-type': f.endsWith('.js') || f.endsWith('.mjs') ? 'text/javascript' : 'application/octet-stream' }); r.end(fs.readFileSync(f)) })
await new Promise(r => web.listen(0, '127.0.0.1', r))
const browser = await chromium.launch({ args: ['--js-flags=--expose-gc'] }); const ctx = await browser.newContext({ ...devices['Pixel 7'] }); const page = await ctx.newPage()
const cdp = await ctx.newCDPSession(page); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 })
const marks = []; page.on('console', m => { const t = m.text(); if (t.startsWith('PHASE ')) { const [, s, at] = t.split(' '); marks.push([s, Number(at)]) } })
await page.goto(`http://127.0.0.1:${web.address().port}/`); await page.waitForFunction(() => window.run)
const disk = path.join(process.env.TMPF || '/tmp', `made-up-${MB}.bin`); if (!fs.existsSync(disk) || fs.statSync(disk).size !== MB * 1048576) fs.writeFileSync(disk, (await import('node:crypto')).randomBytes(MB * 1048576))
await page.setInputFiles('input', disk); await new Promise(r => setTimeout(r, 1000))
const HOW = process.argv[4] || 'file', EAGER = process.argv[5] === 'eager'
const rss = () => { const out = execSync("ps -eo pid,rss,args | grep -E 'chrom' | grep -v grep", { encoding: 'utf8' }); let total = 0, renderer = 0
  for (const l of out.trim().split('\n')) { const [, k, ...a] = l.trim().split(/\s+/); const kb = Number(k); total += kb; if (a.join(' ').includes('--type=renderer')) renderer = Math.max(renderer, kb) } return { total, renderer, at: Date.now() } }
const samples = [rss()]; const timer = setInterval(() => samples.push(rss()), 100)
const n = await page.evaluate(([b, t, mb, h, e]) => window.run(b, t, mb, h, e), [api.base, api.token, MB, HOW, EAGER])
clearInterval(timer); samples.push(rss())
const base = samples[0], M = kb => Math.round(kb / 1024)
const phase = at => { let p = 'start'; for (const [s, t] of marks) if (t <= at) p = s; return p }
const peak = {}; for (const s of samples) { const p = phase(s.at); const v = peak[p] || { total: 0, renderer: 0 }; peak[p] = { total: Math.max(v.total, s.total), renderer: Math.max(v.renderer, s.renderer) } }
console.log(JSON.stringify({ MB, bytesBack: n, parts: api.stats.parts, baselineMB: { total: M(base.total), renderer: M(base.renderer) },
  peakMB: Object.fromEntries(Object.entries(peak).map(([k, v]) => [k, { total: M(v.total), renderer: M(v.renderer) }])), seconds: ((samples.at(-1).at - samples[0].at) / 1000).toFixed(1), marks: marks.map(([s, t]) => `${s}+${((t - marks[0][1]) / 1000).toFixed(1)}`) }, null, 1))
await browser.close(); web.close(); await api.close()
