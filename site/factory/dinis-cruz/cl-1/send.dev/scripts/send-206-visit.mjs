// visit.mjs: one programmed visit to the branch build of send.sgit.ai, as the live site would be seen, so that real sealed
// notes reach the counting lanes. Run only with Dinis's yes on that use. Usage: node visit.mjs <path to a built www/>
// The browser says it is automated (navigator.webdriver), so every note carries agent: webdriver: a test, counted apart.
import path from 'node:path'; import { readFile } from 'node:fs/promises'; import { existsSync } from 'node:fs'; import { execSync } from 'node:child_process'
const { chromium } = await import(path.join(execSync('npm root -g').toString().trim(), 'playwright/index.mjs'))
const WWW = path.resolve(process.argv[2]), SITE = 'https://send.sgit.ai', NOTES = 'dev.send.sgraph.ai'
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.mjs': 'text/javascript', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.json': 'application/json' }
const browser = await chromium.launch(), context = await browser.newContext(), sent = []
await context.route('**/*', async route => {
    const url = new URL(route.request().url())
    if (url.host === NOTES) { sent.push(`${route.request().method()} ${url.pathname}`); return route.continue() }       // the only request that leaves: a sealed note
    if (url.origin !== SITE) return route.abort()
    let f = path.join(WWW, decodeURIComponent(url.pathname)); if (url.pathname.endsWith('/')) f = path.join(f, 'index.html')
    if (!f.startsWith(WWW) || !existsSync(f)) return route.fulfill({ status: 404 })
    return route.fulfill({ status: 200, contentType: TYPES[path.extname(f)] || 'application/octet-stream', body: await readFile(f) })
})
const page = await context.newPage()
for (const where of ['/', '/about/privacy/', '/learn/']) { await page.goto(SITE + where); await page.waitForTimeout(2500) }
await page.goto('about:blank'); await page.waitForTimeout(1500)
console.log(new Date().toISOString(), 'notes sent:', sent.length, sent.join(' | '))
await browser.close()
