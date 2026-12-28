import { deflateRawSync } from 'node:zlib'
export const { subtle } = globalThis.crypto
export const newKey = () => subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify'])
// Everybody here is made up.
export const LABEL = { title: 'Budget 2027', note: 'A spreadsheet, with one sheet for each team', class: 'confidential', version: '1.7', for: ['Ana', 'Rui'], from: 'Pine Street Labs', until: '2027-01-31' }
export const GRAPH = { title: 'Words for a file', version: '1', date: '2026-12-28', things: [['class', 'Confidential'], ['thing', 'Class'], ['thing', 'File']], statements: [[0, 'is a kind of', 1], [2, 'has a', 1]], words: [['is a kind of', 'everything true for the second is true for the first']] }
/** A message made by hand and signed well, as somebody who means harm can do. raw: the bytes that go in place of the packed JSON. */
export async function forge({ key, content, raw, kind = 3, version = 1, label = 'picture message v1\n', length = null }) {
    const z = raw ?? deflateRawSync(Buffer.from(typeof content === 'string' ? content : JSON.stringify(content && typeof content === 'object' && !Array.isArray(content) && !('schema' in content) ? { schema: kind === 6 ? 'picture.knowledge/1' : 'picture.label/1', ...content } : content))), pub = Buffer.from(await subtle.exportKey('raw', key.publicKey))
    const body = Buffer.concat([Buffer.from('pic.'), Buffer.from([version, kind]), pub, Buffer.from([(length ?? z.length) >> 8, (length ?? z.length) & 255]), z])
    const sig = await subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key.privateKey, Buffer.concat([Buffer.from(label), body])); return new Uint8Array(Buffer.concat([body, Buffer.from(sig)]))
}
export function front(height = 300) { const data = new Uint8ClampedArray(1600 * height * 4); for (let y = 0; y < height; y++) for (let x = 0; x < 1600; x++) data.set([240, (x >> 3) & 255, (y >> 1) & 255, 255], (y * 1600 + x) * 4); return { width: 1600, height, data } }
/** A smaller copy: each new dot is the mean of the dots that it covers. */
export function smaller(p, width) {
    const k = p.width / width, height = Math.round(p.height / k), data = new Uint8ClampedArray(width * height * 4), ky = p.height / height
    for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) {
        const s = [0, 0, 0]; let n = 0
        for (let v = Math.floor(y * ky); v < Math.min(p.height, (y + 1) * ky); v++) for (let u = Math.floor(x * k); u < Math.min(p.width, (x + 1) * k); u++) {
            const w = (Math.min(v + 1, (y + 1) * ky) - Math.max(v, y * ky)) * (Math.min(u + 1, (x + 1) * k) - Math.max(u, x * k)), q = (v * p.width + u) * 4; n += w; for (let c = 0; c < 3; c++) s[c] += p.data[q + c] * w
        }
        data.set([s[0] / n, s[1] / n, s[2] / n, 255], (y * width + x) * 4)
    }
    return { width, height, data }
}
export function cut(p, x, y, width, height) { const data = new Uint8ClampedArray(width * height * 4); for (let r = 0; r < height; r++) data.set(p.data.subarray(((y + r) * p.width + x) * 4, ((y + r) * p.width + x + width) * 4), r * width * 4); return { width, height, data } }
