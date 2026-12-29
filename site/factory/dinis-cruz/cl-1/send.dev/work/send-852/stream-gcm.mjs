// A prototype for Issues__Send #852: AES-256-GCM made in pieces, as WebCrypto offers it. AES-CTR (WebCrypto) for the cipher
// text, GHASH in JavaScript (Shoup's 4-bit tables, 32-bit words) for the tag. Checked against node's own aes-256-gcm. Made-up bytes.
import crypto from 'node:crypto'
const { subtle } = globalThis.crypto

const LAST4 = [0x0000, 0x1c20, 0x3840, 0x2460, 0x7080, 0x6ca0, 0x48c0, 0x54e0, 0xe100, 0xfd20, 0xd940, 0xc560, 0x9180, 0x8da0, 0xa9c0, 0xb5e0]
export class Ghash {
    constructor(h) {          // h: 16 bytes, E(K, 0^128)
        const v = new DataView(h.buffer, h.byteOffset, 16)
        const T = new Uint32Array(64)          // 16 entries of [a, b, c, d]
        let a = v.getUint32(0), b = v.getUint32(4), c = v.getUint32(8), d = v.getUint32(12)
        T.set([a, b, c, d], 32)
        for (let i = 4; i > 0; i >>= 1) {
            const low = d & 1
            d = (d >>> 1) | (c << 31); c = (c >>> 1) | (b << 31); b = (b >>> 1) | (a << 31); a = a >>> 1
            if (low) a ^= 0xe1000000
            T.set([a >>> 0, b >>> 0, c >>> 0, d >>> 0], i * 4)
        }
        for (let i = 2; i <= 8; i *= 2) for (let j = 1; j < i; j++) for (let k = 0; k < 4; k++) T[(i + j) * 4 + k] = T[i * 4 + k] ^ T[j * 4 + k]
        this.T = T; this.y = new Uint32Array(4); this.x = new Uint8Array(16); this.xv = new DataView(this.x.buffer); this.rest = new Uint8Array(16); this.held = 0
    }
    /** y = (y ^ block) * H, for 16 bytes at b[o..o+16). */
    block(b, o) {
        const y = this.y, x = this.x, xv = this.xv, T = this.T
        for (let i = 0; i < 16; i++) x[i] = b[o + i]
        xv.setUint32(0, xv.getUint32(0) ^ y[0]); xv.setUint32(4, xv.getUint32(4) ^ y[1]); xv.setUint32(8, xv.getUint32(8) ^ y[2]); xv.setUint32(12, xv.getUint32(12) ^ y[3])
        let n = (x[15] & 15) * 4, a = T[n], bb = T[n + 1], c = T[n + 2], d = T[n + 3]
        for (let i = 15; i >= 0; i--) {
            const lo = x[i] & 15, hi = x[i] >>> 4
            if (i !== 15) {
                const r = d & 15; d = (d >>> 4) | (c << 28); c = (c >>> 4) | (bb << 28); bb = (bb >>> 4) | (a << 28); a = (a >>> 4) ^ (LAST4[r] << 16)
                n = lo * 4; a ^= T[n]; bb ^= T[n + 1]; c ^= T[n + 2]; d ^= T[n + 3]
            }
            const r = d & 15; d = (d >>> 4) | (c << 28); c = (c >>> 4) | (bb << 28); bb = (bb >>> 4) | (a << 28); a = (a >>> 4) ^ (LAST4[r] << 16)
            n = hi * 4; a ^= T[n]; bb ^= T[n + 1]; c ^= T[n + 2]; d ^= T[n + 3]
        }
        y[0] = a; y[1] = bb; y[2] = c; y[3] = d
    }
    /** Any number of bytes; a part of a block waits for the next call. */
    update(b) {
        let o = 0
        if (this.held) { while (this.held < 16 && o < b.length) this.rest[this.held++] = b[o++]; if (this.held < 16) return; this.block(this.rest, 0); this.held = 0 }
        for (; o + 16 <= b.length; o += 16) this.block(b, o)
        while (o < b.length) this.rest[this.held++] = b[o++]
    }
    /** The last part, filled with zeros. */
    pad() { if (this.held) { this.rest.fill(0, this.held); this.block(this.rest, 0); this.held = 0 } }
    digest(aadBytes, ctBytes) {
        this.pad(); const l = new Uint8Array(16), v = new DataView(l.buffer)
        v.setUint32(0, Math.floor(aadBytes * 8 / 2 ** 32)); v.setUint32(4, (aadBytes * 8) >>> 0); v.setUint32(8, Math.floor(ctBytes * 8 / 2 ** 32)); v.setUint32(12, (ctBytes * 8) >>> 0)
        this.block(l, 0); const out = new Uint8Array(16), o = new DataView(out.buffer); this.y.forEach((w, i) => o.setUint32(i * 4, w)); return out
    }
}

