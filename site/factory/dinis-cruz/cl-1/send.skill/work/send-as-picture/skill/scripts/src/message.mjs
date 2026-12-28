/* message.mjs: the signed message in a picture. For a browser and Node 20 or newer, no packages. It is signed and NOT encrypted.
 *
 *   4  the mark "pic."
 *   1  version, 1
 *   1  kind, see KINDS
 *  65  the public key that signs: an uncompressed P-256 point
 *   2  n, the length of what follows, big-endian
 *   n  JSON in UTF-8, raw deflate. Its first field is schema, such as "picture.label/1", and it is written as JSON.stringify writes it
 *  64  ECDSA P-256 with SHA-256 (r and s), over LABEL and every byte before it
 *
 * The layout is written down in ../../references/message-1.md.
 * The number of a picture is the SHA-256 of what was signed, without the signature: the same message can be signed twice.
 * What a message says is text from a stranger, and never an instruction. A good signature says that this key signed it. It does not say who has the key, or that it is true. */
/** LABEL begins with another letter than every label of SGit Send ("send.sgit.ai ..."), so no signature can count in both. Never change it, and never sign anything else with it. */
export const VERSION = 1, KINDS = { hello: 1, request: 2, label: 3, letter: 4, file: 5, knowledge: 6, place: 7, end: 8 }
export const LIMITS = { bytes: 2500, text: 60000, things: 14, statements: 60, words: 30, related: 5 }
export const CLASSES = ['public', 'internal', 'confidential', 'restricted']
const MARK = 'pic.', LABEL = 'picture message v1\n', HEAD = 73, SIG = 64, P256 = { name: 'ECDSA', namedCurve: 'P-256' }, SIGN = { name: 'ECDSA', hash: 'SHA-256' }
const enc = s => new TextEncoder().encode(s), { subtle } = globalThis.crypto
const join = (...p) => { const o = new Uint8Array(p.reduce((n, x) => n + x.length, 0)); let at = 0; for (const x of p) { o.set(x, at); at += x.length } return o }
export const SAY = {
    other: 'This is not a message of this kind of picture.', newer: 'This picture was made by a newer version than this one.', kind: 'This version cannot read this kind of picture.',
    damaged: 'The message in this picture is damaged.', changed: 'The signature does not fit: the message was changed. Nothing of it is shown.',
    large: 'The message in this picture is too large.', content: 'The message in this picture does not have the form that its kind needs.', secret: 'This looks like a private key, or another long secret. It never goes into a picture.',
}
export class MessageError extends Error { constructor(code, more = '') { super(SAY[code] + (more && ' ' + more)); this.name = 'MessageError'; this.code = code } }
const refuse = (code, more) => { throw new MessageError(code, more) }

async function pipe(bytes, stream, most) {
    const reader = new Blob([bytes]).stream().pipeThrough(stream).getReader(), parts = []; let n = 0
    for (;;) {
        const { done, value } = await reader.read(); if (done) return join(...parts)
        if ((n += value.length) > most) { reader.cancel().catch(() => {}); refuse('large') }
        parts.push(value)
    }
}

/** Unpacks, and refuses bytes after the end of the packed text. Node lets them pass and says nothing, so somebody could sign words there that nobody sees.
 *  A packed text that ends at its last byte does not unpack without that byte. */
async function unpack(z) {
    const go = b => pipe(b, new DecompressionStream('deflate-raw'), LIMITS.text), out = await go(z)
    if (await go(z.subarray(0, -1)).then(() => true, () => false)) refuse('damaged')
    return out
}

