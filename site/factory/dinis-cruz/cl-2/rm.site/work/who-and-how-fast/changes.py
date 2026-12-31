# changes.py <the site>: no page says who answers or how fast, until somebody is named. Stands on work/contact, tree 47d65272.
# It stops when a sentence is not there as often as expected. Code Apache 2.0
import sys, datetime
W = sys.argv[1]; D = datetime.datetime.now(datetime.timezone.utc); DAY = f'{D.day} {D:%B %Y}'
M = '<a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>'
def put(f, *pairs):
    s = open(f'{W}/{f}').read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        assert s.count(a) == n, (f, s.count(a), a[:120]); s = s.replace(a, b)
    open(f'{W}/{f}', 'w').write(s)
again = lambda f: put(f, ('If you used it and heard nothing, please write to the address above.', 'If you used it, please write again to the address above: as far as we know, nobody reads what came through the form at the moment.'))
again('site/contact.html'); again('site/early-access.html')
put('site/early-access.html', ('We do not say here how fast we answer. No code?', 'No code?'))
put('site/privacy.html',
  ('<li><strong>Who can read it:</strong> whoever holds the key of that vault. The page promised that a person reads it within a working day. We do not promise that any more.</li>', '<li><strong>Who reads it:</strong> only the key of that vault opens it. The page promised that a person reads it within a working day. As far as we know, nobody reads these messages at the moment.</li>'),
  ('<li><strong>If you heard nothing, or want it deleted,</strong> write to <a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>.</li>', f'<li><strong>What you can do:</strong> write again, to {M}. If you want your message deleted, say so there.</li>'))

# ---- no promise of who or how fast, until somebody is named
put('site/pricing.html',
  ('A person writes back with the prompt and a reference for your behaviour policy.', 'You get the prompt and a reference for your behaviour policy.'),
  ('Every way in starts with a follow-up from a person within 24 hours of your first message: the prompt step, the first meeting, the engagement letter. If the record says we cannot keep that, the number moves here first.', 'Every way in starts with an email to us. What follows depends on the way in: the prompt step, the first meeting, or the engagement letter.'))
put('site/abp-reviewed.html',
  ('<h3>A person replies within a day</h3>', '<h3>You agree the two sessions with us</h3>'),
  ('<p>Not an automated mail: a reply from the reviewer or from us, naming who will run it, proposing two half-hour slots, and asking one question &mdash; which agent, in which deployment.', '<p>By email: who will run it, two half-hour slots, and one question &mdash; which agent, in which deployment.'),
  ('<b>Us</b> &middot; within 24 hours of your first message &middot; <a href="pricing.html">the commitment, written down</a>', '<b>You and us</b> &middot; by mail'),
  ('          <tr><td>First reply</td><td>Within 24 hours of your first message, from a person</td><td><a href="pricing.html">pricing.html</a>, this site</td></tr>\n', ''))
put('site/paid-t1.html', ('Write to a person. <span class="g">Not a form.</span>', 'Write to us. <span class="g">By email.</span>'), ('A person reads it and sends the file.', 'We send you the file by email.'))
for n, a, b in (('2', 'We follow up within 24 hours of the payment landing.', 'We follow up by email.'),
                ('3', 'We follow up within 24 hours of the payment landing; the corrected vault follows what the prompt produced.', 'We follow up by email; the corrected vault follows what the prompt produced.'),
                ('4', 'We follow up within 24 hours of the payment landing to book the first session; the vault after the second.', 'We book the first session with you by email; the vault after the second.')):
    put(f'site/paid-t{n}.html', (a, b), ('Write to a person. <span class="g">Not a form.</span>', 'Write to us. <span class="g">By email.</span>'),
        ('If nobody has followed up within 24 hours, email', 'If you have not heard from us, email'), (' A person reads it.</p>', '</p>'))
put('site/after-payment.html',
  ('A person follows up within 24 hours of the payment landing;', 'We follow up by email;'), ('A person follows up within 24 hours; the', 'We follow up by email; the'),
  ('A person follows up within 24 hours to book the first session;', 'We book the first session by email;'),
  ('The pages promise a person follows up within 24 hours. That person needs', 'The pages say that we follow up by email. Whoever does that needs'),
  (', or the 24 hours starts without us.', '.'), ("the follow-up mailbox is a person's.", 'the pages name one mailbox for what follows.'),
  ('<b>The wording is a commitment with a record.</b> Twenty-four hours is what the pages say. If it cannot be kept, the number moves on Pricing first, then on the pages, and the release note says so. The first orders will turn the commitment into a record.', f'<b>No time is promised now.</b> Until {DAY} these pages said that a person follows up within 24 hours. Nobody is named for that at the moment, so the pages do not say it.'),
  ('Without it the 24-hour follow-up at levels 2, 3 and 4 has no start.', 'Without it the follow-up at levels 2, 3 and 4 has no start.'))
put('site/summit-booth.html', (' Same day, usually within the hour.', ''))
put('site/privacy.html', ('An email is an email, <span class="g">and a person reads it.</span>', 'An email is an email. <span class="g">This is what we do with it.</span>'), ('so that a person can write to you and deliver', 'so that we can write to you and deliver'))
put('scripts/site/build-agents.mjs', ('a monitored mailbox', 'a mailbox', 2),
  ('A person reads it, or the reader files it and a person decides. Nothing is answered by an agent without a draft a person can see, and nothing is sent to anyone the account is not allowed to write to. Replies come from the same address.', 'Who can read it, and how long we keep it, is on <a href="/privacy.html#writing">the privacy page</a>. We do not promise a time for an answer.'),
  (' The vault is drained ${esc(ident.inbox.drained)}.', f' <strong>On {DAY}, as far as we know, nobody empties these lanes.</strong> Until this page says something else, please write by email.'))
