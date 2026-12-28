/* make-examples.mjs: the test pictures of spec/message-1.md. Each run uses new keys and throws them away, so the files change with each run. */
import { writeFileSync } from 'node:fs'
import { deflateRawSync } from 'node:zlib'
import { compose } from '../src/carrier.mjs'
import { drawFront } from '../src/front.mjs'
import { toPng } from '../src/image.mjs'
import { newKey, forge, subtle, LABEL } from '../tests/help.mjs'
const text = JSON.stringify({ schema: 'picture.label/1', ...LABEL }), n = deflateRawSync(Buffer.from(text)).length
for (const [name, more] of [['label-good', {}], ['label-wrong-length', { length: n + 1 }], ['label-newer', { version: 2 }]]) {
    const key = await newKey(), bytes = await forge({ key, content: text, ...more }), pub = Buffer.from(await subtle.exportKey('raw', key.publicKey)).toString('hex')
    const front = await drawFront({ kind: 'label', content: LABEL, key: pub }); writeFileSync(new URL(`../examples/${name}.bin`, import.meta.url), bytes); writeFileSync(new URL(`../examples/${name}.png`, import.meta.url), toPng(compose(front, bytes)))
}
