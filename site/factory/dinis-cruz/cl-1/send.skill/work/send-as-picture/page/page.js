/* page.js: reads a picture that somebody chose. Everything in it is a stranger's text: it is only ever set as text, never as markup, an address or a button. */
import { checkPicture, WARNINGS } from './src/check.mjs'
import { words, NOT_SAID } from './src/words.mjs'
import { loadPicture } from './src/picture-file.mjs'
const $ = id => document.getElementById(id), KIND = { label: 'A label', knowledge: 'A small knowledge graph', hello: 'A hello: the key of somebody' }
const FILE = { ENOTPICTURE: 'This is not a picture.', EKIND: 'This kind of picture is not read here. Save it as PNG or JPEG.', EBROKEN: 'This picture is damaged.', ELARGE: 'This picture is too large.' }
let turn = 0
async function read(file) {
    const mine = ++turn; $('got').hidden = true; $('say').textContent = 'Reading the picture…'; let picture = null
    try {
        picture = await loadPicture(file); const r = await checkPicture(picture.pixels(4096)); if (mine !== turn) return
        $('kind').textContent = KIND[r.kind]; $('words').replaceChildren(...words(r).map(t => Object.assign(document.createElement('li'), { textContent: t })))
        $('signer').textContent = `The signature fits the key ${r.signer}. This page does not know whose key that is: ask the person, by another way, if it is theirs.`; $('not').textContent = NOT_SAID[r.kind === 'hello' ? 'hello' : 'message']
        $('warning').hidden = !r.warning; $('warning').textContent = r.warning ? `${WARNINGS[r.warning]} Believe the words below.` : ''
        $('again').hidden = !r.drawn; if (r.drawn) { const c = $('front'); c.width = r.drawn.width; c.height = r.drawn.height; c.getContext('2d').putImageData(new ImageData(r.drawn.data, r.drawn.width, r.drawn.height), 0, 0) }
        $('say').textContent = 'Read.'; $('got').hidden = false
    } catch (e) {
        if (mine !== turn) return
        const known = ['MessageError', 'CarrierError', 'CardError', 'ElsewhereError'].includes(e?.name); if (!known && !FILE[e?.code]) console.error(e)
        $('say').textContent = known ? e.message : FILE[e?.code] ?? 'A fault of this page, and not of your picture.'
    } finally { picture?.close() }
}
$('file').addEventListener('change', e => { const f = e.target.files[0]; e.target.value = ''; if (f) read(f) })
$('example').addEventListener('click', async () => { const i = document.querySelector('main img'), c = document.createElement('canvas'); await i.decode(); c.width = i.naturalWidth; c.height = i.naturalHeight; c.getContext('2d').drawImage(i, 0, 0); c.toBlob(b => read(new File([b], 'label.png', { type: 'image/png' }))) })
addEventListener('dragover', e => e.preventDefault()); addEventListener('drop', e => { e.preventDefault(); const f = e.dataTransfer.files[0]; if (f) read(f) })
