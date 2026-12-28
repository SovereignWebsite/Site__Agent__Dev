import test from 'node:test'
import assert from 'node:assert/strict'
import { randomBytes } from 'node:crypto'
import { deflateSync } from 'node:zlib'
import jpeg from '../skill/scripts/vendor/jpeg-js/index.js'
import { writeMessage, readMessage } from '../skill/scripts/src/message.mjs'
import { compose, drawMessage, findMessage } from '../skill/scripts/src/carrier.mjs'
import { toPng, toPixels, ImageError } from '../skill/scripts/src/image.mjs'
import { newKey, front, smaller, cut, LABEL } from './help.mjs'
const key = await newKey(), made = await writeMessage({ kind: 'label', content: LABEL, key }), picture = compose(front(), made.bytes), png = toPng(picture)
const strip = drawMessage(made.bytes)

test('a PNG file and back, dot for dot', () => { const p = toPixels(png); assert.deepEqual([p.width, p.height], [picture.width, picture.height]); assert.ok(Buffer.from(p.data).equals(Buffer.from(picture.data))); assert.deepEqual(findMessage(p), made.bytes) })
test('small JPEG copies keep the message and its number', async t => {
    const biggest = new Uint8Array(randomBytes(2500)), big = compose(front(), biggest)
    for (const width of [1600, 1280, 1080, 800, 640]) for (const quality of [80, 60, 40]) await t.test(`${width} wide, quality ${quality}`, async () => {
        const copy = p => toPixels(jpeg.encode(smaller(p, width), quality).data)
        assert.equal((await readMessage(findMessage(copy(picture)))).id, made.id); assert.deepEqual(findMessage(copy(big)), biggest)
    })
})
test('no message size gives cells that are too small', () => { for (let n = 1; n <= 2500; n += 21) assert.ok(drawMessage(new Uint8Array(n)).cell >= 6); assert.ok(drawMessage(new Uint8Array(2500)).cell >= 6); assert.throws(() => drawMessage(new Uint8Array(2501)), RangeError) })
test('without its front, and with a stain, it still reads', () => {
    assert.deepEqual(findMessage(cut(picture, 0, 300, 1600, picture.height - 300)), made.bytes)
    const p = { ...picture, data: picture.data.slice() }; for (let y = 0; y < 40; y++) for (let x = 0; x < 40; x++) p.data.set([200, 30, 30, 255], ((300 + (strip.height >> 1) + y) * 1600 + 800 + x) * 4); assert.deepEqual(findMessage(p), made.bytes)
})
test('cut in half, painted over, or no strip', () => {
    for (const p of [cut(picture, 0, 0, 800, picture.height), cut(picture, 800, 0, 800, picture.height), front(), { ...front(), data: new Uint8ClampedArray(1600 * 300 * 4) }]) assert.throws(() => findMessage(p), { name: 'CarrierError' })
    const p = { ...picture, data: picture.data.slice() }; p.data.fill(255, (300 + strip.height * .3 | 0) * 6400, (300 + strip.height * .7 | 0) * 6400); assert.throws(() => findMessage(p), { name: 'CarrierError' })
})
test('files that are wrong are refused with a sentence', () => {
    const size = png.slice(); size.writeUInt32BE(60000, 16); const flip = png.slice(); flip[png.length >> 1] ^= 1
    for (const f of [Buffer.alloc(0), Buffer.from('hello'), Buffer.from('GIF89a'), png.subarray(0, 8), png.subarray(0, 40), png.subarray(0, png.length - 12), png.subarray(0, png.length >> 1), size, flip, Buffer.from([0xff, 0xd8]), Buffer.from([0xff, 0xd8, 0xff, 0xc0, 0, 17, 8, 255, 255, 255, 255, 3])]) assert.throws(() => toPixels(f), ImageError)
    const j = Buffer.from(jpeg.encode(smaller(picture, 640), 60).data); let read; try { read = toPixels(j.subarray(0, j.length >> 1)) } catch (e) { assert.ok(e instanceof ImageError) } if (read) assert.throws(() => findMessage(read), { name: 'CarrierError' })
})
test('a small PNG that unpacks to very much is refused', () => {
    const tiny = toPng({ width: 10, height: 10, data: new Uint8ClampedArray(400) }), bomb = deflateSync(Buffer.alloc(200e6)), i = tiny.indexOf('IDAT'), n = tiny.readUInt32BE(i - 4)
    const b = Buffer.concat([tiny.subarray(0, i - 4), Buffer.alloc(4), Buffer.from('IDAT'), bomb, Buffer.alloc(4), tiny.subarray(i + 8 + n)]); b.writeUInt32BE(bomb.length, i - 4)
    let c = ~0; for (const x of b.subarray(i, i + 4 + bomb.length)) { c ^= x; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1 } b.writeUInt32BE(~c >>> 0, i + 4 + bomb.length)
    const before = process.memoryUsage().arrayBuffers; assert.throws(() => toPixels(b), ImageError); assert.ok(process.memoryUsage().arrayBuffers - before < 50e6)
})
