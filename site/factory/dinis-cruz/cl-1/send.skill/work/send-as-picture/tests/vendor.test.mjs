import test from 'node:test'
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync, readdirSync, statSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import path from 'node:path'
const vendor = fileURLToPath(new URL('../skill/scripts/vendor', import.meta.url))
test('what is not ours is as it came: every file has its SHA-256, and there is no file more', () => {
    const list = JSON.parse(readFileSync(path.join(vendor, 'jpeg-js.json'), 'utf8')), root = path.join(vendor, 'jpeg-js'), is = readdirSync(root, { recursive: true }).filter(f => statSync(path.join(root, f)).isFile()).map(f => f.replaceAll('\\', '/')).sort()
    assert.deepEqual(is, Object.keys(list.sha256).sort()); for (const f of is) assert.equal(createHash('sha256').update(readFileSync(path.join(root, f))).digest('hex'), list.sha256[f], f); assert.deepEqual(readdirSync(vendor).sort(), ['jpeg-js', 'jpeg-js.json'])
})
test('no code of ours, and nothing on the page, can ask the network for something or start a program', () => {
    const root = fileURLToPath(new URL('..', import.meta.url)), files = ['skill/scripts/picture.mjs', 'page/page.js', ...readdirSync(path.join(root, 'skill/scripts/src')).filter(f => f.endsWith('.mjs')).map(f => 'skill/scripts/src/' + f)]; assert.ok(files.length > 10)
    for (const f of files) assert.doesNotMatch(readFileSync(path.join(root, f), 'utf8'), /\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon|EventSource|importScripts|node:(net|tls|http|https|http2|dns|dgram|child_process|worker_threads)|\beval\s*\(|new Function/, f)
    assert.match(readFileSync(path.join(root, 'skill/scripts/src/image.mjs'), 'utf8'), /vendor\/jpeg-js/); assert.doesNotMatch(readFileSync(path.join(root, 'page/page.js'), 'utf8') + readFileSync(path.join(root, 'skill/scripts/src/check.mjs'), 'utf8'), /jpeg-js|image\.mjs/)          // the page never loads the library
})
