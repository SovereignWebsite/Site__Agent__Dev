/* build.mjs: a behaviour policy of riskmandate.ai as a picture. A trial for rm-30, not reviewed for security.
 * Copyright 2026 Dinis Cruz. Apache 2.0. Node 22, no packages.
 *   node build.mjs make  SKILL SITE OUT [slug]   makes the picture, and signs once when OUT/<slug>.msg is not there
 *   node build.mjs check SKILL SITE OUT [slug]   makes it again with no key, and compares it and what is inside with the data
 * SKILL: the folder skill/scripts of Send as a picture. SITE: a clone of riskmandate.ai. No slug: every published one.
 * <slug>.msg is the signed message. It is public. The key that signs is made here, used, and never written down. */
import { createHash } from 'node:crypto'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { crc32, deflateRawSync, inflateRawSync } from 'node:zlib'
import path from 'node:path'
import { pathToFileURL } from 'node:url'
const [, , what, skill, site, out, only] = process.argv
if (!['make', 'check'].includes(what) || !out) { console.error('node build.mjs make|check SKILL SITE OUT [slug]'); process.exit(2) }
const lib = f => import(pathToFileURL(path.resolve(skill, 'src', f)))
const { writeMessage, readMessage } = await lib('message.mjs'), { compose, findMessage } = await lib('carrier.mjs'), { drawFront } = await lib('front.mjs'), { toPng, toPixels } = await lib('image.mjs')
const sha = b => createHash('sha256').update(b).digest('hex'), stop = m => { throw new Error(m) }, same2 = (a, b) => a.width === b.width && Buffer.from(a.data).equals(Buffer.from(b.data)), same = (a, b) => JSON.stringify(a) === JSON.stringify(b)
// The behaviour policy, its evidence, the words that it uses, and how to read it. Not the other files of the vault.
export const INSIDE = /^(README|AGENT-BEHAVIOUR-POLICY|MANDATE|GRANT|DELTA|LICENCE-TO-OPERATE|AGENTS|SKILL|LICENCE)\.md$|^vault\.json$|^data\/(grant|mandate|delta|validity)\.json$|^data\/vocabulary\//