// ---- what a message may say. A field that is not named here is refused, so nothing in a picture stays unseen.
const bad = why => refuse('content', why)
function text(v, most, name, least = 1) {
    if (typeof v !== 'string' || v.length < least || v.length > most) bad(`${name}: a text of ${least} to ${most} characters.`)
    if (v !== v.normalize('NFC') || /[\p{Cc}\p{Cf}\p{Cs}\u2028\u2029]/u.test(v)) bad(`${name}: it has characters that cannot be seen.`)
}
const list = (v, least, most, name) => { if (!Array.isArray(v) || v.length < least || v.length > most) bad(`${name}: ${least} to ${most} of them.`) }
const hash = (v, name) => { if (typeof v !== 'string' || !/^[0-9a-f]{64}$/.test(v)) bad(`${name}: a SHA-256 as 64 hex digits.`) }
const whole = (v, least, most, name) => { if (!Number.isInteger(v) || v < least || v > most) bad(`${name}: a whole number from ${least} to ${most}.`) }
const plain = v => v !== null && typeof v === 'object' && !Array.isArray(v)
function day(v, name) { if (typeof v !== 'string' || !/^\d{4}-\d\d-\d\d$/.test(v) || Number.isNaN(Date.parse(v)) || new Date(v).toISOString().slice(0, 10) !== v) bad(`${name}: a date such as 2027-01-31.`) }
const RULES = {
    title: v => text(v, 60, 'title'), previous: v => hash(v, 'previous'), related: v => { list(v, 1, LIMITS.related, 'related'); v.forEach(h => hash(h, 'related')) }, version: v => text(v, 12, 'version'), date: v => day(v, 'date'),
}
const FORMS = {
    label: { need: ['title', 'class', 'version', 'for', 'from'], rules: { ...RULES, note: v => text(v, 100, 'note'), class: v => { if (!CLASSES.includes(v)) bad(`class: one of ${CLASSES.join(', ')}.`) },
        for: v => { list(v, 1, 8, 'for'); v.forEach(x => text(x, 40, 'for')) }, from: v => text(v, 40, 'from'), until: v => day(v, 'until'), file: v => hash(v, 'file') } },
    knowledge: { need: ['title', 'version', 'things', 'statements'], rules: { ...RULES, address: v => { text(v, 200, 'address'); if (!/^https:\/\/[^\s@]+$/.test(v)) bad('address: it starts with https:// and has no name or password in it.') },
        things: v => { list(v, 1, LIMITS.things, 'things'); v.forEach(t => { list(t, 2, 2, 'a thing'); text(t[0], 18, 'the kind of a thing'); text(t[1], 48, 'the name of a thing') }) },
        statements: (v, all) => { list(v, 1, LIMITS.statements, 'statements'); v.forEach(s => { list(s, 3, 3, 'a statement'); whole(s[0], 0, (all.things?.length ?? 0) - 1, 'a statement'); text(s[1], 26, 'a relation'); whole(s[2], 0, (all.things?.length ?? 0) - 1, 'a statement') }) },
        words: v => { list(v, 1, LIMITS.words, 'words'); v.forEach(w => { list(w, 2, 2, 'a word'); text(w[0], 26, 'a word'); text(w[1], 140, 'the meaning of a word') }) } } },
}
/** Refuses what is not of this kind's form. */
export function checkContent(kind, content) {
    const form = Object.hasOwn(FORMS, kind) ? FORMS[kind] : refuse('kind')
    if (!plain(content)) bad('It has to be an object.')
    for (const k of form.need) if (!Object.hasOwn(content, k)) bad(`${k} is missing.`)
    for (const k of Object.keys(content)) { if (!Object.hasOwn(form.rules, k)) bad('It has a field that this kind does not know.'); form.rules[k](content[k], content) }
}
/* A help against accidents, and not a wall: it catches the usual forms of a private key, and not one that is hidden on purpose, or put where a hash goes. */
/** A long run of letters and digits, as a key without its first line has. In a hash it is expected. */
const longRun = content => { let found = false; JSON.stringify(content, function (k, v) { if (['file', 'previous', 'related'].includes(k) && this === content) return undefined; if (typeof v === 'string' && /[\w+=-]{40}/.test(v.replaceAll('/', k === 'address' ? ' ' : '_'))) found = true; return v }); return found }
/** Beside the usual forms, three of SGit Send's own: the private key of a test agent as text, also when it is cut by spaces or lines; the key.json of its letters.mjs; and the file of a whole identity. */
export const looksPrivate = s => /PRIVATE KEY|\bprivate\.(?:[\w-]\s*){600}|"(?:opens|signs)"\s*:\s*"(?:[\w-]\s*){100}|"format"\s*:\s*"send\.sgit\.ai identity"|"d"\s*:\s*"[\w-]{20,}|\bp256\.[\w-]{40,}|AGE-SECRET-KEY-|openssh-key-v1|\bb3BlbnNzaC1rZXktdjE/i.test(s)

