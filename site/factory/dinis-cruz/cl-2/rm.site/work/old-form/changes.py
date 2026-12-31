# changes.py <the site>: the words on the old form, and the agents page. Stands on release 1.41.36, tree 47d65272. The words that stood on the 24 hours are in ../who-and-how-fast/, and wait.
# It stops when a sentence is not there as often as expected. Code Apache 2.0
import sys
W = sys.argv[1]
KNOWN = '31 December 2026'  # the day we were told that nobody empties the lanes. It is not the day of the release, and does not move with it
M = '<a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>'
def put(f, *pairs):
    s = open(f'{W}/{f}').read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        assert s.count(a) == n, (f, s.count(a), a[:120]); s = s.replace(a, b)
    open(f'{W}/{f}', 'w').write(s)
again = lambda f: put(f, ('If you used it and heard nothing, please write to the address above.', 'If you used it, please write again to the address above: as far as we know, nobody reads what came through the form at the moment.'))
again('site/contact.html'); again('site/early-access.html')
put('site/privacy.html',
  ('<li><strong>Who can read it:</strong> whoever holds the key of that vault. The page promised that a person reads it within a working day. We do not promise that any more.</li>', '<li><strong>Who reads it:</strong> only the key of that vault opens it. The page promised that a person reads it within a working day. As far as we know, nobody reads these messages at the moment.</li>'),
  ('<li><strong>If you heard nothing, or want it deleted,</strong> write to <a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>.</li>', f'<li><strong>What you can do:</strong> write again, to {M}. If you want your message deleted, say so there.</li>'))

# ---- the agents page, and the heading about email
put('site/privacy.html', ('An email is an email, <span class="g">and a person reads it.</span>', 'An email is an email. <span class="g">This is what we do with it.</span>'))
put('scripts/site/build-agents.mjs', ('a monitored mailbox', 'a mailbox', 2),
  ('A person reads it, or the reader files it and a person decides. Nothing is answered by an agent without a draft a person can see, and nothing is sent to anyone the account is not allowed to write to. Replies come from the same address.', 'Who can read it, and how long we keep it, is on <a href="/privacy.html#writing">the privacy page</a>. We do not say here how fast we answer.'),
  (' The vault is drained ${esc(ident.inbox.drained)}.', f' <strong>On {KNOWN}, as far as we know, nobody empties these lanes.</strong> Until this page says something else, please write by email.'))
