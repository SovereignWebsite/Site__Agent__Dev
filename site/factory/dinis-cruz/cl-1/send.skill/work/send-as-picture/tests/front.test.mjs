import test from 'node:test'
import assert from 'node:assert/strict'
import jpeg from '../skill/scripts/vendor/jpeg-js/index.js'
import { writeMessage, readMessage } from '../skill/scripts/src/message.mjs'
import { compose } from '../skill/scripts/src/carrier.mjs'
import { drawFront } from '../skill/scripts/src/front.mjs'
import { checkPicture } from '../skill/scripts/src/check.mjs'
import { toPixels } from '../skill/scripts/src/image.mjs'
import { newKey, smaller, cut, LABEL, GRAPH } from './help.mjs'
const key = await newKey(), copy = (p, w, q) => toPixels(jpeg.encode(smaller(p, w), q).data)
const make = async (kind, content) => { const w = await writeMessage({ kind, content, key }), m = await readMessage(w.bytes); return { ...w, m, picture: compose(await drawFront(m), w.bytes) } }
const L = await make('label', LABEL), G = await make('knowledge', GRAPH)

test('the picture and its small JPEG copies have the same front', async () => {
    for (const x of [L, G]) { assert.equal((await checkPicture(x.picture)).warning, null); for (const [w, q] of [[1600, 60], [1080, 40], [800, 60], [640, 40]]) { const r = await checkPicture(copy(x.picture, w, q)); assert.equal(r.warning, null, `${w} ${q}`); assert.equal(r.id, x.id) } }
})
test('a front with other words is found, also in a small copy', async () => {
    for (const change of [{ class: 'public' }, { version: '1.8' }, { version: '1.1' }, { title: 'Budget 2028' }, { until: '2027-01-30' }, { for: ['Ana', 'Eva'] }, { from: 'Pine Street Lab' }]) {
        const p = compose(await drawFront({ ...L.m, content: { ...LABEL, ...change } }), L.bytes)
        for (const r of [await checkPicture(p), await checkPicture(copy(p, 800, 60))]) { assert.equal(r.warning, 'changed', JSON.stringify(change)); assert.deepEqual(r.content, LABEL) }
    }
})
test('known limit: a comma that became a full stop gives no warning, and what is drawn again has the signed one', async () => {
    const p = compose(await drawFront({ ...L.m, content: { ...LABEL, note: LABEL.note.replace(',', '.') } }), L.bytes), r = await checkPicture(p); assert.equal(r.warning, null); assert.equal(r.content.note, LABEL.note); assert.ok(Buffer.from(r.drawn.data).equals(Buffer.from((await drawFront(L.m)).data)))
})
test('a cut picture still gives its message, and says that the front was not compared', async () => { const r = await checkPicture(cut(L.picture, 0, 200, 1600, L.picture.height - 200)); assert.equal(r.warning, 'shape'); assert.deepEqual(r.content, LABEL) })
test("a front from another person's key is found", async () => { const other = await newKey(), w = await writeMessage({ kind: 'label', content: LABEL, key: other }), p = compose(await drawFront(L.m), w.bytes); assert.equal((await checkPicture(p)).warning, 'changed') })
test('every field changes the front', async () => {
    const h = 'ab'.repeat(32), more = [['label', LABEL, { note: 'x', class: 'internal', from: 'x', file: h, previous: h, related: [h], date: '2026-12-28' }], ['knowledge', GRAPH, { version: '2', date: '2026-12-27', address: 'https://example.com/x', words: [['has a', 'x']], previous: h, related: [h, h], things: [...GRAPH.things, ['x', 'alone']], statements: [[0, 'is not', 1], [2, 'has a', 1]] }]]
    for (const [kind, base, all] of more) { const m = { kind, key: L.m.key }, a = await drawFront({ ...m, content: base }); for (const [k, v] of Object.entries(all)) { const b = await drawFront({ ...m, content: { ...base, [k]: v } }); assert.ok(a.height !== b.height || !Buffer.from(a.data).equals(Buffer.from(b.data)), k) } }
})
test('the longest content still fits, with nothing left out', async () => {
    const W = n => 'W'.repeat(n); await drawFront({ kind: 'label', key: L.m.key, content: { ...LABEL, title: W(60), note: W(100), version: W(12), from: W(40), for: Array(8).fill(W(40)), until: '2027-09-30' } })
    await drawFront({ kind: 'knowledge', key: L.m.key, content: { title: W(60), version: W(12), date: '2026-09-30', things: Array(14).fill([W(18), W(48)]), statements: Array(10).fill([0, W(26), 13]), words: [[W(26), W(140)]], address: 'https://' + W(192) } })
})
test('letters that cannot be drawn are refused by name, and never shown as empty boxes', async () => {
    await assert.rejects(drawFront({ ...L.m, content: { ...LABEL, title: 'Бюджет' } }), /U\+0411/); await drawFront({ ...L.m, content: { ...LABEL, title: 'Orçamento Łódź ñ €' } })
    const w = await writeMessage({ kind: 'label', content: { ...LABEL, title: 'Бюджет' }, key }); assert.equal((await checkPicture(compose(await drawFront(L.m), w.bytes))).warning, 'letters')
})
