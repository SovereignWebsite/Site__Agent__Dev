# Text with too little contrast: the shared colours, once for every page. python3 changes.py <the site>
# Not by hand in 138 pages: the four values stand in the head of each page and in the makers of pages. Code Apache 2.0.
import glob, os, re, sys
os.chdir(sys.argv[1])
SWAP = [
 (r'(--faint: *)#8A8780\b', r'\1#696660'),
 (r'(--green: *)#1A7F5A\b', r'\1#177350'),
 (r'(--gold: *)#B45309\b', r'\1#A84D08'),
 (r'(--fg-3: *)rgba?\([^)]*\)', r'\1#8A8A87'),
 (r'(--fg-3: *)#8A8780\b', r'\1#696660'),
 (r'([;{\"] *color: *)#1A7F5A\b', r'\1#177350'),
 (r'(\.btn-green:hover\{background: *)#16704f\b', r'\1#115C40'),
 (r'(\.ab-g\.expectation\{color:)#D98C3F', r'\1#95591A'),
 # the small label in a dark band: the lighter green, that the dot in it has already
 (r'(\.eyebrow\{[^}]*?;color:)var\(--green\)(;background:rgba\(26,127,90,\.18\))', r'\1var(--green-2)\2'),
]
D = ':is(.pcta,.phero,.hcta,.bcta,.acta,.final,.dark)'
# one line in each page, before the line of the foot: labels and links in a dark band
# a large heading keeps the green that it had
DARK = f'{D} :is(h1,h2) :is(.g,.it,em){{color:#1A7F5A}} {D} :where(.tag,.m-eyebrow,.rm,.chn){{color:var(--green-2)}} :where(.pcta,.phero) :where(p,.sub,.meta) a:not(.btn){{color:var(--green-2)}}\n'
FOOT = '.foot .wrap{'
# one page only: its own colours on its own dark cards
G, L = 'color:var(--green-2)', 'color:#8A8A87'
PAGE = {
 'acceptable': '.sg-dak{%s}' % L, 'plug': '.bphint,.bplabel,.pcr .pck{%s}' % L, 'brand': '.mk-card.dark .mk-size span{%s}' % L,
 'grant-gap': '.rm{%s} .hv-aud>span{%s} .mc-id,.mc-kicker,.mc-cell .k,.mc-cell em,.ct-head>span,[class^="mc-"] em{%s}' % (G, L, L),
 'lab-abp-flow': '.dark>.m-eyebrow{%s!important}' % G,
 'linkedin': '.li-chip.article{color:#177350!important}',
 'insurance': '.here>.chn{%s} .lad-band{opacity:1}' % G, 'licence-to-operate': '.here>.chn{%s}' % G, 'ramm': '.pyr-row-n{opacity:1}',
 'acceptance': '.brand .rm,.wrap>.eyebrow,.hero-copy .eyebrow,.ai .lab{%s} .bad{color:#EE8377!important} button.info{color:#E0913F!important} [data-id="RM-001"]>.lvl,[data-id="RM-002"]>.lvl{color:#EE8377!important} [data-id="RM-003"]>.lvl{color:#E0913F!important}' % G,
}
# "ghost" is made for a dark band, "ghost-dark" for a light one: three buttons had the wrong one, 1.1 to 1
ONCE = [
 ('abp-reviewed', 'btn-ghost" href="contact.html">Talk to us<', 'btn-ghost-dark" href="contact.html">Talk to us<'),
 ('early-adopters', 'btn-ghost" href="pricing.html">What the levels are<', 'btn-ghost-dark" href="pricing.html">What the levels are<'),
 ('early-adopters', 'btn-ghost-dark" href="contact.html">Write to a person<', 'btn-ghost" href="contact.html">Write to a person<'),
 ('paid-t1', 'btn-ghost" href="pricing.html">The four levels<', 'btn-ghost-dark" href="pricing.html">The four levels<'),
]
files = sorted(glob.glob('site/*.html') + [p for e in ('mjs', 'js', 'css', 'html') for p in glob.glob('scripts/site/**/*.' + e, recursive=True)])
lines = 0; total = [0] * len(SWAP)
for f in files:
    if f.startswith('scripts') and ('pdf' in f or 'pitch-deck' in f or 'business-card' in f or 'booth' in f): continue   # printed things: not looked at
    s = t = open(f).read()
    for i, (a, b) in enumerate(SWAP): t, n = re.subn(a, b, t, flags=re.I); total[i] += n
    if FOOT in t and '--green-2:' in t: t = t.replace(FOOT, DARK + FOOT, 1); lines += 1
    n = os.path.basename(f)[:-5]
    if f.startswith('site/') and n in PAGE: i = t.index('</style>'); t = t[:i] + PAGE[n] + '\n' + t[i:]
    for a, b, c in ONCE:
        if f == f'site/{a}.html': assert t.count(b) == 1, (a, b); t = t.replace(b, c)
    if t != s: open(f, 'w').write(t)
print(*total, 'lines', lines)