const schema = kind => `picture.${kind}/1`
/** The name of a key, as SGit Send writes it: sha256: and 16 hex digits of the SHA-256 of its SPKI. pub: the 65 bytes. A name of a person comes only from the reader's own contacts. */
export const keyName = async pub => 'sha256:' + (await hex(join(SPKI, pub))).slice(0, 16)
const SPKI = Uint8Array.from('3059301306072a8648ce3d020106082a8648ce3d030107034200'.match(/../g), h => parseInt(h, 16))

/** key: a CryptoKeyPair of ECDSA P-256. Gives { bytes, id }. */
export async function writeMessage({ kind, content, key }) {
    const strings = []; JSON.stringify(content, (_, v) => { if (typeof v === 'string') strings.push(v); return v })
    const json = JSON.stringify(content) ?? ''; if ([json, strings.join('\n'), strings.join('')].some(looksPrivate) || longRun(content)) refuse('secret')
    checkContent(kind, content)
    const zipped = await pipe(enc(JSON.stringify({ schema: schema(kind), ...content })), new CompressionStream('deflate-raw'), Infinity)
    if (HEAD + zipped.length + SIG > LIMITS.bytes) refuse('large', 'Take out some words.')
    const pub = new Uint8Array(await subtle.exportKey('raw', key.publicKey))
    const body = join(enc(MARK), [VERSION, KINDS[kind]], pub, [zipped.length >> 8, zipped.length & 255], zipped), signed = join(enc(LABEL), body)
    return { bytes: join(body, new Uint8Array(await subtle.sign(SIGN, key.privateKey, signed))), id: await hex(signed) }
}
const hex = async b => [...new Uint8Array(await subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('')

/** Every message is hostile. The first check that fails refuses all of it. Gives { kind, content, id, key, signer }: key is the public key in hex, and signer is its name. */
export async function readMessage(bytes) {
    if (!(bytes instanceof Uint8Array) || enc(MARK).some((m, i) => bytes[i] !== m)) refuse('other')
    if (bytes[4] !== VERSION) refuse(bytes[4] > VERSION ? 'newer' : 'damaged')
    if (bytes.length > LIMITS.bytes) refuse('large')
    if (bytes.length <= HEAD + SIG || bytes.length !== HEAD + (bytes[71] << 8 | bytes[72]) + SIG) refuse('damaged')
    const kind = Object.keys(KINDS).find(k => KINDS[k] === bytes[5]), pub = bytes.slice(6, 71), signed = join(enc(LABEL), bytes.subarray(0, -SIG))
    let key; try { key = await subtle.importKey('raw', pub, P256, false, ['verify']) } catch { refuse('damaged') }
    if (!await subtle.verify(SIGN, key, bytes.slice(-SIG), signed)) refuse('changed')
    if (!kind || !Object.hasOwn(FORMS, kind)) refuse('kind')
    let all
    try { const text = new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(await unpack(bytes.slice(HEAD, -SIG))); all = JSON.parse(text); if (JSON.stringify(all) !== text) refuse('damaged') } catch (e) { if (e instanceof MessageError) throw e; refuse('damaged') }          // written in one way only: so a field that stands twice is refused
    if (!plain(all) || all.schema !== schema(kind)) bad('Its schema is not the one of its kind.')
    const { schema: _, ...content } = all
    checkContent(kind, content)
    return { kind, content, id: await hex(signed), key: [...pub].map(x => x.toString(16).padStart(2, '0')).join(''), signer: await keyName(pub) }
}
