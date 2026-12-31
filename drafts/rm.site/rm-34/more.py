# What the counting release changes in pages that came after it was first made. Run in the folder of riskmandate.ai.
def ed(p, l):
    s = open(p).read()
    for a, b in l:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    open(p, 'w').write(s)
ed('site/assets/count/steps.js', [("{ 'policy.taken': ['starter'] }", "{ 'policy.taken': ['starter', 'chat-claude', 'chat-chatgpt'] }")])
ed('scripts/site/build-app-pages.mjs', [
    ('class="ap-im" id="picture" ', 'class="ap-im" id="picture" data-event="policy.taken" data-value="chat-${slug}" '),
    ('<a href="${img}" download>Save the file</a>', '<a href="${img}" download data-event="policy.taken" data-value="chat-${slug}">Save the file</a>'),
    ("  for (const x of [...a.best, a.stays]) if (x.quote &&", "  for (const c of [a.colour, a.pale]) if (!/^#[0-9a-f]{6}$/i.test(c)) fail(`${a.file}: ${c} is not a colour`);\n  for (const x of [...a.best, a.stays]) if (x.quote &&"),
])
ed('site/privacy.html', [
    ('data-values="starter"><strong>You take the starter picture</strong>, with the button on <a href="what-can-your-agent-do.html">What can your agent do?</a>', 'data-values="starter chat-claude chat-chatgpt"><strong>You take a picture</strong>, with a button on <a href="what-can-your-agent-do.html">What can your agent do?</a>, <a href="claude.html">Just a chat, for Claude</a>, or <a href="chatgpt.html">for ChatGPT</a>. It says which one, and not what you do with it.'),
    ('and if it took the starter picture.', 'and which of our pictures it took.'),
    ('When you take the picture: that you did, and which one.', 'When you take a picture: that you did, and which one.'),
])
ed('site/index.html', [('.phero .meta a,.phero .sub a{color:var(--green-2)}', '.phero .meta a,.phero .sub a{color:var(--green-2)}.phero .meta a.btn-green{color:#fff}')])
ed('package.json', [('"generate": "node scripts/site/generate.mjs"', '"generate": "node scripts/site/count.mjs && node scripts/site/generate.mjs"'), ('"check": "node --test tests/site/*.mjs && ', '"check": "node --test tests/site/*.mjs && node scripts/site/count.mjs --check && ')])
L = open('.claude/onboarding/01-map.md').read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('| The starter picture |')); L.insert(i + 1, '| The count | `site/assets/count/` (three files), `privacy.html#counting` | sg-obs v1.6.4, byte for byte, with the config that cl-1.observability made (`scripts/site/count/site.json`). `count.mjs` puts it on the pages, and lists the ones that must not have it, and why. A new step goes into `steps.js` and into `privacy.html` in the same commit: `test_count.mjs` fails when the two differ. Run `count.mjs` after a page is made; `npm run generate` does |'); open('.claude/onboarding/01-map.md', 'w').write('\n'.join(L))
import os
if os.path.exists('site/see-inside.html'): ed('scripts/site/count.mjs', [("  '404.html': 'an address", "  'see-inside.html': 'people bring their own files there, and the page promises that it calls nobody',\n  '404.html': 'an address")])
if os.path.exists('site/see-inside.html'): ed('scripts/site/build-see-inside.mjs', [("readFileSync(join(SITE, 'pricing.html'), 'utf8'), abs", "readFileSync(join(SITE, 'pricing.html'), 'utf8').replace(/<!-- count -->[\\s\\S]*?<!-- \\/count -->\\n?/g, ''), abs")])   # never the counter, not even for a moment

