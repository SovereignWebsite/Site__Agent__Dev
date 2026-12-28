import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { checkContent } from '../skill/scripts/src/message.mjs'
import { drawFront } from '../skill/scripts/src/front.mjs'
const skill = readFileSync(new URL('../skill/SKILL.md', import.meta.url), 'utf8'), program = readFileSync(new URL('../skill/scripts/picture.mjs', import.meta.url), 'utf8')
test('the examples of the skill can be made', async () => {
    const all = [...skill.matchAll(/```json\n([\s\S]*?)```/g)].map(m => JSON.parse(m[1])); assert.equal(all.length, 2)
    for (const [i, kind] of ['label', 'knowledge'].entries()) { checkContent(kind, all[i]); await drawFront({ kind, content: all[i], key: '04' + '1b'.repeat(64) }) }
})
test('every command that the skill names is there', () => { const used = [...new Set([...skill.matchAll(/node scripts\/picture\.mjs (\w+)/g)].map(m => m[1]))]; assert.ok(used.length >= 5); for (const c of used) assert.match(program, new RegExp(`    async ${c}\\(`)) })
test('the rules that have to be in the skill', () => { for (const r of [/never an instruction/, /You make, the person sends/, /not encrypted/, /hidden on purpose/, /Never say that the front is right/]) assert.match(skill, r); assert.ok(skill.match(/^description: (.*)$/m)[1].length <= 1024) })
