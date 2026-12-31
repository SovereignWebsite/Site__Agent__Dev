// The page around the viewer of cl-1.send.tools: a headline that follows the file, and our pictures as examples. Apache 2.0.
import { seeInside } from './viewer/viewer.mjs'
import { words } from './viewer/words.mjs'
const $ = i => document.getElementById(i), n = (x, one, many) => x === 1 ? one : many
export const OURS = [
    { file: 'just-a-chat__chatgpt.png', thumb: 'chat', title: 'Just a chat', line: 'Keeps everything closed that a talk does not need.', about: { 'START-HERE.md': 'What your agent reads first', 'POLICY.md': 'What is open, and what stays closed', 'HOW-WE-WORK.md': 'How the two of you work together', 'CARDS.md': 'The two cards that it shows you', 'WHAT-WE-PROTECT.md': 'What we protect, and why', 'CHECK-YOUR-ENVIRONMENT.md': 'How it looks at its own tools', 'SWITCHES.md': 'The real switches in the app, for you', 'TRY-IT.md': 'Tests that you can do', 'SHORT.txt': 'The same, short, for a settings field', 'policy.json': 'The same, for a program', 'LICENCE.txt': 'You may use and change it' } },
    { file: 'one-job-v6.png', thumb: 'job', title: 'One job', line: 'A behaviour policy for one job.', about: { 'START-HERE.md': 'What your agent reads first' } },
    { file: 'interview-me.png', thumb: 'ask', title: 'Interview me', line: 'Your agent asks what you want it to do.', about: { 'START-HERE.md': 'What your agent reads first' } },
]
/** The words of the headline for a result of the viewer. It never says that a picture is without anything: only what was found. */
export function headline(r) {
    const files = r.files.length + (r.more ?? 0), kind = r.kind === 'png' || r.kind === 'jpeg' || r.kind === 'webp'
    if (r.fault) return ['We could not read this file.', r.fault === 'large' ? 'It is larger than 50 MB.' : 'That does not say that nothing is in it.']
    if (files) return [`Your agent gets ${files} ${n(files, 'file', 'files')}.`, 'Read them below, before you give the saved picture to an agent.']
    if (r.from === 'paste') return ['Pasted, nothing came along.', 'A picture that is pasted has mostly lost what was behind it. That says nothing about the saved file: choose that one, and look again.']
    if (r.cut) return ['It is cut, or damaged.', 'So we can not say what was behind it.']
    if (!kind) return ['We found no files in it.', 'In a file of this kind we only look for a ZIP.']
    if (r.notes || r.after) return ['We found no files, but something else.', 'Notes, or data after the end of the picture. Look below.']
    return ['We found nothing behind it.', 'No files, no notes, and nothing after its end. A message that is hidden in the colours is not found here.']
}
const about = Object.assign({}, ...OURS.map(x => x.about)), cards = OURS.map((x, i) => {
    const card = document.createElement('div'), im = document.createElement('div'), img = document.createElement('img'), h = document.createElement('h3'), p = document.createElement('p'), b = document.createElement('button')
    im.className = 'im'; img.src = `pictures/${x.thumb}.webp`; img.alt = `The picture ${x.title}`; im.append(img); h.textContent = x.title; p.textContent = x.line; b.type = 'button'; b.className = 'btn'; b.textContent = 'Look inside'; b.setAttribute('aria-label', `Look inside ${x.title}`)
    b.addEventListener('click', async () => { await view.example(i); $('h1').scrollIntoView({ block: 'start' }) }); card.append(im, h, p, b); return card })
$('pics').append(...cards)
const get = x => async () => { const r = await fetch(`pictures/${x.file}`); if (!r.ok) throw new Error('not there'); return r.blob() }
const view = seeInside($('see'), { words: words.en, about, examples: OURS.map(x => ({ name: x.file, title: x.title, line: x.line, thumb: `pictures/${x.thumb}.webp`, get: get(x) })),
    on: r => { const [a, b] = headline(r); $('get').textContent = a; $('lead').textContent = b; $('ours').hidden = false; cards.forEach((c, i) => c.classList.toggle('on', r.from === 'example' && r.name === OURS[i].file)) } })

// "Another picture" takes the viewer back to its start, and it does not say so: then the first headline comes back too
const first = [$('get').textContent, $('lead').textContent]
new MutationObserver(() => { if ($('see').querySelector('.si-start') && $('get').textContent !== first[0]) { [$('get').textContent, $('lead').textContent] = first; $('ours').hidden = true; cards.forEach(c => c.classList.remove('on')) } }).observe($('see'), { childList: true, subtree: true })