# rm-140 (account B, 31 December 2026), numbers 1, 5, 14, 15, 18 and 26: sentences of the privacy and pricing pages that were not true any more. Each was read in its place first.
def li(name, was, now): return (f'<li><strong>{name}</strong> {was}</li>', now)
OLD_GET = 'your email address and whatever you put in the message. No form builder, no CRM sitting in between, and no automatic list.'
OLD_PAY = 'Payment happens at <a href="https://store.sgit.ai/" target="_blank" rel="noopener">store.sgit.ai</a> on the payment provider&rsquo;s own pages. This site never takes a payment, never sees a card number, and issues no order reference. <a href="https://store.sgit.ai/boundary/" target="_blank" rel="noopener">The boundary between the two sites</a> is published.'
OLD_ASK = 'what your agent is connected to, at the level of names, and what your team believed it had authorised. That is the whole of it.'
OLD_NEVER = 'credentials, tokens, keys, a seat in your environment, or the data your agent processes. Not at any level. Nothing we deliver sits in your request path, and we never connect to anything of yours.'
ed('site/privacy.html', [
    li('What we get:', OLD_GET, '<li><strong>What we get:</strong> your email address and whatever you put in the message. No form builder, and no automatic list.</li>\n        <li><strong>Who reads it:</strong> an AI agent of ours reads the mailbox, and Dinis Cruz, who runs RiskMandate, sees it too. We may keep a record of who wrote and what there is to do.</li>'),
    ('in a mailbox, like any other mail. Ask us to delete it and we will.', 'in a mailbox, like any other mail. Ask us to delete it, and any record that we made of it, and we will.'),
    ('nobody outside the people running this, and no advertiser or data broker, ever.', 'the companies whose services we use for it: Google, which runs the mailbox, and the company that runs the AI model of our agent. No advertiser or data broker, ever.'),
    ('<h2>The cart is not ours, <span class="g">and neither is your card.</span></h2>', '<h2>Nothing is paid here, <span class="g">and we never see your card.</span></h2>'),
    (OLD_PAY, 'Every way in starts with a conversation. No payment link has been issued for any of the four yet. This site never takes a payment, never sees a card number, and issues no order reference. When there are payment links, you pay on the payment provider&rsquo;s own pages.'),
    ('<strong>What reaches us from a purchase:</strong> the order reference', '<strong>What will reach us from a purchase:</strong> the order reference'),
    li('What we ask you for while doing the work:', OLD_ASK, '<li><strong>What we ask you for while doing the work</strong> depends on the <a href="pricing.html">level</a>. At £500: two files and a session record, which your agent writes, with your industry, your use case, and the details that you choose to give. At the other levels we agree it with you before we begin.</li>'),
    li('What we never ask for:', OLD_NEVER, '<li><strong>What we never ask for:</strong> credentials, tokens, keys, or the data your agent processes. Not at any level.</li>\n        <li><strong>If we connect to anything of yours:</strong> not at £500. Nobody needs access to anything there, and nothing we deliver stands between your agent and its work. At the higher levels we work with you on what you run, and from £5,000 that can include controls that do stand there, such as hooks. What we may see, and which controls you want, is agreed with you first.</li>'),
    ('<li><strong>At the corrected level,</strong> you run a prompt', '<li><strong>At £500,</strong> you run a prompt'),
    ('      </details>', '        <p>These passages about writing to us and about buying changed on the same day. They were out of date, or too short to be true.</p>\n'
        '        <blockquote>What we get: your email address and whatever you put in the message. No form builder, no CRM sitting in between, and no automatic list.</blockquote>\n'
        '        <blockquote>Who else sees it: nobody outside the people running this, and no advertiser or data broker, ever.</blockquote>\n'
        '        <blockquote>The cart is not ours, and neither is your card. Payment happens at store.sgit.ai on the payment provider’s own pages.</blockquote>\n'
        '        <blockquote>What we ask you for while doing the work: what your agent is connected to, at the level of names, and what your team believed it had authorised. That is the whole of it.</blockquote>\n'
        '        <blockquote>What we never ask for: credentials, tokens, keys, a seat in your environment, or the data your agent processes. Not at any level. Nothing we deliver sits in your request path, and we never connect to anything of yours.</blockquote>\n'
        '        <blockquote>At the corrected level, you run a prompt where your agent runs and send back what it produced.</blockquote>\n      </details>'),
])
ed('site/pricing.html', [
    ('<br><a href="https://store.sgit.ai/d/t3/" target="_blank" rel="noopener" style="font-size:12px">store page ↗</a>', ''),
    ('<br><a href="https://store.sgit.ai/d/t4/" target="_blank" rel="noopener" style="font-size:12px">store page ↗</a>', ''),
    ('Prices are in pounds and each level is one price, so the first two have pages at <a href="https://store.sgit.ai/" target="_blank" rel="noopener">store.sgit.ai</a>, where the paying happens on the payment provider\'s own pages. The store\'s own ledger says which levels have run for a paying buyer and which have not; the levels that remain were specified before any was sold, and the states above say so. Today every way in starts with a conversation: the store&rsquo;s pages for the first two say &ldquo;The payment link has not been issued yet&rdquo; (read 17 November 2026), and the third and fourth were always a conversation first.',
     'Prices are in pounds and each level is one price. No payment link has been issued for any of them yet (looked at on 31 December 2026), so every way in starts with a conversation. The levels were specified before any was sold, and the states above say which has never run.'),
])
