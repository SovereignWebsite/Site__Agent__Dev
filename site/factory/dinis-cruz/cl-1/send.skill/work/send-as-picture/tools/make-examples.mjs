/* make-examples.mjs: the test pictures of spec/message-1.md. Each run uses new keys and throws them away, so the files change with each run.
 *   node tools/make-examples.mjs FOLDER
 * NEVER over the files in examples/: the tests of SGit Send use exactly those. Tell cl-1.send.dev and cl-1.send.conductor before they change. It writes over nothing. */
import path from 'node:path'
import { writeFileSync } from 'node:fs'
import { deflateRawSync } from 'node:zlib'
import { compose } from '../skill/scripts/src/carrier.mjs'
import { drawFront } from '../skill/scripts/src/front.mjs'
import { toPng } from '../skill/scripts/src/image.mjs'
import { newKey, forge, subtle, LABEL } from '../tests/help.mjs'
const text = JSON.stringify({ schema: 'picture.label/1', ...LABEL }), n = deflateRawSync(Buffer.from(text)).length
for (const [name, more] of [['label-good', {}], ['label-wrong-length', { length: n + 1 }], ['label-newer', { version: 2 }]]) {
    const key = await newKey(), bytes = await forge({ key, content: text, ...more }), pub = Buffer.from(await subtle.exportKey('raw', key.publicKey)).toString('hex')
    const front = await drawFront({ kind: 'label', content: LABEL, key: pub }); writeFileSync(path.join(process.argv[2], name + '.bin'), bytes, { flag: 'wx' }); writeFileSync(path.join(process.argv[2], name + '.png'), toPng(compose(front, bytes)), { flag: 'wx' })
}
