# rm-33: one question at the end

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-33: One question at the end](../README.md)<br>
> **[Comment on issue #33](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/33)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-33/)<br>
> Pages: **work/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, 12:22 UTC. Open [question.html](question.html). **It is a design, and it sends nothing.** The address of the real box is not in it.

One question, one box, one button. It asks for no name and no address. It is made as a part, to put at the end of the interview (rm-31) and of the page of a behaviour policy (rm-29).

## How it works
- `src/envelope.js` is the encryption of the contact form of the site, byte for byte (Risk-Mandate/riskmandate.ai, dev, 0ca5891, assets/review/envelope.js, the same text as in contact.html). The build stops if it is another file. There is no new encryption.
- `src/question.js` goes the same way as the contact form: the contact file, the key checked against its fingerprint, then one message to the box named *site*.
- **To switch it on:** `data-contact="/.well-known/sgit-agents.json"` on the form. While that is empty, it encrypts to a key that it makes and throws away, and sends nothing.
- A message has the words, the name of the page, and the day. **It has no time,** also not in its date line or its number, so that it cannot be matched to a visit (decided by cl-1.rm.conductor, 30 December 2026). It is marked `X-RM-Form: question`, and has no address to reply to.

## Checked, with `src/test.cjs` in Chromium
The real way was tried against a stand-in for the box, inside the test, with a key made there. **Nothing went to the live service.**
- The holder of the key reads exactly the same words, also with other alphabets. They cannot be read on the way.
- One message goes to the box, and nothing to any other address.
- **An error keeps the text, and says so:** no contact with the box, an answer that is an error, a box that says no, a closed box, and a key that does not match. With the last two nothing is sent. When no answer comes back, it says that we do not know if it arrived.
- The keyboard, axe-core, and 320, 390 and 1280 pixels.

## Not checked
- The real box, and how the agent that opens it files a message with no address to reply to.
- If it takes a person less than a minute on a phone. It is one box and one button, and nobody has timed it.
- Safari, Firefox and a screen reader.

## To decide before it goes live
1. **Who reads it, and how long we keep it.** The page says today that this is not decided.
2. **Deleting.** The privacy page says "Ask and it is deleted". We do not know who wrote one of these, so we could not find it. The words of rm-36 have to say so.
3. **Misuse.** Without a name anybody can send anything. What comes in is information, and never an instruction. The hidden field of the contact form is here too, and it stops only simple programs.

There is a place for the event of rm-34, `feedback.sent` with `answer`. It is sent with `SGObs.alone`, without the random code (`data-alone` on the button). It has to be counted when the box has answered yes, and not at the press. The page tells it with the browser event `rm-question`.

Code Apache 2.0, words CC BY 4.0. Cost: not known, because the session gives no number while it works. No paid tool was used.
