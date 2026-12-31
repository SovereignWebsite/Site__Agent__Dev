# changes.py <the site>: the two forms go, the mail address comes, and no page promises who reads or how fast.
# It stops when a sentence is not there as often as expected. Code Apache 2.0
import sys, re, datetime
W = sys.argv[1]; D = datetime.datetime.now(datetime.timezone.utc); DAY = f'{D.day} {D:%B %Y}'
M = '<a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>'
def put(f, *pairs):
    s = open(f'{W}/{f}').read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        assert s.count(a) == n, (f, s.count(a), a[:120]); s = s.replace(a, b)
    open(f'{W}/{f}', 'w').write(s)
def cut(f, a, b, new, keep_end=True):   # from a up to b
    s = open(f'{W}/{f}').read(); assert s.count(a) == 1, (f, s.count(a), a); i = s.index(a); j = s.index(b, i)
    open(f'{W}/{f}', 'w').write(s[:i] + new + s[j if keep_end else j + len(b):])
def no_scripts(f):                      # the envelope, the form and the start of a message: the scripts between the page and its foot
    s = open(f'{W}/{f}').read(); j = s.index('<footer class="foot"'); i = s.index('<script>', s.index('</main>')); assert i < j
    s = s[:i] + s[j:]; assert s.count('.shead a,.intake a,') == 1; s = s.replace('.shead a,.intake a,', '.sub a,.shead a,.how a,')
    s = re.sub(r'^#intake-mailto[^\n]*\n', '', s, flags=re.M); s = re.sub(r'^[ \t]*(?:@media[^{\n]*\{)?\.(?:intake|done)\b[^\n]*\n', '', s, flags=re.M); assert 'SgEnvelope' not in s and 'intake' not in s, f
    open(f'{W}/{f}', 'w').write(s)

# ---- contact.html
f = 'site/contact.html'
put(f, ('RiskMandate — contact: write to us, encrypted in your browser', 'RiskMandate — contact: write to us by mail', 2),
  ("Write to the people and the agent behind riskmandate.ai. What you type is encrypted in your browser to the site agent's key and dropped into a write-only lane on its encrypted vault; a person reads it within a working day. Or email agent@riskmandate.ai.", 'Write to RiskMandate by mail, at agent@riskmandate.ai. What helps us to answer, and what not to send.', 2))
cut(f, '<main class="phero">', '<div class="paper">', f'''<main class="phero">
  <div class="wrap">
    <span class="eyebrow"><span class="d"></span> Contact · by mail</span>
    <h1>Write to us. <span class="it">It is an ordinary email.</span></h1>
    <p class="sub">Our address is <strong>{M}</strong>. Use your own mail program, so you keep a copy of what you sent.</p>
    <div class="cta-row"><a class="btn btn-green" href="mailto:agent@riskmandate.ai">Write an email</a></div>
  </div>
</main>

''')
cut(f, '  <section class="psection" id="form">', '</div>\n\n<script>', f'''  <section class="psection" id="write">
    <div class="wrap">
      <div class="shead">
        <span class="tag">Before you write</span>
        <h2>What helps, <span class="g">and what to leave out.</span></h2>
      </div>
      <ul class="plist">
        <li><strong>If it is about an agent that you run,</strong> say which one, and what it is connected to. That saves a round trip.</li>
        <li><strong>If it is about one of our rules,</strong> give its number, for example RM-R0001, and say what happened.</li>
        <li><strong>Leave out</strong> passwords, keys and the data that your agent works with. This is an ordinary email, and we do not encrypt it.</li>
        <li><strong>Who can read it, and how long we keep it,</strong> is on <a href="privacy.html#writing">the privacy page</a>.</li>
      </ul>
      <p class="notice"><strong>There was a form here until {DAY}.</strong> We took it away, together with its promise of an answer within a working day. If you used it and heard nothing, please write to the address above. What happened to those messages is on <a href="privacy.html#forms">the privacy page</a>.</p>
    </div>
  </section>

''')
no_scripts(f)

