/* check.mjs: a picture (pixels) to what it says, and what was checked. It never says that a picture is safe, or who made it. */
import { readMessage } from './message.mjs'
import { drawMessage, findMessage } from './carrier.mjs'
import { drawFront, compareFront, FrontError } from './front.mjs'
/** Throws when there is no message that fits its signature. Else { kind, content, id, key, front: { status, places } }. status: 'same', 'changed', 'shape' (cut, or not alone), 'letters' (this version cannot draw it).
 *  Believe the content, and never the front: 'same' does not find a change as small as a comma. */
export async function checkPicture(picture) {
    const bytes = findMessage(picture), message = await readMessage(bytes); let front
    try { front = compareFront(picture, await drawFront(message), drawMessage(bytes).height) } catch (e) { if (!(e instanceof FrontError)) throw e; front = { status: 'letters', most: null, places: [] } }
    return { ...message, front }
}
