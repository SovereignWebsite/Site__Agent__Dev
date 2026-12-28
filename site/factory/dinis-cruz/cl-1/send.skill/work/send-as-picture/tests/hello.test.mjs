import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, readFileSync, rmSync, statSync } from 'node:fs'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import jpeg from '../skill/scripts/vendor/jpeg-js/index.js'
import { writeHello, readHello } from '../skill/scripts/src/hello.mjs'
import { compose } from '../skill/scripts/src/carrier.mjs'
import { drawFront } from '../skill/scripts/src/front.mjs'
import { checkPicture } from '../skill/scripts/src/check.mjs'
import { toPixels, toPng } from '../skill/scripts/src/image.mjs'
import { newKey, smaller, subtle } from './help.mjs'
const signing = await newKey(), rsa = await subtle.generateKey({ name: 'RSA-OAEP', hash: 'SHA-256', modulusLength: 4096, publicExponent: Uint8Array.of(1, 0, 1) }, true, ['encrypt', 'decrypt'])
const bytes = await writeHello({ encryptKey: rsa.publicKey, signing, name: 'Ana' }), m = await readHello(bytes), picture = compose(await drawFront(m), bytes)

test('a hello goes in and comes out, also as a small JPEG copy', async () => {
    for (const p of [picture, ...[1280, 800, 640].map(w => toPixels(jpeg.encode(smaller(picture, w), 60).data))]) { const r = await checkPicture(p); assert.equal(r.kind, 'hello'); assert.equal(r.content.name, 'Ana'); assert.equal(r.warning, null); assert.equal(r.id, m.id) }
})
test('one changed byte in a hundred places is refused', async () => { for (let i = 5; i < bytes.length; i += Math.ceil(bytes.length / 100)) { const c = bytes.slice(); c[i] ^= 1; await assert.rejects(readHello(c), { name: 'CardError' }, `byte ${i}`) } })
test("another name on the front is a warning, and somebody else's signing key makes another text to compare", async () => {
    assert.equal((await checkPicture(compose(await drawFront({ ...m, content: { ...m.content, name: 'Eva' } }), bytes))).warning, 'changed')
    const mal = await readHello(await writeHello({ encryptKey: rsa.publicKey, signing: await newKey(), name: 'Ana' })); assert.equal(mal.content.opens, m.content.opens); assert.notEqual(mal.content.compare, m.content.compare)
})
test('other pictures of SGit Send are named, and a private key gets its warning', async () => {
    for (const [mark, say] of [['letter.', /a letter, of SGit Send/], ['answer.', /send\.sgit\.ai\/open/], ['private.', /PRIVATE key/]]) await assert.rejects(checkPicture(compose(await drawFront(m), new Uint8Array(Buffer.from(mark + 'x'.repeat(200))))), e => (assert.match(e.message, say), true))
})
test('the command: the same persona signs both, and the keys stay at home', () => {
    const dir = mkdtempSync(path.join(tmpdir(), 'hello-')), program = fileURLToPath(new URL('../skill/scripts/picture.mjs', import.meta.url)), PICTURE_HOME = path.join(dir, 'keys'), run = (...a) => { const r = spawnSync(process.execPath, [program, ...a], { cwd: dir, encoding: 'utf8', env: { ...process.env, PICTURE_HOME } }); return r.stdout + r.stderr }
    try {
        const signer = run('persona', 'work').match(/sha256:[0-9a-f]{16}/)[0], made = run('hello', '--as', 'work', '--name', 'Ana', '--out', 'h.png'), f = path.join(PICTURE_HOME, 'personas', 'work.opens.jwk'), key = JSON.parse(readFileSync(f, 'utf8'))
        assert.match(made, /do not use it for something real yet/); assert.ok(![key.d, key.p, key.q].some(x => made.includes(x))); if (process.platform !== 'win32') assert.equal(statSync(f).mode & 0o777, 0o600)
        const again = run('hello', '--as', 'work', '--name', 'Ana', '--out', 'h2.png'), id = t => t.match(/to compare: (.*)/)[1]; assert.equal(id(again), id(made)); assert.equal(run('personas').trim().split('\n').length, 1)
        const r = run('read', 'h.png'); assert.ok(r.includes(signer)); assert.match(r, /says their name is: Ana/); assert.match(r, /Anybody can send it again/); assert.match(run('hello', '--as', 'work', '--name', 'Бен', '--out', 'x.png'), /cannot draw/); assert.ok(!existsSync(path.join(dir, 'x.png')))
    } finally { rmSync(dir, { recursive: true }) }
})
