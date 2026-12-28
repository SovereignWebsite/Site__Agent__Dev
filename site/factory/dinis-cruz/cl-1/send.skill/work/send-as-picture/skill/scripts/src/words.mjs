/* words.mjs: what a message says, as lines of text, for the command and for the page. A message has no control characters, so nothing in it can end a line. */
export const NOT_SAID = {
    hello: 'It says "here is my key", and no more. If it was made with this program, nothing can open yet what is encrypted for it: do not encrypt anything for it. Anybody can send it again. It does not say who the person is, that they are there now, or that they agree to something.',
    message: 'What this does not say: who the person is, when it was signed, or that it is true.',
}
export function words({ kind, content: c }) {
    if (kind === 'hello') return [`says their name is: ${c.name}`, `to compare: ${c.compare}`, `the key that encrypts: ${c.opens}`, `says it was made on: ${c.date}`, ...c.mailbox ? [`mailbox: ${c.mailbox}`] : []]
    const l = [`title: ${c.title}`, `version: ${c.version}`]
    if (kind === 'label') l.push(`class: ${c.class}`, `for: ${c.for.join(' | ')}`, `says it is from: ${c.from}`); if (c.note) l.push(`note: ${c.note}`); if (c.until) l.push(`good until: ${c.until}`); if (c.date) l.push(`says it was made on: ${c.date}`)
    if (kind === 'knowledge') { const n = i => `${c.things[i][0]} "${c.things[i][1]}"`; c.statements.forEach(([a, r, b]) => l.push(`statement: ${n(a)} -> ${r} -> ${n(b)}`)); const used = new Set(c.statements.flatMap(s => [s[0], s[2]])); c.things.forEach((_, i) => used.has(i) || l.push(`thing: ${n(i)}`)); c.words?.forEach(([w, m]) => l.push(`the word "${w}": ${m}`)); if (c.address) l.push(`address: ${c.address}`) }
    if (c.file) l.push(`made for the file with SHA-256: ${c.file}`); if (c.previous) l.push(`follows the picture: ${c.previous}`); c.related?.forEach(r => l.push(`goes with the picture: ${r}`)); return l
}
