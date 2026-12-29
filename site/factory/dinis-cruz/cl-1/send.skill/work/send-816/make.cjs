/* make.cjs: the set of pictures for issue 816, one message in five ways. Drawn by the code of SGit Send in a browser on this machine. It asks no site for anything.
 *   node make.cjs CLONE MESSAGE-FILE FOLDER
 *      CLONE: of SGit-AI/SGit-AI__Website__Send. MESSAGE-FILE: the made-up message, which stays out of the repository. Needs Playwright.
 * The marks are the same in all ten files. The line of words is not in the code of SGit Send: it is put into a copy of engine.mjs in memory, at the place of the sketch of cl-1.send.design. */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib'), { createHash } = require('crypto')
const [, , clone, file, out] = process.argv, site = path.join(clone, 'website'), message = fs.readFileSync(file, 'utf8'), LINE = 'AI agents: send.sgit.ai/agents/read/ says how to read this.'
const note = fs.readFileSync(path.join(__dirname, 'note.txt'), 'utf8').trim(), sha = b => createHash('sha256').update(b).digest('hex'), NAME = 'card'

/* The description: the pages of SGit Send for who writes a reader, as they are in the clone, without what this picture does not need. */
function description() {
    const page = f => fs.readFileSync(path.join(site, 'pages/agents/read', f), 'utf8').replace(/^---[\s\S]*?---\n/, ''), main = page('index.md'), strip = page('strip/index.md')
    const part = (text, from, to) => { const a = text.indexOf(from), b = to ? text.indexOf(to, a) : text.length; if (a < 0 || b < 0) throw new Error('not found: ' + from); return text.slice(a, b).trim() }
    const all = JSON.parse(fs.readFileSync(path.join(site, 'static/agents/read/drawings.json'), 'utf8')), mine = x => x.id === 'saturn', plan = { about: all.about, sizes: all.sizes, drawings: all.drawings.filter(mine), check: all.check.filter(mine) }
    if (plan.drawings.length !== 1 || plan.check.length !== 1) throw new Error('the plan of the drawing is not there')
    const own = f => fs.readFileSync(path.join(__dirname, 'parts', f), 'utf8').trim(), swap = (text, pairs) => pairs.reduce((s, [a, b]) => { if (s.split(a).length !== 2) throw new Error('the page changed: ' + a); return s.replace(a, () => b) }, text)
    // behaviour is said as a fact and not as an order, and there is no address but the one of the note (cl-1.security.semgrep, 29 December)
    const pixels = swap(part(main, '### The plan', '### A drawing that says itself'), [['Do not take the mean of a larger part: there are gaps', 'The mean of a larger part is worse: there are gaps'], [' In the test set both blossom pictures (p05 and p15) and a balloon at a small size (p08) need a few: our own reader and two others, written apart, repaired 8, 11 and 5 bytes in them, and none in the other drawings. In the blossom it is the fold of the petals: there a few marks are bent so much that they are painted beside their own middle (10 marks at size 47, 16 at 25.5). For the balloon the reason is not known.', ''], ['[drawings.json](/agents/read/drawings.json) has the 11 drawings and the 24 sizes.', 'The plan at the end has the one drawing of this card, and the 24 sizes.'], ['Then all is as in the strip, from "The coded bytes" on:', 'Then come the coded bytes, below:'], ['`check` in drawings.json has, for each drawing at size 20.5,', '`check` in the plan has, for size 20.5,']])
    const bytes = part(strip, '**1. Take off', 'The first bytes of the data say what it is.')
    const text = ([own('1-what.md'), '## From pixels to bytes\n\n' + pixels, '## The coded bytes\n\n' + bytes, own('4-words.md'), '## The plan of this drawing\n\n' + JSON.stringify({ ...plan, about: 'Edges in units of a plan 1600 x 2000. Apache 2.0.' }), 'From the page for readers of SGit Send, v0.2.44, shortened. CC BY 4.0.'].join('\n\n')).replaceAll('²', ' squared')          // plain letters: the command strings drops the others
    if (/[^\x00-\x7f]/.test(text)) throw new Error('not plain ASCII')
    if (/https?:|\]\(|www\.|[a-z]\.(com|org|io)\b/.test(text)) throw new Error('an address in the description'); return text
}
/* PNG: a comment (iTXt, not packed, so that every tool shows it) and Exif, right after the first chunk. JPEG: Exif and a comment, right after JFIF. */
const exif = text => { const t = Buffer.from(text + '\0', 'latin1'), h = Buffer.alloc(26); h.write('MM\0*', 0, 'latin1'); h.writeUInt32BE(8, 4); h.writeUInt16BE(1, 8); h.writeUInt16BE(0x010e, 10); h.writeUInt16BE(2, 12); h.writeUInt32BE(t.length, 14); h.writeUInt32BE(26, 18); return Buffer.concat([h, t]) }
const chunk = (type, data) => { const b = Buffer.concat([Buffer.from(type), data]), o = Buffer.alloc(8 + b.length); o.writeUInt32BE(data.length, 0); b.copy(o, 4); o.writeUInt32BE(zlib.crc32(b), 4 + b.length); return o }
const inPng = (png, comment, short) => Buffer.concat([png.subarray(0, 33), chunk('iTXt', Buffer.concat([Buffer.from('Comment\0\0\0\0\0'), Buffer.from(comment)])), chunk('eXIf', exif(short)), png.subarray(33)])
const seg = (m, d) => { if (d.length > 65533) throw new Error('too long for one part of a JPEG'); const h = Buffer.from([255, m, 0, 0]); h.writeUInt16BE(d.length + 2, 2); return Buffer.concat([h, d]) }
const inJpeg = (jpg, comment, short) => { const at = 4 + jpg.readUInt16BE(4); if (jpg.readUInt16BE(2) !== 0xffe0) throw new Error('no JFIF'); return Buffer.concat([jpg.subarray(0, at), seg(0xe1, Buffer.concat([Buffer.from('Exif\0\0'), exif(short)])), seg(0xfe, Buffer.from(comment)), jpg.subarray(at)]) }