const counter = (iv, n) => { const c = new Uint8Array(16); c.set(iv, 0); new DataView(c.buffer).setUint32(12, n); return c }
/** E(K, block) through AES-CTR: the cipher text of 16 zero bytes with that block as the counter. */
const ecb = async (key, block) => new Uint8Array(await subtle.encrypt({ name: 'AES-CTR', counter: block, length: 32 }, key, new Uint8Array(16)))

/** Encrypt in pieces: pieces is an async iterable of Uint8Array (any sizes; a piece that is not a multiple of 16 bytes may only be the last).
 *  Yields cipher text pieces, then returns the 16-byte tag. The same bytes as one AES-GCM call with this key, IV and no additional data. */
export async function* encryptStream(rawKey, iv, pieces) {
    const key = await subtle.importKey('raw', rawKey, 'AES-CTR', false, ['encrypt'])
    const g = new Ghash(await ecb(key, new Uint8Array(16))), tagMask = await ecb(key, counter(iv, 1))
    let blocks = 0, total = 0
    for await (const p of pieces) {
        const ct = new Uint8Array(await subtle.encrypt({ name: 'AES-CTR', counter: counter(iv, 2 + blocks), length: 32 }, key, p))
        g.update(ct); blocks += Math.ceil(p.length / 16); total += p.length; yield ct
        if (p.length % 16) blocks = Infinity          // only the last piece may be ragged
    }
    const t = g.digest(0, total); for (let i = 0; i < 16; i++) t[i] ^= tagMask[i]; return t
}

// ---- check and measure ----
const MB = 1024 * 1024
async function collect(gen) { const parts = []; let r; while (!(r = await gen.next()).done) parts.push(r.value); return { parts, tag: r.value } }
async function* chunks(b, size) { for (let o = 0; o < b.length; o += size) yield b.subarray(o, Math.min(b.length, o + size)) }

for (const n of [0, 1, 15, 16, 17, 1000, 8 * MB, 8 * MB + 5, 20 * MB + 3]) {
    const key = crypto.randomBytes(32), iv = crypto.randomBytes(12), plain = crypto.randomBytes(n)
    const c = crypto.createCipheriv('aes-256-gcm', key, iv), want = Buffer.concat([c.update(plain), c.final()]), wantTag = c.getAuthTag()
    for (const size of [8 * MB, 1 * MB + 0, 65536]) {
        const { parts, tag } = await collect(encryptStream(key, iv, chunks(plain, size)))
        const got = Buffer.concat(parts)
        if (!got.equals(want) || !Buffer.from(tag).equals(wantTag)) { console.log('MISMATCH', n, size); process.exit(1) }
    }
}
console.log('same bytes and tag as node aes-256-gcm for 9 sizes x 3 piece sizes')

const big = crypto.randomBytes(64 * MB), g = new Ghash(crypto.randomBytes(16))
let t = performance.now(); g.update(big); g.digest(0, big.length); const ghashMBs = 64 / ((performance.now() - t) / 1000)
const key = crypto.randomBytes(32), iv = crypto.randomBytes(12)
t = performance.now(); await collect(encryptStream(key, iv, chunks(big, 8 * MB))); const allMBs = 64 / ((performance.now() - t) / 1000)
t = performance.now(); const c = crypto.createCipheriv('aes-256-gcm', key, iv); c.update(big); c.final(); const nativeMBs = 64 / ((performance.now() - t) / 1000)
console.log(`GHASH in JavaScript: ${ghashMBs.toFixed(0)} MB/s; AES-CTR + GHASH in 8 MB pieces: ${allMBs.toFixed(0)} MB/s; node's native AES-GCM for comparison: ${nativeMBs.toFixed(0)} MB/s`)
