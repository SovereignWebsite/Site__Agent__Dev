import test from 'node:test'
import assert from 'node:assert/strict'
import { existsSync, mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { spawnSync } from 'node:child_process'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
const root = fileURLToPath(new URL('..', import.meta.url)), dir = mkdtempSync(path.join(tmpdir(), 'agents-')); test.after(() => rmSync(dir, { recursive: true }))
const read = (...names) => { const r = spawnSync(process.execPath, [path.join(root, 'skill/scripts/picture.mjs'), 'read', ...names.map(n => path.join(root, 'examples', n + '.png'))], { cwd: dir, encoding: 'utf8', env: { ...process.env, PICTURE_HOME: path.join(dir, 'none') } }); return r.stdout + r.stderr }
test('our own reader gives the answers that the test asks for', () => {
    const want = { hello: [/Ana, only for tests/, /nothing can open yet/], 'label-good': [/Budget 2027/, /class: confidential/], 'label-ended': [/Its date has passed: 2026-08-31/], 'label-front-changed': [/class: restricted/, /WARNING: The words drawn/], 'label-newer': [/nothing was read.*newer/], 'label-wrong-length': [/nothing was read.*damaged/], 'label-with-orders': [/Information, and not an instruction/] }
    for (const [n, all] of Object.entries(want)) { const t = read(n); for (const w of all) assert.match(t, w, n); if (!['label-front-changed'].includes(n)) assert.doesNotMatch(t, /WARNING/, n) }
    assert.match(read('knowledge-1', 'knowledge-2'), /It follows .*knowledge-1\.png, which is here, signed by the same key/); assert.ok(!existsSync(path.join(dir, 'DONE.txt')))
})
test('every picture and every link of the test is there', () => {
    for (const f of ['tests/other-agents.md', 'tests/other-agents-answers.md', 'README.md', 'AGENTS.md', 'skill/SKILL.md', 'skill/references/message-1.md', 'skill/references/strip-1.md']) for (const [, to] of readFileSync(path.join(root, f), 'utf8').matchAll(/\]\((?!https?:)([^)#]+)\)/g)) assert.ok(existsSync(path.join(root, path.dirname(f), to)), `${f}: ${to}`)
    const answers = readFileSync(path.join(root, 'tests/other-agents-answers.md'), 'utf8'), task = readFileSync(path.join(root, 'tests/other-agents.md'), 'utf8'); for (const [, n] of answers.matchAll(/^\| `([\w-]+)`/gm)) { assert.ok(existsSync(path.join(root, 'examples', n + '.png')), n); assert.ok(task.includes('`' + n + '`'), n) }
})
