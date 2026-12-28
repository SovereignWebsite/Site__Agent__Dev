/* image.mjs: files to pixels and back, for Node. A browser has its own. Every file is hostile: the size is read before anything is unpacked. */
import { crc32 as zcrc, deflateSync, inflateSync } from 'node:zlib'
import jpeg from '../vendor/jpeg-js/index.js'
export const LIMITS = { file: 20 * 1024 * 1024, pixels: 16e6, side: 16384 }
export class ImageError extends Error { constructor(message) { super(message); this.name = 'ImageError' } }
const no = m => { throw new ImageError(m) }, SIGN = Buffer.from('89504e470d0a1a0a', 'hex')
const TABLE = Uint32Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n })
const crc32 = zcrc ?? (b => { let c = ~0; for (const x of b) c = TABLE[(c ^ x) & 255] ^ (c >>> 8); return ~c >>> 0 })          // node:zlib has it from 20.15
const fits = (w, h) => { if (!w || !h || w > LIMITS.side || h > LIMITS.side || w * h > LIMITS.pixels) no('This picture is too large, or it has no size.') }

export function toPng({ width, height, data }) {
    const raw = Buffer.alloc(height * (1 + width * 3)); let at = 0, p = 0
    for (let y = 0; y < height; y++) { raw[at++] = 0; for (let x = 0; x < width; x++, p += 4) { raw[at++] = data[p]; raw[at++] = data[p + 1]; raw[at++] = data[p + 2] } }
    const chunk = (type, body) => { const b = Buffer.alloc(12 + body.length); b.writeUInt32BE(body.length); b.write(type, 4, 'latin1'); body.copy(b, 8); b.writeUInt32BE(crc32(b.subarray(4, 8 + body.length)) >>> 0, 8 + body.length); return b }
    const head = Buffer.alloc(13); head.writeUInt32BE(width); head.writeUInt32BE(height, 4); head.set([8, 2, 0, 0, 0], 8)
    return Buffer.concat([SIGN, chunk('IHDR', head), chunk('IDAT', deflateSync(raw)), chunk('IEND', Buffer.alloc(0))])
}
function fromPng(b) {
    let at = 8, head = null, palette = null, ended = false; const parts = []
    while (at < b.length && !ended) {
        if (at + 12 > b.length) no('This picture was cut.')
        const n = b.readUInt32BE(at), type = b.toString('latin1', at + 4, at + 8), end = at + 8 + n; if (end + 4 > b.length) no('This picture was cut.')
        if (crc32(b.subarray(at + 4, end)) >>> 0 !== b.readUInt32BE(end)) no('This picture is damaged.')
        const body = b.subarray(at + 8, end); at = end + 4
        if (!head !== (type === 'IHDR')) no('This picture is damaged.')
        if (type === 'IHDR') { if (n !== 13) no('This picture is damaged.'); head = { width: body.readUInt32BE(0), height: body.readUInt32BE(4), type: body[9] }; fits(head.width, head.height); if (body[8] !== 8 || body[10] || body[11] || body[12] || ![0, 2, 3, 4, 6].includes(head.type)) no('This kind of PNG is not read here. Save it again as a usual PNG.') }
        else if (type === 'PLTE') palette = body; else if (type === 'IDAT') parts.push(body); else if (type === 'IEND') ended = true
    }
    if (!ended || !parts.length) no('This picture was cut.')
    if (head.type === 3 && (!palette || palette.length % 3)) no('This picture is damaged.')
    const { width, height } = head, ch = { 0: 1, 2: 3, 3: 1, 4: 2, 6: 4 }[head.type], row = width * ch, size = height * (row + 1)
    let raw; try { raw = inflateSync(Buffer.concat(parts), { maxOutputLength: size }) } catch { no('This picture is damaged.') } if (raw.length !== size) no('This picture was cut.')
    const px = new Uint8Array(height * row), data = new Uint8ClampedArray(width * height * 4)
    for (let y = 0; y < height; y++) {
        const f = raw[y * (row + 1)], s = y * (row + 1) + 1, d = y * row; if (f > 4) no('This picture is damaged.')
        for (let x = 0; x < row; x++) {
            const a = x >= ch ? px[d + x - ch] : 0, u = y ? px[d + x - row] : 0, c = x >= ch && y ? px[d + x - row - ch] : 0; let g = 0
            if (f === 1) g = a; else if (f === 2) g = u; else if (f === 3) g = (a + u) >> 1; else if (f === 4) { const p = a + u - c, i = Math.abs(p - a), j = Math.abs(p - u), k = Math.abs(p - c); g = i <= j && i <= k ? a : j <= k ? u : c }
            px[d + x] = raw[s + x] + g
        }
    }
    for (let i = 0; i < width * height; i++) {          // see-through parts become white
        const s = i * ch, t = head.type; let r, g, bl, a = 255
        if (t === 3) { const q = px[s] * 3; if (q >= palette.length) no('This picture is damaged.'); r = palette[q]; g = palette[q + 1]; bl = palette[q + 2] } else if (t === 0 || t === 4) { r = g = bl = px[s]; if (t === 4) a = px[s + 1] } else { r = px[s]; g = px[s + 1]; bl = px[s + 2]; if (t === 6) a = px[s + 3] }
        const k = a / 255, w = 255 * (1 - k); data[i * 4] = r * k + w; data[i * 4 + 1] = g * k + w; data[i * 4 + 2] = bl * k + w; data[i * 4 + 3] = 255
    }
    return { width, height, data }
}
function jpegSize(b) {
    for (let at = 2; at + 9 < b.length;) { if (b[at] !== 0xff) return null; const m = b[at + 1]; if (m === 0xff) { at++; continue } if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return { height: b.readUInt16BE(at + 5), width: b.readUInt16BE(at + 7) }; if (m === 0xda) return null; at += 2 + b.readUInt16BE(at + 2) }
    return null
}
export function toPixels(file) {
    const b = Buffer.from(file.buffer, file.byteOffset, file.length); if (b.length > LIMITS.file) no('This file is too large.')
    if (b.subarray(0, 8).equals(SIGN)) return fromPng(b)
    if (b[0] === 0xff && b[1] === 0xd8) {
        const s = jpegSize(b); if (!s) no('This picture is damaged.'); fits(s.width, s.height)
        try { const { width, height, data } = jpeg.decode(b, { useTArray: true, tolerantDecoding: false, maxResolutionInMP: LIMITS.pixels / 1e6, maxMemoryUsageInMB: 512 }); return { width, height, data: new Uint8ClampedArray(data.buffer, data.byteOffset, data.length) } } catch { no('This picture is damaged.') }
    }
    return no('This is not a PNG or a JPEG picture.')
}
