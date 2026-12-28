/* check.mjs: a picture (pixels) to what it says. It never says that a picture is safe, who made it, or that its front is right. */
import { readMessage } from './message.mjs'
import { isHello, readHello, elsewhere } from './hello.mjs'
import { drawMessage, findMessage } from './carrier.mjs'
import { drawFront, compareFront, FrontError } from './front.mjs'
/** For a picture of SGit Send that is not for this program: err.message says where to go. */
export class ElsewhereError extends Error { constructor(m) { super(m); this.name = 'ElsewhereError' } }
export const WARNINGS = {
    changed: 'The words drawn on this picture are not the signed ones.', shape: 'This picture was cut, or has something around it. What is drawn on it can differ from what is signed.', letters: 'This version cannot draw the letters of this message. What is drawn on the picture can differ from what is signed.',
}
/** Throws when there is no message that fits its signature. Else { kind, content, id, key, signer, warning, drawn }.
 *  Show the content, or drawn: the front, drawn again from what is signed (null when it cannot be). Never the picture that came.
 *  warning: a key of WARNINGS, or null. NULL IS NOT GOOD NEWS: the comparison does not see small changes, and nobody may be told that a front was checked. */
export async function checkPicture(picture) {
    const bytes = findMessage(picture), other = elsewhere(bytes); if (other) throw new ElsewhereError(other)
    const message = await (isHello(bytes) ? readHello : readMessage)(bytes); let drawn = null, warning
    try { drawn = await drawFront(message); const { status } = compareFront(picture, drawn, drawMessage(bytes).height); warning = status === 'same' ? null : status } catch (e) { if (!(e instanceof FrontError)) throw e; warning = 'letters' }
    return { ...message, warning, drawn }
}
