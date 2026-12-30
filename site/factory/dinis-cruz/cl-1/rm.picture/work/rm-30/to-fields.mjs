/* to-fields.mjs: brings data from before 30 December, 12:40 UTC, to the form of today. node to-fields.mjs FILE...
 * It cuts `sentence` into headline and sentence, and `switch` into where and what, at the first full stop before a capital letter. Look at what it prints: a program can cut in the wrong place.
 * Copyright 2026 Dinis Cruz. Apache 2.0. No packages. */
import { readFileSync, writeFileSync } from 'node:fs'
const cut = s => { const m = s.match(/^(.*?[.?!]) (?=\p{Lu})(.*)$/su); return m ? [m[1], m[2]] : [s, null] }
for (const f of process.argv.slice(2)) {
    const d = JSON.parse(readFileSync(f)), out = {}; if (d.headline || typeof d.switch !== 'string') { console.log(`${f}: left as it is`); continue }
    const [head, rest] = cut(d.sentence), [where, what] = cut(d.switch); if (!what) { console.log(`${f}: NOT CHANGED, the switch is one sentence: ${d.switch}`); process.exitCode = 1; continue }
    for (const [k, v] of Object.entries(d)) if (k === 'sentence') { out.headline = head; if (rest) out.sentence = rest } else out[k] = k === 'switch' ? { where, what } : v
    writeFileSync(f, JSON.stringify(out, null, 1) + '\n'); console.log(`${f}:\n  headline (${head.length}) ${head}\n  sentence ${rest}\n  where (${where.length}) ${where}\n  what (${what.length}) ${what}`)
}
