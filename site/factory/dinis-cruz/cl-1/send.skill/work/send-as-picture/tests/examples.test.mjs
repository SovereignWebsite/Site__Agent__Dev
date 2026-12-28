import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { findMessage } from '../src/carrier.mjs'
import { checkPicture } from '../src/check.mjs'
import { toPixels } from '../src/image.mjs'
import { LABEL } from './help.mjs'
const file = n => readFileSync(new URL(`../examples/${n}`, import.meta.url))
test('the test pictures of the specification', async () => {
    for (const [name, code] of [['label-good', null], ['label-wrong-length', 'damaged'], ['label-newer', 'newer']]) {
        const p = toPixels(file(name + '.png')); assert.ok(Buffer.from(findMessage(p)).equals(file(name + '.bin')), name)
        if (code) await assert.rejects(checkPicture(p), { name: 'MessageError', code }); else { const r = await checkPicture(p); assert.deepEqual(r.content, LABEL); assert.equal(r.front.status, 'same') }
    }
})
