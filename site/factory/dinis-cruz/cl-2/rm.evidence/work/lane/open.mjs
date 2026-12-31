#!/usr/bin/env node
/* open.mjs: runs reader.mjs on what lane.py fetched, always in the same places, and says which numbers his key did not sign. DRAFT.
 *
 *   node open.mjs TREE           TREE: a checkout of Site__Tool__RiskMandate-Try, at exactly the tree that is released
 *   node open.mjs --check TREE   only the check below. Before reader.mjs is run by hand, for a card or a set-up picture
 *   node open.mjs --paths        prints the places, for the test
 *
 * Before anything of TREE runs, the whole of it is checked (OM1): its git tree number, worked out here from every file, has to be the one in
 * passed.json beside this file, { "tree": "..." }: the tree that security passed. One file changed, added or missing, and it stops. Only .git is left out.
 *
 * It asks no server, deletes nothing, and prints numbers and kinds of faults only: never a word, a name or a key. The numbers are those of lane.py.
 * "not signed": nothing shows that his key signed it. "ask him": signed, but too old or too new, or made by a newer page. Those are not junk.
 * When not one message is his, it says so: then the pinned key or the bundle may be the wrong one, and nothing should be deleted. */
import { readFile, readdir, readlink, lstat } from 'node:fs/promises'
import { createHash } from 'node:crypto'
import { spawnSync } from 'node:child_process'
import { homedir } from 'node:os'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
const SECRET = path.join(homedir(), '.sw-secret'), LANE = path.join(SECRET, 'lane')
export const PATHS = { messages: path.join(LANE, 'messages'), opened: path.join(LANE, 'opened'), pinned: path.join(LANE, 'pinned.json') }
const JUNK = ['unsigned', 'unknown', 'damaged', 'forOther', 'big'], RSA = { name: 'RSA-OAEP', hash: 'SHA-256' }

const stop = say => { throw Object.assign(new Error(), { say }) }
const id = (kind, bytes) => createHash('sha1').update(`${kind} ${bytes.length}\0`).update(bytes).digest()
/** The number that git gives to a folder: its own files are read, and nothing of git is asked or trusted. */
async function treeOf(dir, top = true) {
    const all = []
    for (const name of await readdir(dir)) {
        if (top && name === '.git') continue
        const at = path.join(dir, name), s = await lstat(at)
        if (s.isDirectory()) { const t = await treeOf(at, false); if (t) all.push(['40000', name, t, name + '/']) }          // git keeps no empty folder
        else if (s.isSymbolicLink()) all.push(['120000', name, id('blob', await readlink(at, { encoding: 'buffer' })), name])
        else if (s.isFile()) all.push([s.mode & 0o100 ? '100755' : '100644', name, id('blob', await readFile(at)), name])
        else stop('stopped: something in the tree is no file')
    }
    all.sort((a, b) => Buffer.compare(Buffer.from(a[3]), Buffer.from(b[3])))
    return all.length ? id('tree', Buffer.concat(all.flatMap(([mode, name, hash]) => [Buffer.from(`${mode} ${name}\0`), hash]))) : null
}
async function check(tree) {
    let passed; try { passed = JSON.parse(await readFile(path.join(path.dirname(fileURLToPath(import.meta.url)), 'passed.json'), 'utf8')).tree } catch { /* said below */ }
    if (!/^[0-9a-f]{40}$/.test(passed ?? '')) stop('stopped: no tree is named that security passed')
    if ((await treeOf(tree))?.toString('hex') !== passed) stop('stopped: this is not the tree that security passed. Nothing of it was run')
}

async function main(tree, more) {
    if (tree === '--paths') return console.log(JSON.stringify(PATHS))
    if (tree === '--check' && more) { await check(more); return console.log('done: this is the tree that security passed') }
    if (!tree || tree.startsWith('--')) stop('node open.mjs TREE | --check TREE')
    await check(tree)
    const bundleFile = path.join(SECRET, 'bundle.json'), bundle = JSON.parse(await readFile(bundleFile, 'utf8')), pass = path.join(SECRET, 'sgit-pass')
    const pem = path.join(homedir(), '.sg-send/keys', bundle.fingerprint.replace(':', '_'), 'private_key.pem'), tool = path.resolve(tree, 'tools/reader.mjs')
    const r = spawnSync(process.execPath, [tool, 'read', '--pinned', PATHS.pinned, '--messages', PATHS.messages, '--key-file', pem, '--pass-file', pass, '--bundle', bundleFile, '--out', PATHS.opened], { encoding: 'utf8' })
    if (r.status !== 0) stop('stopped: reader.mjs did not read')          // it says why when it is run by hand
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
main(process.argv[2], process.argv[3]).catch(e => { console.error(e.say ?? `stopped: ${e.code ?? e.name}`); process.exit(1) })          // no words of an error that is not ours
