# step.py <the site> <folder with the two pictures>: the pictures, their tops, the data and the words. It stops when something is not as expected
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageChops
W, D = Path(sys.argv[1]), Path(sys.argv[2])
NEW = {'chatgpt': '8266d04e094dd6cdc52a042e9fc44c3fa6dbce5328d2eea03f973b56e5ac291a', 'claude': '9ba94ba90016d3ee294a4831cbc75cbc44f13aead17ccd63d8165beccce9e1af'}
OLD = {'chatgpt': '94bc476995d84b7fc56fb9f5a6a5db8d7cb5a33c22c85f56694c73d38148cb52', 'claude': 'ce446af0b1c60899aca2302eb298781c52fa9f3aed171209d8558aa1fd1b70e1'}
sha = lambda b: hashlib.sha256(b).hexdigest()
def put(p, pairs):
    s = p.read_text()
    for a, b in pairs:
        assert s.count(a) == 1, (p.name, s.count(a), a[:70])
        s = s.replace(a, b)
    p.write_text(s)
J = W / 'site/assets/just-a-chat'
for a in NEW:
    png = (D / f'just-chat__{a}__v8.png').read_bytes(); assert sha(png) == NEW[a], f'{a}: not the version 8 that was read'
    f = J / f'just-a-chat__{a}.png'; assert sha(f.read_bytes()) == OLD[a], f'{a}: the site has another picture'
    was, now = Image.open(f).convert('RGB'), Image.open(D / f'just-chat__{a}__v8.png').convert('RGB'); w, h = now.size
    scene = (62, 312, 934, 632); assert ImageChops.difference(was.crop(scene), now.crop(scene)).getbbox() is None, f'{a}: the scene is new, so make the previews again (share.cjs)'
    now.crop((0, 0, 980, 652)).resize((960, 639), Image.LANCZOS).save(J / f'{a}-top.webp', 'WEBP', quality=86, method=6)
    old = Image.open(f).size; f.write_bytes(png)
    put(W / f'scripts/site/apps/{a}.json', [(OLD[a], NEW[a]), (f'"width": {old[0]}, "height": {old[1]}', f'"width": {w}, "height": {h}')])
ASK = {"title": "Let an app always ask you", "how": "On the web, open Settings, then Plugins, then the app, such as your mail. Choose Permission, and then Always ask.", "does": "Then ChatGPT asks you before it reads or changes anything there, in all your chats. The app stays connected. Not every account or app has this switch.", "quote": "Always ask: ChatGPT asks before reading app information or making changes.", "page": "https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt"}
put(W / 'scripts/site/apps/chatgpt.json', [
    (' "best": [\n', ' "best": [\n  ' + json.dumps(ASK, ensure_ascii=False) + ',\n'),
    ('"Start a temporary chat, Unpersonalized"', '"For one chat: Temporary, then Unpersonalized"'),
    ('"does": "The page of the maker does not say what happens to apps such as your mail in that chat. We have not checked it.", "quote": null, "page": null',
     '"does": "The answer is a first look, and no proof. The page about this kind of chat does not say what happens to apps such as your mail, and we have not checked it.", "quote": "it doesn’t perform real technical checks", "page": "https://help.openai.com/en/articles/12548278"')])
put(W / 'scripts/site/build-app-pages.mjs', [
    ('In quotes: what you say to open it once.', 'In quotes: what you say to open it once. Once is one question and one result.'),
    ('<b>done</b> asks what it used.', '<b>done</b> makes it say what it used.')])
