# Findings 2 and 6 of rm-141: notes on five pages, and one sentence about the method. No vault is changed. python3 changes.py <the site>. CC BY 4.0
# The words of the notes are from the second reader, cl-3.abp (account C).
import json, os, sys
os.chdir(sys.argv[1])
HREF = 'https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/e85ac6726f0f73199564f07e72fd3e7b4a00ef08/site/factory/dinis-cruz/account-c/licence/abp/second-readings/2026-12-31__rm-141-boundary-rows.md'
T, W = 'One thing here is wrong. Checked again on 31 December 2026.', 'This behaviour policy says that '
END = ' We did not try it in an account.'
NEW = {
 'claude-web-connectors': W + 'each connector is a boundary. A connector is a permission that you gave by clicking: it decides what Claude can reach, and stops nothing inside that. What does hold: the vendor keeps the token, so Claude can act as you only through that connector.',
 'gmail-readonly': W + 'a boundary stands in the way of reading your mail. What it names is the permission that you gave: it decides what can be reached, and stops nothing inside it. What does hold: with this permission Google lets it read, not send, change or delete, and the token stays with your assistant\u2019s maker.',
 'google-drive-readonly': W + 'a boundary stands in the way of reading your files. What it names is the permission that you gave: it reaches every file you own or that was shared with you, and stops nothing inside that. What does hold: with this permission Google lets it read, not change or delete, and the token stays with your assistant\u2019s maker.',
 'google-workspace-mcp': W + 'a boundary stands in the way of reading, sending and writing. What it names is the permission that you gave, and inside it nothing stops the server: it can read all mail and files, send mail and write documents. Whether the token is out of the agent\u2019s reach depends on the MCP client.',
}
M365 = ' This behaviour policy also says that a boundary stands in the way of reading, sending and searching. What it names is the permission that your administrator gave, and inside it nothing stops Claude. What does hold: it reaches only what you can already open, and the token stays with Anthropic.'
f = 'scripts/site/abp-page-notes.json'; s = open(f).read(); d = json.loads(s)
assert json.dumps(d, indent=2, ensure_ascii=False) + '\n' == s and not set(NEW) & set(d['notes'])
for k, t in NEW.items(): d['notes'][k] = {'title': T, 'text': t + END, 'link': 'How two readers judged each row', 'href': HREF}
m = d['notes']['claude-m365-connector']; a = 'Two things here are wrong. Checked again on 30 December 2026.'; b = ' This comes from Anthropic'
assert m['title'] == a and m['text'].count(b) == 1
m['title'] = 'Three things here are wrong. Checked again on 30 and 31 December 2026.'; m['text'] = m['text'].replace(b, M365 + b)
open(f, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
f = 'scripts/site/build-abp-pages.mjs'; s = open(f).read(); a = 'Only the last is a control.'; assert s.count(a) == 1
open(f, 'w').write(s.replace(a, a + ' A permission that you or your administrator gave is not a boundary for what it grants.'))
