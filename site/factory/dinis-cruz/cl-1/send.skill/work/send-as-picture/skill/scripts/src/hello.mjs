/* hello.mjs: "here is my key". It is the key card, version 2, of SGit Send, byte for byte, with its mark "card.": key-card.mjs, unchanged.
 * It is only that: anybody who has a card can send it again. It is never fresh, never consent, and never proof that somebody is there now. */
import { makeCard, readCard, toStrip, fromStrip, CARD, CardError } from './key-card.mjs'
import { keyName } from './message.mjs'
export { CardError }
/** What other marks of SGit Send are, so that a person hears where to go. */
const THEIRS = { 'answer.': 'an answer to a key card', 'letter.': 'a letter', 'file.': 'the key of a file', 'access.': 'an access key', 'part.': 'a half of a secret', 'key.': 'a half of a secret', 'to.': 'an older public key' }
export const isHello = bytes => fromStrip(bytes)?.kind === 'card'
export function elsewhere(bytes) {
    const starts = m => [...m].every((c, i) => bytes[i] === c.charCodeAt(0)); if (starts('private.')) return 'This is a picture of a PRIVATE key. Do not send it on. It is only for its owner.'
    const m = Object.keys(THEIRS).find(starts); return m ? `This is ${THEIRS[m]}, of SGit Send. Open it at https://send.sgit.ai/open/` : null
}
/** encryptKey: a public RSA-OAEP 4096 key. signing: the key pair of the persona. name: what they call themselves. */
export const writeHello = async ({ encryptKey, signing, name, now = Date.now() }) => toStrip(CARD, await makeCard({ encryptKey, signing, name, made: now }))
export async function readHello(bytes, { now = Date.now() } = {}) {
    const c = await readCard(fromStrip(bytes).bytes.slice(), { now }), pub = c.signSpki.slice(-65)
    return { kind: 'hello', content: { name: c.name, date: new Date(c.made).toISOString().slice(0, 10), opens: c.fingerprint, compare: c.compare, ...c.mailbox ? { mailbox: c.mailbox } : {} }, id: c.compare.replaceAll(' ', ''), key: [...pub].map(x => x.toString(16).padStart(2, '0')).join(''), signer: await keyName(pub) }
}
