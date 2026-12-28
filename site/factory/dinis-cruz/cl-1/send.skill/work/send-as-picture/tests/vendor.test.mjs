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
