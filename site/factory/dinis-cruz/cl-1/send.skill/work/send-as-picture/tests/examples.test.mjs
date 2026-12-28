import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { findMessage } from '../skill/scripts/src/carrier.mjs'
import { checkPicture } from '../skill/scripts/src/check.mjs'
import { toPixels } from '../skill/scripts/src/image.mjs'
import { LABEL } from './help.mjs'
const file = n => readFileSync(new URL(`../examples/${n}`, import.meta.url))
test('the test pictures of the specification', async () => {
    for (const [name, code] of [['label-good', null], ['label-wrong-length', 'damaged'], ['label-newer', 'newer']]) {
        const p = toPixels(file(name + '.png')); assert.ok(Buffer.from(findMessage(p)).equals(file(name + '.bin')), name)
        if (code) await assert.rejects(checkPicture(p), { name: 'MessageError', code }); else { const r = await checkPicture(p); assert.deepEqual(r.content, LABEL); assert.equal(r.warning, null) }
    }
})
test('the three files are the ones that the tests of SGit Send use: tell cl-1.send.dev and cl-1.send.conductor before they change', () => {
    const is = { 'label-good.bin': '98ce4583016f922186318275438d92fc5f63cf444f79fc875f8cf4820d4f7928', 'label-good.png': '6fb1657ef864a6baf2308a9c9c2f317727030bb2f662e228dfa843e228bf1475', 'label-newer.bin': '3eeb03541675b65ade8622dae9ac2d87fe77727e4b8f8afd0c4042927b633b7c', 'label-newer.png': '9917af3a868a2e99d6ec686d35d5e6661af50e3da19b2109e7e311bae40b3af6', 'label-wrong-length.bin': '034fb13bffe02578af69cd967a047c57792ed78e2ffd8223ab18428c9dfef801', 'label-wrong-length.png': '3454e08c9174c5f0b124c327705aa255c91fec0db16205fcb5f91d20e1fd6271' }
    for (const [n, h] of Object.entries(is)) assert.equal(createHash('sha256').update(file(n)).digest('hex'), h, n)
})