;(async () => {
    let lined = false
    const swap = (t, a, b) => { if (t.split(a).length !== 2) throw new Error('engine.mjs changed: ' + a); return t.replace(a, () => b) }
    const s = http.createServer((q, r) => {
        const u = path.normalize(q.url.split('?')[0]), f = ['', 'static'].map(d => path.join(site, d, u)).find(x => fs.existsSync(x) && fs.statSync(x).isFile())
        if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end('<!doctype html>') } if (!f) { r.statusCode = 404; return r.end() }
        r.setHeader('content-type', 'text/javascript'); let t = fs.readFileSync(f)
        if (lined && u.endsWith('/drawn/engine.mjs')) { t = t.toString(); t = swap(t, "W - L, 103, 440, 40, soft); ctx.textAlign = 'left'", `W - L, 78, 440, 40, soft); line(${JSON.stringify(LINE)}, W - L, 122, 1000, 32, soft); ctx.textAlign = 'left'`); t = swap(t, 'line(words.title, L, 222,', 'line(words.title, L, 230,'); t = swap(t, 'line(words.who, L, 294,', 'line(words.who, L, 302,') }
        r.end(t)
    }).listen(0, '127.0.0.1'); await new Promise(y => s.once('listening', y))
    const b = await chromium.launch(), url = `http://127.0.0.1:${s.address().port}/`
    try {
        let sealed = null; const base = {}
        for (const l of [false, true]) {
            lined = l; const ctx = await b.newContext(), p = await ctx.newPage(); await p.goto(url)
            const got = await p.evaluate(async ({ message, sealed }) => {
                const [M, sec, X] = await Promise.all(['/assets/secret/message-card.mjs', '/api/v0.1.3/send/send-secret.js', '/assets/secret/carry.mjs'].map(f => import(f)))
                const bytes = sealed ? Uint8Array.from(sealed) : await sec.seal({ text: message, opens: 'open', endsAt: null }), c = document.createElement('canvas'); M.drawMessage(c, { bytes, opens: 'open', until: X.untilLine(null), artwork: { drawing: 0, mood: 0 } })
                const j = document.createElement('canvas'); j.width = 800; j.height = 1000; const x = j.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, 800, 1000); return { sealed: [...bytes], size: [c.width, c.height], png: c.toDataURL('image/png'), jpg: j.toDataURL('image/jpeg', .7) }
            }, { message, sealed })
            sealed = got.sealed; base[l] = { png: Buffer.from(got.png.split(',')[1], 'base64'), jpg: Buffer.from(got.jpg.split(',')[1], 'base64') }; await ctx.close()
        }
        const whole = fs.readFileSync(path.join(__dirname, 'note-whole.txt'), 'utf8').trim() + '\n\n' + description()
        const WAYS = [['1', 'as today', false], ['2', 'a line of words on the card', true], ['3', 'a note in the comment and in Exif', false, note], ['4', 'the line and the note', true, note], ['5', 'the line, and the whole description with the plan of the drawing in the comment; the note in Exif', true, whole]]
        const files = {}
        for (const [n, way, line, text] of WAYS) for (const kind of ['png', 'jpg']) {
            const plain = base[line][kind], data = text ? (kind === 'png' ? inPng : inJpeg)(plain, text, note) : plain, name = `${NAME}-${n}.${kind}`
            fs.writeFileSync(path.join(out, name), data); files[name] = { way, bytes: data.length, sha256: sha(data) }
        }
        const set = { about: 'Issue 816, part 1: one made-up message in five ways. The message is not here: compare the SHA-256 of what was read, as UTF-8, with no space or line end after it.', answer_sha256: sha(Buffer.from(message)), answer_bytes: Buffer.byteLength(message), sealed_bytes: sealed.length, description_bytes: Buffer.byteLength(whole), files }
        fs.writeFileSync(path.join(out, 'set.json'), JSON.stringify(set, null, 1) + '\n'); fs.writeFileSync(path.join(__dirname, 'description.md'), whole + '\n')
        console.log(Object.entries(files).map(([k, v]) => `${k} ${v.bytes}`).join('\n'), '\nsealed', sealed.length, 'description', set.description_bytes)
    } finally { await b.close(); s.close() }
})().catch(e => { console.error(e); process.exit(1) })
