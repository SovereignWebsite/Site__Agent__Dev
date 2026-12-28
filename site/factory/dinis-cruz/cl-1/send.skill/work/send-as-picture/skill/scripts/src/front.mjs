/* front.mjs: draws the front of a picture from its message, and compares a front with it. For a browser and Node, no canvas: the same message gives the same dots everywhere.
 * Everything that the message says stands on the front. Only + - * / are used, no sines, so that no engine can differ. */
import packed from './letters.mjs'
import { keyName } from './message.mjs'
export const WIDTH = 1600
const PAD = 60, INK = [26, 25, 23], SOFT = [95, 90, 80], PAPER = [255, 253, 248], WHITE = [255, 255, 255]
export const CLASS = {
    public: { name: 'PUBLIC', says: 'Anybody can have it', dark: [31, 122, 77], light: [227, 243, 234] }, internal: { name: 'INTERNAL', says: 'For people who work here', dark: [31, 95, 168], light: [228, 237, 248] },
    confidential: { name: 'CONFIDENTIAL', says: 'Only for the people named here', dark: [107, 47, 160], light: [239, 230, 247] }, restricted: { name: 'RESTRICTED', says: 'Do not pass it on', dark: [179, 38, 30], light: [251, 230, 227] },
}
export class FrontError extends Error { constructor(m) { super(m); this.name = 'FrontError' } }

let ready = null
const letters = () => ready ??= (async () => {
    const zipped = Uint8Array.from(atob(packed), c => c.charCodeAt(0)), b = new Uint8Array(await new Response(new Blob([zipped]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer())
    const n = new DataView(b.buffer).getUint32(0), head = JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + n))), sets = {}; let at = 4 + n
    for (const [name, { height, glyphs }] of Object.entries(head)) { const map = new Map(); for (const [code, wide, x, y, w, h] of glyphs) { map.set(code, { wide, x, y, w, h, dots: b.subarray(at, at + w * h) }); at += w * h } sets[name] = { height, map } }
    return sets
})()
const glyph = (set, c) => set.map.get(c.codePointAt(0)) ?? (() => { throw new FrontError(`This version cannot draw the letter ${c} (U+${c.codePointAt(0).toString(16).toUpperCase().padStart(4, '0')}). It draws Latin letters only.`) })()
const wide = (set, s) => [...s].reduce((n, c) => n + glyph(set, c).wide, 0)
/** Lines that are at most `most` wide. A word that is too long is broken, and nothing is left out. */
function wrap(set, s, most) {
    const lines = []; let line = ''
    for (let word of s.split(' ')) {
        if (wide(set, line ? line + ' ' + word : word) <= most) { line = line ? line + ' ' + word : word; continue }
        if (line) lines.push(line); line = ''
        for (const c of word) { if (wide(set, line + c) > most) { lines.push(line); line = '' } line += c }
    }
    return [...lines, line]
}

