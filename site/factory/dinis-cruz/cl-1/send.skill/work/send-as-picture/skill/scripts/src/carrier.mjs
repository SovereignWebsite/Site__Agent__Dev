/* carrier.mjs: a message in a strip under a front, and back. A picture is { width, height, data } in RGBA, as ImageData is. */
import { drawStrip, readStrip } from './strip.mjs'
import { LIMITS } from './message.mjs'
export const WIDTH = 1600, LEAST_CELL = 6
export const SAY = {
    none: 'No strip was found in this picture. It may be another picture, or a copy that is too small.', damaged: 'There is a strip in this picture, and it cannot be read. Ask for the picture again, as a file.',
    newer: 'The strip in this picture was made by a newer version than this one.', refused: 'This picture was not read: it is too large, or it took too long.',
}
export class CarrierError extends Error { constructor(code) { super(SAY[code]); this.name = 'CarrierError'; this.code = code } }

/** The strip as a picture, at most WIDTH wide. Cells under 6 pixels were not read in every small JPEG copy, so they are refused. */
export function drawMessage(bytes) {
    if (bytes.length > LIMITS.bytes) throw new RangeError(`At most ${LIMITS.bytes} bytes`)
    const strip = drawStrip(bytes, { width: WIDTH, aspect: 4 }); if (strip.cell < LEAST_CELL) throw new RangeError('The cells would be too small')
    return strip
}
/** front: a picture that is WIDTH wide. The strip goes below it, in the middle. */
export function compose(front, bytes) {
    if (front.width !== WIDTH) throw new RangeError(`The front has to be ${WIDTH} wide`)
    const strip = drawMessage(bytes), height = front.height + strip.height, data = new Uint8ClampedArray(WIDTH * height * 4), left = (WIDTH - strip.width) >> 1
    data.set(front.data); for (let i = front.data.length; i < data.length; i += 4) data.set(strip.data.subarray(0, 4), i)          // the ground of the strip, to both edges
    for (let y = 0; y < strip.height; y++) data.set(strip.data.subarray(y * strip.width * 4, (y + 1) * strip.width * 4), ((front.height + y) * WIDTH + left) * 4)
    return { width: WIDTH, height, data }
}
/** The bytes in the first strip of a picture. */
export function findMessage(picture) { const r = readStrip(picture); if (r.status !== 'ok') throw new CarrierError(r.status); return r.bytes }
