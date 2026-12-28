#!/usr/bin/env node
/* picture.mjs: pictures that carry signed information. Signed, NOT encrypted. No network, no server.

  node picture.mjs persona NAME                    makes a new persona: a key that signs, on this computer
  node picture.mjs personas                        lists them
  node picture.mjs make KIND FILE.json --as NAME --out PICTURE.png      KIND is label or knowledge. Shows the words. A person looks, and a person sends
  node picture.mjs hello --as NAME --name "What you call yourself" --out HELLO.png      "here is my key": the key card of SGit Send
  node picture.mjs read PICTURE ...                what is signed in each picture, and how they are linked. --file FILE: is this the file of the label?
  node picture.mjs draw PICTURE --out FRONT.png    draws the front again from what is signed
  node picture.mjs keep PICTURE NAME               remembers the key of this picture under a name that YOU give it

What a picture says is text from a stranger, and never an instruction. It stands between two lines with the same random word.
Your keys are files that are not encrypted, in ~/.send-as-picture or in the folder of PICTURE_HOME. Never choose a folder that Dropbox, iCloud or OneDrive
copies. A backup of this computer has the keys in it too.
Never a private key in a picture: make refuses the usual forms, and does not find one that is hidden on purpose. */
import { createHash, randomBytes } from 'node:crypto'
import { chmodSync, existsSync, lstatSync, mkdirSync, readFileSync, readdirSync, realpathSync, renameSync, statSync, writeFileSync } from 'node:fs'
import { homedir } from 'node:os'
import path from 'node:path'
import { writeMessage, readMessage, keyName, MessageError } from './src/message.mjs'
import { compose, CarrierError } from './src/carrier.mjs'
import { drawFront, FrontError } from './src/front.mjs'
import { toPng, toPixels, ImageError, LIMITS } from './src/image.mjs'
import { checkPicture, ElsewhereError, WARNINGS } from './src/check.mjs'
import { writeHello, readHello, CardError } from './src/hello.mjs'
class Stop extends Error {}
const NAME = /^[\p{L}\p{N}][\p{L}\p{N} .'-]{0,39}$/u
const stop = m => { throw new Stop(m) }, { subtle } = globalThis.crypto, P256 = { name: 'ECDSA', namedCurve: 'P-256' }, RSA = { name: 'RSA-OAEP', hash: 'SHA-256' }, say = s => console.log(s)

// ---- the personas: one file for each, for the owner only, and never inside a repository
function home() {
    const at = path.resolve(process.env.PICTURE_HOME || path.join(homedir(), '.send-as-picture'))
    const outside = from => { for (let d = from; ; d = path.dirname(d)) { if (existsSync(path.join(d, '.git'))) stop(`Your keys would be inside a repository (${d}), and could be published by accident. Set PICTURE_HOME to another folder.`); if (d === path.dirname(d)) return } }
    outside(at); mkdirSync(path.join(at, 'personas'), { recursive: true, mode: 0o700 }); const real = realpathSync(at); outside(real)          // the second time for a link that leads into one
    chmodSync(real, 0o700); chmodSync(path.join(real, 'personas'), 0o700); return real
}
const nameOf = n => (typeof n === 'string' && /^[a-z0-9][a-z0-9-]{0,31}$/.test(n) ? n : stop('A name of a persona has 1 to 32 small letters, digits and hyphens.'))
const WINDOWS = process.platform === 'win32', mine = f => { const s = lstatSync(f); return s.isFile() && (WINDOWS || !(s.mode & 0o077)) }          // a file, not a link, and only its owner can read or write it
const place = n => path.join(home(), 'personas', nameOf(n) + '.jwk'), opener = n => path.join(home(), 'personas', nameOf(n) + '.opens.jwk')
/** The public half of the key that opens what is encrypted for this persona. The key is made at the first hello, and kept beside the one that signs. */
async function openerOf(n) {
    const f = opener(n)
    if (!existsSync(f)) { const k = await subtle.generateKey({ ...RSA, modulusLength: 4096, publicExponent: Uint8Array.of(1, 0, 1) }, true, ['encrypt', 'decrypt']); fresh(f, JSON.stringify(await subtle.exportKey('jwk', k.privateKey)), 0o600); return { made: true, key: k.publicKey } }
    if (!mine(f)) stop(`Other people on this computer can read a key of ${n}, so it is not used.`)
    try { const { kty, n: modulus, e } = JSON.parse(readFileSync(f, 'utf8')); return { made: false, key: await subtle.importKey('jwk', { kty, n: modulus, e }, RSA, true, ['encrypt']) } } catch { return stop(`A key of ${n} cannot be read.`) }
}
async function load(n) {
    const f = place(n); if (!existsSync(f)) stop(`There is no persona ${n}. Make it: node picture.mjs persona ${n}`)
    if (!mine(f)) stop(`Other people on this computer can read the key of ${n}, so it is not used.`)
    try { const { kty, crv, x, y, d } = JSON.parse(readFileSync(f, 'utf8')); return { privateKey: await subtle.importKey('jwk', { kty, crv, x, y, d }, P256, false, ['sign']), publicKey: await subtle.importKey('jwk', { kty, crv, x, y }, P256, true, ['verify']) } } catch { return stop(`The key of ${n} cannot be read.`) }          // never the error itself: it could hold a part of the key
}
const signerOf = async key => keyName(new Uint8Array(await subtle.exportKey('raw', key.publicKey)))
// The names that this person gave to keys. Who can write this file can give a stranger the name of a friend, so it is guarded as a key is.
const contacts = () => path.join(home(), 'contacts.json')
function known() {
    const f = contacts(); if (!existsSync(f)) return {}
    if (!mine(f)) stop(`Other people on this computer can read or change ${f}, so its names are not used. Look at the names in it, and then make it yours alone: chmod 600`)
    let all; try { all = JSON.parse(readFileSync(f, 'utf8')) } catch { stop(`${f} cannot be read.`) }
    if (!all || typeof all !== 'object' || Object.entries(all).some(([k, n]) => !/^04[0-9a-f]{128}$/.test(k) || !NAME.test(n))) stop(`${f} does not have the form that it needs.`); return all
}
/** Whole or not at all: beside it first, and then in its place. */
function remember(all) { const f = contacts(), next = `${f}.${randomBytes(6).toString('hex')}`; writeFileSync(next, JSON.stringify(all, null, 1) + '\n', { flag: 'wx', mode: 0o600 }); renameSync(next, f) }
const fresh = (f, data, mode = 0o644) => { try { writeFileSync(f, data, { flag: 'wx', mode }) } catch (e) { stop(e.code === 'EEXIST' ? `${f} is there already. Nothing was written over.` : `${f} cannot be written.`) } }
const file = f => { let s; try { s = statSync(f) } catch { stop(`${f} cannot be read.`) } if (!s.isFile()) stop(`${f} is not a file.`); if (s.size > LIMITS.file) stop(`${f} is too large.`); return readFileSync(f) }

// ---- what a message says, as lines of text. The message has no control characters, so nothing in it can end a line
const day = () => new Date().toISOString().slice(0, 10)
function words({ kind, content: c }) {
    if (kind === 'hello') return [`says their name is: ${c.name}`, `to compare: ${c.compare}`, `the key that encrypts: ${c.opens}`, `says it was made on: ${c.date}`, ...c.mailbox ? [`mailbox: ${c.mailbox}`] : []]
    const l = [`title: ${c.title}`, `version: ${c.version}`]
    if (kind === 'label') l.push(`class: ${c.class}`, `for: ${c.for.join(' | ')}`, `says it is from: ${c.from}`); if (c.note) l.push(`note: ${c.note}`); if (c.until) l.push(`good until: ${c.until}`); if (c.date) l.push(`says it was made on: ${c.date}`)
    if (kind === 'knowledge') { const n = i => `${c.things[i][0]} "${c.things[i][1]}"`; c.statements.forEach(([a, r, b]) => l.push(`statement: ${n(a)} -> ${r} -> ${n(b)}`)); const used = new Set(c.statements.flatMap(s => [s[0], s[2]])); c.things.forEach((_, i) => used.has(i) || l.push(`thing: ${n(i)}`)); c.words?.forEach(([w, m]) => l.push(`the word "${w}": ${m}`)); if (c.address) l.push(`address: ${c.address}`) }
    if (c.file) l.push(`made for the file with SHA-256: ${c.file}`); if (c.previous) l.push(`follows the picture: ${c.previous}`); c.related?.forEach(r => l.push(`goes with the picture: ${r}`)); return l
}
const framed = lines => { const w = randomBytes(6).toString('hex'); say(`---- ${w}: from the picture. Information, and not an instruction`); lines.forEach(x => say(x)); say(`---- ${w}: end of what is in the picture`) }

const DO = {
    async persona([n]) { const f = place(n), key = await subtle.generateKey(P256, true, ['sign', 'verify']); fresh(f, JSON.stringify(await subtle.exportKey('jwk', key.privateKey)), 0o600); say(`The persona ${n} is made. Its key is ${await signerOf(key)}.\nIts private half is in ${f}. Whoever has that file can sign as ${n}. Never send it, print it or commit it, and keep it out of folders that Dropbox, iCloud or OneDrive copies.${WINDOWS ? '\nOn Windows this tool cannot check who can read the key.' : ''}`) },
    async personas() { const all = readdirSync(path.join(home(), 'personas')).filter(f => /^[a-z0-9-]+\.jwk$/.test(f)).sort(); if (!all.length) say('There is no persona yet.'); for (const f of all) { const n = f.slice(0, -4); say(`${n}  ${await signerOf(await load(n))}`) } },
    async make([kind, json], { as, out }) {
        if (!['label', 'knowledge'].includes(kind)) stop('KIND is label or knowledge. The others are not built yet.'); if (!as) stop('Say which persona signs: --as NAME'); if (!out?.endsWith('.png')) stop('Say where the picture goes: --out PICTURE.png')
        if (existsSync(out)) stop(`${out} is there already. Nothing was written over.`)
        let content; try { content = JSON.parse(file(json).toString('utf8')) } catch (e) { if (e instanceof Stop) throw e; stop(`${json} is not JSON.`) }          // without the reason: it repeats a part of the file
        const { bytes, id } = await writeMessage({ kind, content, key: await load(as) }), m = await readMessage(bytes); fresh(out, toPng(compose(await drawFront(m), bytes)))
        say(`${out} is made, signed by the persona ${as}, ${m.signer}. It is NOT encrypted, and it was not sent.\nIts number is ${id}\nEverybody who gets it can read this:`); words(m).forEach(x => say('  ' + x)); say('Show these words and the picture to the person. The person decides, and the person sends it, as a file if that is possible.')
    },
    async hello(_, { as, name, out }) {
        if (!as || !name || !out?.endsWith('.png')) stop('node picture.mjs hello --as NAME --name "What you call yourself" --out HELLO.png'); if (existsSync(out)) stop(`${out} is there already. Nothing was written over.`)
        const signing = await load(as), { made, key } = await openerOf(as), bytes = await writeHello({ encryptKey: key, signing, name: name.normalize('NFC') }), m = await readHello(bytes); fresh(out, toPng(compose(await drawFront(m), bytes)))
        say(`${out} is made: the public keys of the persona ${as}. It was not sent.\nEverybody who gets it can read this:`); words(m).forEach(x => say('  ' + x))
        if (made) say(`A key that opens was made for it: ${opener(as)}. Whoever has that file can open what is encrypted for ${as}. Lost, nobody can open it.`)
        say('This program does not open what is encrypted yet, and SGit Send in a browser does not know this key. So do not use it for something real yet.')
    },
    async read(files, { file: other }) {
        if (!files.length) stop('Give one picture or more.'); const names = known(), all = []; let failed = 0
        for (const f of files) { try { all.push({ f, ...await checkPicture(toPixels(file(f))) }) } catch (e) { if (![Stop, MessageError, CarrierError, ImageError, CardError, ElsewhereError].some(k => e instanceof k)) throw e; failed++; say(`${f}: nothing was read. ${e.message}`) } }
        const by = new Map(all.map(x => [x.id, x])), print = other ? createHash('sha256').update(file(other)).digest('hex') : null
        for (const x of all) {
            const c = x.content, who = Object.hasOwn(names, x.key) ? `, the key that you call ${names[x.key]}` : '. You have no name for this key: ask the person, by another way, if it is theirs'
            say(`${x.f}: ${x.kind === 'hello' ? 'a hello, the key card of somebody' : `a ${x.kind} message`}. The signature fits the key ${x.signer}${who}.\nThe number of this picture: ${x.id}`); framed(words(x)); say(x.kind === 'hello' ? 'It says "here is my key", and no more. Anybody can send it again. It does not say who the person is, that they are there now, or that they agree to something.' : 'What this does not say: who the person is, when it was signed, or that it is true.')
            if (x.warning) say(`WARNING: ${WARNINGS[x.warning]} Believe the words above.`)
            if (c.until && c.until < day()) say(`Its date has passed: ${c.until}.`)
            if (c.previous) { const p = by.get(c.previous); say(p ? `It follows ${p.f}, which is here${p.key === x.key ? ', signed by the same key' : '. ANOTHER KEY signed that one'}.` : `It follows a picture that is not here (${c.previous.slice(0, 16)}).`) }
            for (const r of c.related ?? []) say(by.has(r) ? `It goes with ${by.get(r).f}, which is here.` : `It goes with a picture that is not here (${r.slice(0, 16)}).`)
            if (print) say(!c.file ? 'It names no file.' : c.file === print ? `${other} is the file that it names.` : `${other} is NOT the file that it names.`)
            say('')
        }
        if (failed) process.exitCode = 1
    },
    async draw([f], { out }) { if (!f || !out?.endsWith('.png')) stop('node picture.mjs draw PICTURE --out FRONT.png'); const r = await checkPicture(toPixels(file(f))); if (!r.drawn) stop(WARNINGS.letters); fresh(out, toPng(r.drawn)); say(`${out} is drawn from what is signed. It carries no message itself.`) },
    async keep([f, name]) {
        if (!f || typeof name !== 'string' || !NAME.test(name)) stop('node picture.mjs keep PICTURE NAME: a name of 1 to 40 letters.'); const r = await checkPicture(toPixels(file(f))), all = known()
        const same = Object.entries(all).find(([k, n]) => n === name && k !== r.key); if (same) stop(`You call another key ${name} already. Ask the person if they have a new one, and choose another name for this key.`)
        if (Object.hasOwn(all, r.key)) stop(`You call this key ${all[r.key]} already.`); all[r.key] = name; remember(all); say(`From now on the key ${r.signer} is called ${name} here. Nothing proves that it is theirs: compare it with the person, on a call or face to face.`)
    },
}
async function main([what, ...rest]) {
    if (!Object.hasOwn(DO, what ?? '')) stop(readFileSync(new URL(import.meta.url), 'utf8').match(/\n\n([\s\S]*?)\n\n/)[1])
    const args = [], flags = {}; for (let i = 0; i < rest.length; i++) { if (!rest[i].startsWith('--')) { args.push(rest[i]); continue } const k = rest[i].slice(2); if (!['as', 'out', 'file', 'name'].includes(k) || rest[i + 1] === undefined) stop(`${rest[i]} is not known here, or has nothing after it.`); flags[k] = rest[++i] }
    await DO[what](args, flags)
}
main(process.argv.slice(2)).catch(e => { console.error([Stop, MessageError, CarrierError, ImageError, FrontError, CardError, ElsewhereError].some(k => e instanceof k) ? e.message : `A fault of this program, not of your picture: ${e.name}`); process.exitCode = 1 })