/** A plan first, and the dots after it, so that the height follows from what there is to say. */
function sheet(sets) {
    const todo = [], box = (x, y, w, h, c) => todo.push({ x, y, w, h, c })
    const text = (name, s, x, y, c = INK) => { for (const ch of s) { const g = glyph(sets[name], ch); if (g.w && g.h) todo.push({ x: x + g.x, y: y + g.y, w: g.w, h: g.h, c, dots: g.dots }); x += g.wide } return x }
    const block = (name, s, x, y, most, c) => { for (const l of wrap(sets[name], s, most)) { text(name, l, x, y, c); y += sets[name].height } return y }
    const shape = (x, y, size, c, inside) => { const dots = new Uint8Array(size * size); for (let v = 0; v < size; v++) for (let u = 0; u < size; u++) { let n = 0; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) if (inside((u + (i + .5) / 4) / size * 2 - 1, (v + (j + .5) / 4) / size * 2 - 1)) n++; dots[v * size + u] = n * 255 / 16 | 0 } todo.push({ x, y, w: size, h: size, c, dots }) }
    const paint = (height, ground) => {
        const data = new Uint8ClampedArray(WIDTH * height * 4); for (let i = 0; i < data.length; i += 4) { data[i] = ground[0]; data[i + 1] = ground[1]; data[i + 2] = ground[2]; data[i + 3] = 255 }
        for (const { x, y, w, h, c, dots } of todo) {
            if (x < 0 || y < 0 || x + w > WIDTH || y + h > height) throw new FrontError('This does not fit on the front.')
            for (let v = 0; v < h; v++) for (let u = 0; u < w; u++) { const a = dots ? dots[v * w + u] : 255, p = ((y + v) * WIDTH + x + u) * 4; if (a) for (let k = 0; k < 3; k++) data[p + k] = (data[p + k] * (255 - a) + c[k] * a + 127) / 255 | 0 }
        }
        return { width: WIDTH, height, data }
    }
    return { box, text, block, shape, paint, height: n => sets[n].height, wide: (n, s) => wide(sets[n], s) }
}
const SIGNS = {
    public: (x, y) => { const r = x * x + y * y, e = x * x / .2 + y * y; return r < .9 && (r > .62 || (e < .78 && e > .42) || Math.abs(y) < .09) },
    internal: (x, y) => (y < 0 && y > -.9 && Math.abs(x) < (y + .9) * 1.05) || (y >= 0 && y < .85 && Math.abs(x) < .66 && !(Math.abs(x) < .2 && y > .25)),
    confidential: (x, y) => (Math.abs(x) < .7 && y > -.1 && y < .85) || (y <= -.1 && (r => r < .25 && r > .1)(x * x + (y + .35) * (y + .35))) || (y <= -.1 && y > -.35 && Math.abs(x) > .32 && Math.abs(x) < .5),
    restricted: (x, y) => Math.abs(x) < .88 && Math.abs(y) < .88 && Math.abs(x) + Math.abs(y) < 1.25 && !(Math.abs(x) < .55 && Math.abs(y) < .15),
}
const MONTHS = 'January February March April May June July August September October November December'.split(' '), day = d => `${+d.slice(8)} ${MONTHS[d.slice(5, 7) - 1]} ${d.slice(0, 4)}`
const short = h => h.slice(0, 16).replace(/(.{4})(?=.)/g, '$1 ')
function foot(s, y, c, print) {          // what both kinds have: the links to other pictures, the key, and what a signature is not
    const rows = []; if (c.file) rows.push(['Made for the file', short(c.file)]); if (c.previous) rows.push(['Follows the picture', short(c.previous)]); for (const r of c.related ?? []) rows.push(['Goes with the picture', short(r)]); rows.push(['Signed by the key', print])
    s.box(PAD, y, WIDTH - 2 * PAD, 3, [201, 195, 182]); y += 18
    for (const [a, b] of rows) { s.text('small', a, PAD, y, SOFT); s.text('small', b, 420, y); y += s.height('small') + 4 }
    s.text('small', 'Signed, not encrypted: anybody who has this picture can read it. Check it before you believe it.', PAD, y + 6, SOFT); return y + 6 + s.height('small') + 22
}
function label(s, c, print) {
    const k = CLASS[c.class]; s.box(0, 0, WIDTH, 170, k.dark); s.shape(PAD, 35, 100, WHITE, SIGNS[c.class]); s.text('large', k.name, 200, 28, WHITE); s.text('text', k.says, 200, 98, WHITE)
    let y = s.block('huge', c.title, PAD, 200, WIDTH - 2 * PAD); if (c.note) y = s.block('text', c.note, PAD, y + 4, WIDTH - 2 * PAD, SOFT)
    y += 22; s.text('small', 'VERSION', PAD, y, SOFT); s.text('small', 'SAYS IT IS FROM', 480, y, SOFT); if (c.until) s.text('small', 'GOOD UNTIL', 1100, y, SOFT)
    y += s.height('small') + 2; let low = s.block('large', c.version, PAD, y, 400, k.dark); low = Math.max(low, s.block('strong', c.from, 480, y + 8, 590)); if (c.until) low = Math.max(low, s.block('strong', day(c.until), 1100, y + 8, 440))
    y = low + 22; s.text('small', 'FOR', PAD, y, SOFT); y += s.height('small') + 6; let x = PAD; const high = s.height('strong') + 16
    for (const who of c.for) { const w = s.wide('strong', who) + 40; if (x > PAD && x + w > WIDTH - PAD) { x = PAD; y += high + 12 } s.box(x, y, w, high, k.dark); s.box(x + 3, y + 3, w - 6, high - 6, k.light); s.text('strong', who, x + 20, y + 8); x += w + 14 }
    y += high + 24; if (c.date) { s.text('small', `Made on ${day(c.date)}`, PAD, y, SOFT); y += s.height('small') + 14 }
    return s.paint(foot(s, y, c, print), PAPER)
}
const TINTS = [[31, 95, 168], [107, 47, 160], [15, 118, 110], [180, 83, 31], [138, 106, 0], [163, 36, 91]]
function knowledge(s, c, print) {
    const kinds = [...new Set(c.things.map(t => t[0]))], tint = k => TINTS[kinds.indexOf(k) % TINTS.length]
    let y = 24; s.box(0, 0, WIDTH, 14, INK); y = s.block('huge', c.title, PAD, y, 1480); s.text('strong', `Version ${c.version}`, PAD, y); if (c.date) s.text('text', `Made on ${day(c.date)}`, 700, y, SOFT); y += s.height('strong') + 24
    const thing = (i, x, y, h) => { const [k, name] = c.things[i], t = tint(k); s.box(x, y, 520, h, t); s.box(x + 4, y + 4, 512, h - 8, WHITE); s.text('small', k, x + 18, y + 10, t); s.block('strong', name, x + 18, y + 10 + s.height('small'), 484) }
    const lines = i => s.lines('strong', c.things[i][1], 484), used = new Set()
    for (const [a, r, b] of c.statements) {
        used.add(a).add(b); const h = 24 + s.height('small') + Math.max(lines(a), lines(b)) * s.height('strong'), mid = y + (h >> 1); thing(a, PAD, y, h); thing(b, 1020, y, h)
        s.box(580, mid + 14, 425, 5, SOFT); for (let i = 0; i < 16; i++) s.box(1004 - i, mid + 16 - i, 1, 2 * i + 1, SOFT)
        const parts = s.wrap('small', r, 410); let ty = mid + 8 - parts.length * s.height('small'); for (const p of parts) { s.text('small', p, 792 - (s.wide('small', p) >> 1), ty); ty += s.height('small') }
        y += h + 14
    }
    for (let i = 0; i < c.things.length; i++) if (!used.has(i)) { const h = 24 + s.height('small') + lines(i) * s.height('strong'); thing(i, PAD, y, h); y += h + 14 }
    y += 10; if (c.words) { s.text('strong', 'What the words mean', PAD, y); y += s.height('strong') + 6; for (const [w, m] of c.words) y = s.block('small', `${w}: ${m}`, PAD, y, WIDTH - 2 * PAD) + 4; y += 14 }
    if (c.address) y = s.block('small', `The rest is at ${c.address}`, PAD, y, WIDTH - 2 * PAD) + 14
    return s.paint(foot(s, y, c, print), PAPER)
}
function hello(s, c, print) {
    s.box(0, 0, WIDTH, 170, [15, 118, 110]); s.text('large', 'HERE IS MY KEY', PAD, 28, WHITE); s.text('text', 'To try, for now. Do not encrypt anything for it yet', PAD, 98, WHITE)
    let y = 200; s.text('small', 'SAYS THEIR NAME IS', PAD, y, SOFT); y = s.block('huge', c.name, PAD, y + s.height('small'), WIDTH - 2 * PAD) + 16
    s.text('small', 'TO COMPARE, ON A CALL OR FACE TO FACE', PAD, y, SOFT); y += s.height('small') + 4; s.text('strong', c.compare, PAD, y); y += s.height('strong') + 20
    for (const [a, b] of [['The key that encrypts', c.opens], ['Says it was made on', day(c.date)], ...c.mailbox ? [['Mailbox', c.mailbox]] : []]) { s.text('small', a, PAD, y, SOFT); y = s.block('small', b, 420, y, WIDTH - PAD - 420) + 4 }
    y = s.block('small', 'Nothing can open yet what is encrypted for this key. Anybody can send this picture again, so it does not show who sent it to you.', PAD, y + 10, WIDTH - 2 * PAD) + 14
    return s.paint(foot(s, y, {}, print), PAPER)
}
/** What readMessage gave, or { kind, content, key }. Gives a picture. */
export async function drawFront({ kind, content, key }) {
    const sets = await letters(), s = sheet(sets); s.wrap = (n, t, w) => wrap(sets[n], t, w); s.lines = (n, t, w) => wrap(sets[n], t, w).length
    return { label, knowledge, hello }[kind](s, content, await keyName(Uint8Array.from(key.match(/../g), h => parseInt(h, 16))))
}

