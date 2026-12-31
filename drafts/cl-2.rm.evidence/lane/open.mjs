#!/usr/bin/env node
/* open.mjs: runs reader.mjs on what lane.py fetched, always in the same places, and says which numbers his key did not sign. DRAFT.
 *
 *   node open.mjs TREE           TREE: a checkout of Site__Tool__RiskMandate-Try, at exactly the tree that is released
 *   node open.mjs --paths        prints the places, for the test
 *
 * It asks no server, deletes nothing, and prints numbers and kinds of faults only: never a word, a name or a key. The numbers are those of lane.py.
 * "not signed": nothing shows that his key signed it. "ask him": signed, but too old or too new, or made by a newer page. Those are not junk.
 * When not one message is his, it says so: then the pinned key or the bundle may be the wrong one, and nothing should be deleted. */
import { readFile, readdir } from 'node:fs/promises'
import { spawnSync } from 'node:child_process'
import { homedir } from 'node:os'
import path from 'node:path'
import { pathToFileURL } from 'node:url'
const SECRET = path.join(homedir(), '.sw-secret'), LANE = path.join(SECRET, 'lane')
export const PATHS = { messages: path.join(LANE, 'messages'), opened: path.join(LANE, 'opened'), pinned: path.join(LANE, 'pinned.json') }
const JUNK = ['unsigned', 'unknown', 'damaged', 'forOther', 'big'], RSA = { name: 'RSA-OAEP', hash: 'SHA-256' }

async function main(tree) {
    if (tree === '--paths') return console.log(JSON.stringify(PATHS))
    if (!tree) throw Object.assign(new Error(), { say: 'node open.mjs TREE' })
    const bundleFile = path.join(SECRET, 'bundle.json'), bundle = JSON.parse(await readFile(bundleFile, 'utf8')), pass = path.join(SECRET, 'sgit-pass')
    const pem = path.join(homedir(), '.sg-send/keys', bundle.fingerprint.replace(':', '_'), 'private_key.pem'), tool = path.resolve(tree, 'tools/reader.mjs')
    const r = spawnSync(process.execPath, [tool, 'read', '--pinned', PATHS.pinned, '--messages', PATHS.messages, '--key-file', pem, '--pass-file', pass, '--bundle', bundleFile, '--out', PATHS.opened], { encoding: 'utf8' })
    if (r.status !== 0) throw Object.assign(new Error(), { say: 'stopped: reader.mjs did not read' })          // it says why when it is run by hand
    console.log(r.stdout.trim())
    const R = await import(pathToFileURL(tool)), pinned = JSON.parse(await readFile(PATHS.pinned, 'utf8'))
    const privateKey = await R.openKey(await R.secretFrom(pem), await R.secretFrom(pass)), me = await crypto.subtle.importKey('spki', Buffer.from(bundle.encrypt.replace(/-----[^-]+-----|\s/g, ''), 'base64'), RSA, true, ['encrypt'])
    const his = [], junk = [], ask = []
    for (const f of (await readdir(PATHS.messages)).filter(f => /^\d+\.txt$/.test(f)).sort()) {
        const [why] = Object.keys((await R.readTries({ messages: [(await readFile(path.join(PATHS.messages, f), 'utf8')).trim()], pinned, privateKey, me })).apart)
        ;(!why ? his : JUNK.includes(why) ? junk : ask).push(parseInt(f, 10))
    }
    console.log(`signed by his key: ${his.join(',') || 'none'}\nnot signed by his key: ${junk.join(',') || 'none'}\nask him: ${ask.join(',') || 'none'}`)
    if (junk.length && !his.length && !ask.length) console.log('NOT ONE IS HIS. Check the pinned key and the bundle before anything is deleted.')
}
main(process.argv[2]).catch(e => { console.error(e.say ?? `stopped: ${e.code ?? e.name}`); process.exit(1) })          // no words of an error that is not ours