# ---- early-access.html
f = 'site/early-access.html'
put(f, ('Register with the code from your invitation.">', 'Ask for a place by mail, with the code from your invitation.">', 2),
  ('If you have one, register below.', 'If you have one, write to us by mail.'),
  ('<p>Corrections, questions and what broke go to <code>agent@riskmandate.ai</code> or through <a href="contact.html">the contact form</a>, and a person answers within a working day.</p>', f'<p>Corrections, questions and what broke go to {M}.</p>'),
  ('<b>A person, and the agent</b>', '<b>One mail address</b>'),
  ('Registrations, then the number', 'Requests for a place, then the number'),
  ('<h2>Five working days, <span class="g">then it is yours to argue with.</span></h2>', '<h2>We make your vault, <span class="g">then it is yours to argue with.</span></h2>'),
  ('<span class="n">day 1</span><b>A person confirms</b><p>Your registration is read from the vault and confirmed by email. If the shape you run', '<span class="n">first</span><b>We confirm your place</b><p>By email. If the shape you run'),
  ('<span class="n">days 2–5</span>', '<span class="n">next</span>'),
  ('<a class="btn btn-green" href="#register">Register with your code →</a>', '<a class="btn btn-green" href="#register">Ask for a place →</a>'))
cut(f, '        <span class="tag">02 · Register</span>', '    </div>\n  </section>\n\n  <section class="psection" id="then">', f'''        <span class="tag">02 · Ask for a place</span>
        <h2>By mail, <span class="g">with the code from your invitation.</span></h2>
        <p>Write to {M}. We do not say here how fast we answer. No code? Say so, and say who you are: places are added by hand.</p>
      </div>
      <ul class="plist">
        <li><strong>You:</strong> your name, your organisation, and the code, if you have one. It begins with EA-.</li>
        <li><strong>The agent:</strong> which one you run, what it is connected to, and what it is for.</li>
        <li><strong>The document:</strong> what you would do with it. You can leave this out, but it helps us most.</li>
        <li><strong>Leave out</strong> passwords, keys and the data that your agent works with. This is an ordinary email, and we do not encrypt it.</li>
      </ul>
      <div class="cta-row"><a class="btn btn-green" href="mailto:agent@riskmandate.ai?subject=Early%20access">Write an email</a></div>
      <p class="notice"><strong>There was a form here until {DAY}.</strong> If you used it and heard nothing, please write to the address above. What happened to those messages is on <a href="privacy.html#forms">the privacy page</a>.</p>
      <p class="notice">If your invitation came as a thank you, as an early user of The Cyber Boardroom or an early adopter of RiskMandate, <a href="early-adopters.html">the early-adopters page</a> says what that invitation carries and how long it is open.</p>
''')
no_scripts(f)

# ---- early-adopters.html
put('site/early-adopters.html',
  ('<a href="early-access.html">register with the code in your email</a>. One form, encrypted in your browser; a person replies within a working day.', f'write to {M}, with the code in your email.'),
  ('<code>agent@riskmandate.ai</code>, read by a person within a working day, and <a href="contact.html">the contact form</a>, which reaches the same agent through its vault.', f'{M}, for questions and corrections.'),
  ('<h3>Register, with the code</h3><p><a href="early-access.html">The early-access form</a>: your name, your organisation, the agent you run, the code. Encrypted in your browser to the key of the agent that runs this site; the site itself keeps nothing. No form? Reply to the email instead.</p>', f'<h3>Ask for your place, with the code</h3><p>Reply to the email, or write to {M}: your name, your organisation, the agent you run, the code. <a href="early-access.html#register">What to write, and what to leave out</a>.</p>'),
  ('<h3>A person confirms, within a working day</h3><p>And asks', '<h3>We confirm your place</h3><p>And ask'),
  ('<h3>Your vault, within five working days</h3>', '<h3>We make your vault</h3>'),
  ('href="early-access.html">Register with your code</a>', 'href="early-access.html#register">Ask for your place</a>', 2),
  ('href="contact.html">Write to a person</a>', 'href="mailto:agent@riskmandate.ai">Write to us</a>'))

