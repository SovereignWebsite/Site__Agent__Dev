/* test.mjs: SKILL=<skill/scripts of Send as a picture> SITE=<clone of riskmandate.ai> node --test test.mjs
 * Copyright 2026 Dinis Cruz. Apache 2.0. It writes only in a folder of its own under the system's temporary folder. */
import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { copyFileSync, cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { problems } from './check-abp.mjs'
const here = path.dirname(fileURLToPath(import.meta.url)), { SKILL, SITE } = process.env, G = 'claude-gmail-connector', O = 'dropbox-mcp', T = mkdtempSync(path.join(tmpdir(), 'rm-30-')), at = (...p) => path.join(T, ...p)
test.after(() => rmSync(T, { recursive: true, force: true }))
const run = (what, site, out, ...slug) => { const r = spawnSync(process.execPath, [path.join(here, 'build.mjs'), what, SKILL, site, out, ...slug], { encoding: 'utf8' }); return { ok: r.status === 0, said: r.stdout + r.stderr } }
const end = b => b.indexOf('IEND', 0, 'latin1') + 8
const json = n => JSON.parse(readFileSync(path.join(here, n)))
const site = (name, change) => { mkdirSync(at(name, 'site/vaults'), { recursive: true }); copyFileSync(path.join(SITE, 'site/vaults/index.json'), at(name, 'site/vaults/index.json')); cpSync(path.join(SITE, 'site/vaults', G), at(name, 'site/vaults', G), { recursive: true }); change(at(name, 'site/vaults', G, 'data')); return at(name) }
const edit = (f, change) => { const d = JSON.parse(readFileSync(f)); change(d); writeFileSync(f, JSON.stringify(d)) }
const pictures = { skip: SKILL && SITE ? false : 'SKILL and SITE are not set' }
test('the pictures', pictures, async t => {
    const first = run('make', SITE, at('a')); assert.ok(first.ok, first.said)
    await t.test('made again with no key, they have the same bytes', () => { mkdirSync(at('b')); for (const f of readdirSync(at('a')).filter(f => f.endsWith('.msg'))) copyFileSync(at('a', f), at('b', f)); assert.ok(run('make', SITE, at('b')).ok); for (const f of readdirSync(at('a'))) assert.ok(readFileSync(at('a', f)).equals(readFileSync(at('b', f))), f) })
    await t.test('the check is content with them', () => assert.ok(run('check', SITE, at('a')).ok))
    await t.test('Odoo has no vault yet, and stays out', () => assert.ok(!first.said.includes('odoo')))
    const refuses = (name, said, change) => t.test(name, () => { const d = at(name.replace(/\W+/g, '-')); mkdirSync(d); copyFileSync(at('a', G + '.msg'), path.join(d, G + '.msg')); writeFileSync(path.join(d, G + '.png'), change(readFileSync(at('a', G + '.png')), readFileSync(at('a', O + '.png')))); const r = run('check', SITE, d, G); assert.ok(!r.ok); assert.match(r.said, said) })
    await refuses('it finds another ZIP', /not the one that the label names/, (g, o) => Buffer.concat([g.subarray(0, end(g)), o.subarray(end(o))]))
    await refuses('it finds the picture of another agent', /does not say what the data says/, (g, o) => o)
    await refuses('it finds one changed bit in the ZIP', /NOT GOOD/, g => { const b = Buffer.from(g); b[end(g) + 500] ^= 1; return b })
    await refuses('it finds a ZIP that is gone', /NOT GOOD/, g => g.subarray(0, end(g)))
    await t.test('it finds a changed row, and does not sign again by itself', () => { const s = site('row', d => edit(path.join(d, 'grant.json'), g => { g.grant[0].note = 'changed' })); assert.ok(!run('check', s, at('a'), G).ok); const r = run('make', s, at('a'), G); assert.ok(!r.ok); assert.match(r.said, /signed again/) })
    await t.test('it finds a count that the rows do not give', () => { const r = run('check', site('count', d => edit(path.join(d, 'delta.json'), x => { x.excess.pop() })), at('a'), G); assert.ok(!r.ok); assert.match(r.said, /not what the grant and the mandate give/) })
})
test('the form of kind 9', async t => {
    const gmail = () => json(`kind-9__${G}.json`)
    for (const f of readdirSync(here).filter(f => f.startsWith('kind-9__'))) await t.test(f, () => assert.deepEqual(problems(json(f)), []))
    const wrong = (name, change) => t.test('refused: ' + name, () => { const d = gmail(); change(d); assert.notDeepEqual(problems(d), []) })
    await wrong('a name that nobody accounts for', d => d.not_known.pop())
    await wrong('a name in two lists', d => d.not_known.push(d.rows[0].capability))
    await wrong('a name that does not exist', d => { d.not_known[0] = 'read.mind.world' })
    await wrong('a score', d => { d.score = 7 })
    await wrong('a row that does not say who is asked', d => { delete d.rows[1].asks })
    await wrong('a word for asks that is not in the list', d => { d.rows[1].asks = 'sometimes' })
    await wrong('asking each time as a barrier, as it was for a moment', d => { d.rows[1].barrier = 'asks-each-time' })
    await wrong('a boundary in a row, when it does not ask each time', d => { d.rows[1].barrier = 'boundary' })
    await wrong('nothing in the way, and still a question', d => { d.rows[0].asks = 'until-you-say' })
    await wrong('a switch of its own account that asks each time', d => { d.rows[1].asks = 'each-time' })
    await wrong('a question each time, and not who holds it', d => { Object.assign(d.rows[1], { asks: 'each-time', barrier: 'boundary' }); delete d.rows[1].by })
    await t.test('a boundary that holds the question may stand in a row', () => { const d = gmail(); Object.assign(d.rows[1], { asks: 'each-time', barrier: 'boundary' }); assert.deepEqual(problems(d), []) })
    const issues = path.join(here, '../..'), data = readdirSync(issues).filter(n => /^rm-\d+$/.test(n)).flatMap(n => existsSync(path.join(issues, n, 'work')) ? readdirSync(path.join(issues, n, 'work'), { recursive: true }).filter(f => /^picture-data.*\.json$/.test(path.basename(f))).map(f => path.join(issues, n, 'work', f)) : [])
    for (const f of data) await t.test('the data of ' + path.relative(issues, f), () => assert.deepEqual(problems(JSON.parse(readFileSync(f))), []))
    await t.test('a wish for a limit may stand in a row', () => { const d = gmail(); d.rows[1].limit_wanted = 'only to people that you name'; assert.deepEqual(problems(d), []) })
    await wrong('a wish that is too long', d => { d.rows[1].limit_wanted = 'x'.repeat(101) })
    await wrong('a wish for a list of addresses, as a thing that it can not do', d => { d.rows.push({ ...d.rows[0], capability: 'send.endpoint.world' }); d.not_known = d.not_known.filter(c => !c.startsWith('send.endpoint')); d.missing = [{ capability: 'send.endpoint.allowed', say: 'Reach only these' }] })
    await wrong('a headline that is too long', d => { d.headline = 'x'.repeat(101) })
    await wrong('a setting that is not named', d => { delete d.rows[1].by })
    await wrong('a word for the barrier that is not in the list', d => { d.rows[0].barrier = 'high' })
    await wrong('a long dash', d => { d.sentence = 'It can \u2014 and nobody asked.' })
    await wrong('an address that is not https', d => { d.source = 'http://riskmandate.ai/' })
    await wrong('a switch that does not say where and what', d => { delete d.switch.where })
    await wrong('a later set of words', d => { d.words = 2 })
})
