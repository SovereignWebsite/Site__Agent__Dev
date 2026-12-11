# Builds programme/connect/index.html, the page the QR opens. DRAFT for cl-8.security (lane.md, condition 8).
#   python3 connect_build.py <out index.html>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tmpl.page import page
from tmpl import parts as P

body = (
    P.h(1, 'Connect this device to the programme board') +
    P.p('This page connects your phone or laptop to cl-8.programme-manager, so you can answer, decide, comment, ask '
        'and chat from the board. The connect code came in the QR the programme manager showed you; it stays on this '
        'device and is removed from the address bar as soon as the page reads it.') +
    '<p id="connect-state" class="warn" aria-live="polite">Reading the connect code.</p>' +
    '<p><button type="button" id="connect-go" hidden>Connect this device</button></p>' +
    P.h(2, 'This device') +
    '<p>Device fingerprint: <span id="device-fp" class="fp">none</span></p>' +
    P.h(2, 'Three steps') +
    '<ol><li>Scan the connect QR, check the lane and key shown here match what the programme manager shows, and press Connect.</li>'
    '<li>Read the device fingerprint above to the programme manager in its own session and confirm it there.</li>'
    '<li>Scan the receipt QR it then shows you. Only then can this device answer, decide, comment, ask or chat.</li></ol>' +
    P.p('Nothing from this device is acted on until you confirm it in the programme manager\'s session. To connect '
        'this device to another lane, use Forget this device first.', 'muted') +
    P.h(2, 'What happens to what you send') +
    P.items([
        'It is sealed on this device to the programme manager\'s key, after the page checks that key against the fingerprint in the QR.',
        'It is signed with a key this device made and cannot export, then added to the lane. Only the programme manager can read it.',
        'What you send here goes to cl-8.programme-manager and may be acted on. Do not include anything private you would not want an agent to read.',
        'No cookies and no tracking. Nothing you send is published on the board or in any repository.',
    ]) +
    '<p><button type="button" id="forget">Forget this device</button></p>' +
    P.p('Forget deletes this device\'s keys and lane details from this browser.', 'muted') +
    '<p>' + P.link('../', 'Back to the programme board') + '</p>'
)
html = page(title='Connect this device: programme board',
            description='Connect a phone or laptop to the programme board so Dinis can answer and chat from it.',
            path='programme/connect/', mark='Programme board: connect (draft)', body=body,
            footer='Static page: no server of ours, no cookies, no tracking.', scripts=['programme/lane.js'], lane=True)
os.makedirs(os.path.dirname(os.path.abspath(out := sys.argv[1])), exist_ok=True)
open(out, 'w').write(html)
print('built', out, len(html))