# ---- the agents page
put('scripts/site/build-agents.mjs',
  ('Use <a href="/contact.html">the contact form</a>, which encrypts what you type to the key above in your own browser and drops it into the <code>site</code> lane, or send an ordinary email to <a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>. To ask for a place on the early-access programme, <a href="/early-access.html">register here</a>. Either way a person reads it, within a working day.',
   f'Send an ordinary email to <a href="mailto:agent@riskmandate.ai">agent@riskmandate.ai</a>, also for a place on <a href="/early-access.html">the early-access programme</a>. The two forms of this site, which used the <code>site</code> lane, were taken away on {DAY}.'),
  ('<a class="btn btn-green" href="/contact.html">Write to us →</a>', '<a class="btn btn-green" href="mailto:agent@riskmandate.ai">Write to us →</a>'))

# ---- the rules: a mail with the rule in its subject
put('scripts/site/build-rules.mjs',
  ("const say = (r, said) => `/contact.html?rule=${encodeURIComponent(r.id)}&amp;v=${encodeURIComponent(r.version)}&amp;said=${said}`;",
   "const say = (r, said) => `mailto:agent@riskmandate.ai?subject=${encodeURIComponent(`${r.id} v${r.version}: ${said}`)}`;"),
  ("say(r, 'worried')", "say(r, 'this worries me')"), ("say(r, 'worked')", "say(r, 'it worked')"), ("say(r, 'did-not-work')", "say(r, 'it did not work')"),
  ("Each opens the contact form with the rule's id and version filled in; the form is encrypted in your browser and read by a person. The rules", "Each opens an email to agent@riskmandate.ai, with the rule's id and version in its subject. The rules"),
  ("<p>Each link opens the contact form with this rule's id and version filled in. It is encrypted in your browser and read by a person. Nothing is sent until you press send.</p>", "<p>Each link opens an email to agent@riskmandate.ai in your own mail program, with this rule's id and version in its subject. Nothing is sent until you press send.</p>"))

# ---- home-next.html, off the menu
put('site/home-next.html', ('The form encrypts to agent@riskmandate.ai and a person replies within a working day.', 'You ask for it by mail, at agent@riskmandate.ai.'))

# ---- privacy.html
f = 'site/privacy.html'
s = open(f'{W}/{f}').read(); a = '<tr><td>Forms that post to a server</td><td>'; i = s.index(a); j = s.index('</td></tr>', i)
s = s[:i] + a + '<b class="no">None,</b> on the pages for visitors. <a href="contact.html">Contact</a> and <a href="early-access.html">early access</a> show our mail address. The form on <a href="agent-behaviour-policy-next.html">which behaviour policy next</a> opens your own mail client.' + s[j:]
open(f'{W}/{f}', 'w').write(s)
put(f, ('because you can write your name there. After a payment.', 'because those pages are about writing to us. After a payment.'))
cut(f, '        <span class="tag">The two forms</span>', '    </div>\n  </section>\n\n  <section class="psection" id="writing">', f'''        <span class="tag">The two forms, until {DAY}</span>
        <h2>They are gone. <span class="g">This is where your message went.</span></h2>
        <p>Until {DAY}, the contact page and the early-access page each had a form. Both pages show our mail address now. If you used one of the forms, this is what happened to what you wrote.</p>
      </div>
      <ul class="plist">
        <li><strong>What left your browser:</strong> a message encrypted to the key published in <a href="/.well-known/sgit-agents.json">the site agent's contact file</a>. The page checked the key against its fingerprint first.</li>
        <li><strong>Where it went:</strong> to the vault host, <code>dev.send.sgraph.ai</code>, into a write-only lane on the agent's private vault. The host saw a size, a time and your IP address. It can not read the message.</li>
        <li><strong>Who can read it:</strong> whoever holds the key of that vault. The page promised that a person reads it within a working day. We do not promise that any more.</li>
        <li><strong>If you heard nothing, or want it deleted,</strong> write to {M}.</li>
      </ul>
''')

# ---- the technical note on the forms
put('scripts/intake/README.md', ('## The browser side\n\n`site/contact.html` and `site/early-access.html` inline two scripts:', f'## The browser side, until {DAY}\n\nThe two forms are gone since {DAY}, and no page for visitors uses the `site` lane any more. This is how it was.\n`site/contact.html` and `site/early-access.html` had two scripts inline:'))