const CELLS = 160
/** The mean colour of each square, from a part of a picture. It is the same for a large and a small copy. */
function squares({ width, data }, top, height, across, down) {
    const out = new Float64Array(across * down * 3), kx = width / across, ky = height / down
    for (let j = 0; j < down; j++) for (let i = 0; i < across; i++) {
        const y0 = top + j * ky, y1 = y0 + ky, x0 = i * kx, x1 = x0 + kx; let n = 0; const s = [0, 0, 0]
        for (let y = Math.floor(y0); y < y1; y++) for (let x = Math.floor(x0); x < x1; x++) { const w = (Math.min(y + 1, y1) - Math.max(y, y0)) * (Math.min(x + 1, x1) - Math.max(x, x0)), p = (y * width + x) * 4; if (p + 2 >= data.length || w <= 0) continue; n += w; for (let c = 0; c < 3; c++) s[c] += data[p + c] * w }
        for (let c = 0; c < 3; c++) out[(j * across + i) * 3 + c] = s[c] / n
    }
    return out
}
export const LIMIT = 20
/** Is the front of this picture the one that its message draws? { status: 'same' | 'changed' | 'shape', most, places }. 'shape': cut, or with something around it, so the front was not compared.
 *  strip: the height of the strip in the plan. places: squares of 10 plan pixels that differ. */
export function compareFront(picture, front, strip) {
    const whole = front.height + strip, k = picture.width / WIDTH; if (Math.abs(picture.height - whole * k) > 1.5) return { status: 'shape', most: null, places: [] }
    const down = Math.floor(front.height / 10), a = squares(picture, 0, down * 10 * picture.height / whole, CELLS, down), b = squares(front, 0, down * 10, CELLS, down), places = []; let most = 0
    for (let i = 0; i < CELLS * down; i++) { const d = Math.max(...[0, 1, 2].map(c => Math.abs(a[i * 3 + c] - b[i * 3 + c]))); most = Math.max(most, d); if (d > LIMIT) places.push([i % CELLS, i / CELLS | 0]) }
    return { status: places.length ? 'changed' : 'same', most, places }
}
