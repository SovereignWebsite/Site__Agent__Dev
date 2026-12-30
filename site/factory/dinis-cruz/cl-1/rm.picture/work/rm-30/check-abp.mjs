/* check-abp.mjs: is this JSON in the form that kind-9.md asks for? node check-abp.mjs FILE...
 * Copyright 2026 Dinis Cruz. Apache 2.0. No packages. It checks the form, and not if a word of it is true. */
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'
const W = JSON.parse(readFileSync(new URL('./words-1.json', import.meta.url)))
const text = (v, most) => typeof v === 'string' && v.length > 0 && v.length <= most && v === v.normalize('NFC') && !/[\p{Cc}\p{Cf}\u2028\u2029\u2013\u2014]/u.test(v)
const one = list => v => list.includes(v), date = v => typeof v === 'string' && /^\d{4}-\d\d-\d\d$/.test(v) && new Date(v + 'T00:00Z').toJSON()?.slice(0, 10) === v, hash = v => typeof v === 'string' && /^[0-9a-f]{64}$/.test(v)
const t = n => v => text(v, n), list = (least, most, each) => v => Array.isArray(v) && v.length >= least && v.length <= most && v.every(each), cap = one(W.capabilities)
const object = (need, may) => v => v !== null && typeof v === 'object' && !Array.isArray(v) && Object.keys(need).every(k => Object.hasOwn(v, k)) && Object.keys(v).every(k => Object.hasOwn(need, k) ? need[k](v[k]) : Object.hasOwn(may, k) && may[k](v[k]))
const row = object({ capability: cap, say: t(120), asks: one(W.asks), barrier: one(W.barriers), evidence: one(W.evidence), asked: one(W.asked) }, { by: t(80), allowed_by: t(60), take_back: t(100), limit_wanted: t(100) })
const NEED = { schema: v => v === 'picture.abp/1', words: v => v === W.words, title: t(60), shape: t(80), version: t(12), status: one(W.status), as_at: date, from: t(40), headline: t(100), switch: object({ where: t(100), what: t(100) }, {}), vocabulary: t(12), rows: list(1, 23, row), source: v => text(v, 200) && /^https:\/\/[^\s@]+$/.test(v) }
const MAY = { sentence: t(200), checked: date, not_known: list(1, 22, cap), cannot_do: list(1, 22, cap), open: list(1, 4, t(140)), missing: list(1, 8, object({ capability: cap, say: t(120) }, {})), cannot: list(1, 8, object({ say: t(120), by: t(80) }, {})), file: hash, previous: hash, related: list(1, 5, hash) }
/** What is wrong, as a list of sentences. An empty list: the form is right. */
export function problems(d) {
    if (d === null || typeof d !== 'object' || Array.isArray(d)) return ['It is not an object.']
    const bad = []
    for (const k of Object.keys(NEED)) if (!Object.hasOwn(d, k)) bad.push(`${k} is missing.`)
    for (const [k, v] of Object.entries(d)) { const rule = Object.hasOwn(NEED, k) ? NEED[k] : Object.hasOwn(MAY, k) ? MAY[k] : null; if (!rule) bad.push(`${k} is not a field.`); else if (!rule(v)) bad.push(`${k} is not in the right form.`) }
    if (bad.length) return bad
    for (const r of d.rows) { const named = ['setting', 'boundary'].includes(r.barrier); if (named !== Object.hasOwn(r, 'by')) bad.push(`${r.capability}: by has to be there with a setting or a boundary, and only then.`); if (!W.fits[r.barrier].includes(r.asks)) bad.push(`${r.capability}: asks ${r.asks} and barrier ${r.barrier} do not go together.`); if (Object.hasOwn(r, 'take_back') && !Object.hasOwn(r, 'allowed_by')) bad.push(`${r.capability}: take_back needs allowed_by.`) }
    if (d.missing?.some(m => m.capability === 'send.endpoint.allowed') && d.rows.some(r => r.capability === 'send.endpoint.world')) bad.push('send.endpoint.allowed: it reaches every address, so these too. The wish goes in limit_wanted of send.endpoint.world.')
    const all = [...d.rows.map(r => r.capability), ...(d.missing ?? []).map(m => m.capability), ...d.cannot_do ?? [], ...d.not_known ?? []]
    for (const c of W.capabilities) { const n = all.filter(x => x === c).length; if (n !== 1) bad.push(`${c} stands in ${n || 'no'} list${n > 1 ? 's' : ''}, and has to stand in one.`) }
    return bad
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    let wrong = 0; for (const f of process.argv.slice(2)) { const bad = problems(JSON.parse(readFileSync(f))); wrong += bad.length; console.log(`${f}: ${bad.length ? bad.join(' ') : 'the form is right'}`) } process.exit(wrong ? 1 : 0)
}