/** A ZIP with fixed dates. Its places count from its own start, so its SHA-256 does not depend on the picture in front of it. */
function zip(files) {
    const local = [], central = []; let at = 0
    for (const { name, data } of files) {
        const n = Buffer.from(name), z = deflateRawSync(data, { level: 9 }), h = Buffer.alloc(30), c = Buffer.alloc(46)
        h.writeUInt32LE(0x04034b50); h.writeUInt16LE(20, 4); h.writeUInt16LE(0x800, 6); h.writeUInt16LE(8, 8); h.writeUInt16LE(0x5c21, 12); h.writeUInt32LE(crc32(data), 14); h.writeUInt32LE(z.length, 18); h.writeUInt32LE(data.length, 22); h.writeUInt16LE(n.length, 26)
        c.writeUInt32LE(0x02014b50); c.writeUInt16LE(20, 4); h.copy(c, 6, 4, 28); c.writeUInt32LE(at, 42); local.push(h, n, z); central.push(c, n); at += 30 + n.length + z.length
    }
    const cd = Buffer.concat(central), e = Buffer.alloc(22); e.writeUInt32LE(0x06054b50); e.writeUInt16LE(files.length, 8); e.writeUInt16LE(files.length, 10); e.writeUInt32LE(cd.length, 12); e.writeUInt32LE(at, 16); return Buffer.concat([...local, cd, e])
}
function unzip(b) {
    const e = b.length - 22, files = new Map(); if (e < 0 || b.readUInt32LE(e) !== 0x06054b50) stop('no ZIP'); let p = b.readUInt32LE(e + 16)
    for (let i = b.readUInt16LE(e + 10); i--;) { const n = b.readUInt16LE(p + 28), at = b.readUInt32LE(p + 42), from = at + 30 + n, name = b.toString('utf8', p + 46, p + 46 + n), data = inflateRawSync(b.subarray(from, from + b.readUInt32LE(p + 20))); if (crc32(data) !== b.readUInt32LE(p + 16)) stop(`${name} is damaged`); files.set(name, data); p += 46 + n } return files
}
const pngEnd = b => { let p = 8; for (;;) { if (p + 12 > b.length) stop('no end of the PNG'); const t = b.toString('latin1', p + 4, p + 8); p += 12 + b.readUInt32BE(p); if (t === 'IEND') return p } }
/** excess is the grant without what is wanted, and so on, as abp.delta/v1 says. */
function delta(grant, mandate) {
    const has = grant.grant.map(r => r.capability), want = mandate.want.map(w => w.capability ?? w), wall = new Set(grant.grant.filter(r => r.barrier === 'boundary').map(r => r.capability)), excess = has.filter(c => !want.includes(c))
    return { excess, aligned: has.filter(c => want.includes(c)), unbounded_excess: excess.filter(c => !wall.has(c)), shortfall: want.filter(c => !has.includes(c)) }
}
function source(v) {
    const d = path.join(site, 'site/vaults', v.slug), read = n => readFileSync(path.join(d, n)), J = n => JSON.parse(read(n)), all = namesIn(readFileSync(path.join(d, 'dist', `${v.slug}.zip`))), names = all.filter(n => INSIDE.test(n)).sort(), files = [...names.map(name => ({ name, data: read(name) })), { name: 'WHERE-THE-REST-IS.txt', data: Buffer.from(rest(v, all.filter(n => !INSIDE.test(n)).sort())) }]
    const grant = J('data/grant.json'), mandate = J('data/mandate.json'), said = J('data/delta.json'), d2 = delta(grant, mandate)
    for (const k of Object.keys(d2)) if (!same(d2[k], said[k])) stop(`${v.slug}: ${k} in delta.json is not what the grant and the mandate give`)
    return { files, d: d2, n: grant.grant.length, zip: zip(files), at: J('vault.json').as_at }
}
/** The names in the ZIP that the site makes: they say which files belong to a vault. */
function namesIn(b) { const e = b.length - 22, names = []; let p = b.readUInt32LE(e + 16); for (let i = b.readUInt16LE(e + 10); i--;) { const n = b.readUInt16LE(p + 28); names.push(b.toString('utf8', p + 46, p + 46 + n)); p += 46 + n + b.readUInt16LE(p + 30) + b.readUInt16LE(p + 32) } return names }
const rest = (v, left) => `This is a part of the record of a behaviour policy. The whole record, with its history, is at
https://riskmandate.ai/abp-vault-${v.slug}.html

The files here are copies, and the page is the source. A file here can name one of these, which are only there:
${left.map(n => '- ' + n).join('\n')}
`
const words = (v, s) => ({ title: `TRIAL. ${v.app}`.slice(0, 60), class: 'public', version: 'trial', for: ['Nobody yet: a test of the program'], from: 'RiskMandate, a trial', note: `It can do ${s.n}. Asked for: ${s.d.aligned.length}. Not asked for: ${s.d.excess.length}. No boundary: ${s.d.unbounded_excess.length}.`, date: s.at, file: sha(s.zip) })
const picture = async (msg, z) => { const m = await readMessage(msg); return Buffer.concat([toPng(compose(await drawFront(m), msg)), z]) }

mkdirSync(out, { recursive: true }); let bad = 0
for (const v of JSON.parse(readFileSync(path.join(site, 'site/vaults/index.json'))).vaults.filter(v => v.vid && v.key && (!only || v.slug === only))) {
    try {
        const s = source(v), content = words(v, s), f = n => path.join(out, v.slug + n)
        if (what === 'make') {
            if (existsSync(f('.msg'))) { if (!same((await readMessage(new Uint8Array(readFileSync(f('.msg'))))).content, content)) stop('the data changed since it was signed: it has to be signed again') }
            else writeFileSync(f('.msg'), (await writeMessage({ kind: 'label', content, key: await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign', 'verify']) })).bytes)
            const p = await picture(new Uint8Array(readFileSync(f('.msg'))), s.zip); writeFileSync(f('.png'), p); console.log(`${v.slug}: ${p.length} bytes (picture ${p.length - s.zip.length}, ZIP ${s.zip.length}) ${sha(p)}`)
        } else {
            const p = readFileSync(f('.png')), end = pngEnd(p), z = p.subarray(end), m = await readMessage(findMessage(toPixels(p.subarray(0, end)))), inside = unzip(z)
            if (sha(z) !== m.content.file) stop('the ZIP is not the one that the label names')
            if (!same(m.content, content)) stop('the label does not say what the data says')
            if (!same([...inside.keys()], s.files.map(x => x.name))) stop('the list of files differs')
            for (const x of s.files) if (!inside.get(x.name).equals(x.data)) stop(`${x.name} is not the one of the site`)
            const again = await picture(new Uint8Array(readFileSync(f('.msg'))), s.zip)          // another zlib packs the same dots in another way
            if (!again.equals(p)) stop(same2(toPixels(again.subarray(0, pngEnd(again))), toPixels(p.subarray(0, end))) ? 'made again, it has the same dots and other bytes: another version of Node?' : 'made again, it is another picture')
            console.log(`${v.slug}: the same`)
        }
    } catch (e) { bad++; console.log(`${v.slug}: NOT GOOD: ${e.message}`) }
}
process.exit(bad ? 1 : 0)
