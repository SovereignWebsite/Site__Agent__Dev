# mail.py <the site> <33|35>: the five new links to contact.html go to the mail address. It stops when something is not as expected. Code Apache 2.0
import sys
W, N = sys.argv[1:]; M = 'mailto:agent@riskmandate.ai'
def put(f, pairs):
    s = open(f'{W}/{f}').read()
    for a, b, n in pairs: assert s.count(a) == n, (f, s.count(a), a); s = s.replace(a, b)
    open(f'{W}/{f}', 'w').write(s)
if N == '33':
    put('site/abp-reviewed.html', [('<b>You</b>, on <a href="contact.html">the contact page</a>', f'<b>You</b> &middot; by mail to <a href="{M}">agent@riskmandate.ai</a>', 1),
                                   ('<a class="btn btn-ghost" href="contact.html">Talk to us</a>', f'<a class="btn btn-ghost" href="{M}">Talk to us</a>', 1)])
    put('scripts/site/build-reviewer-pages.mjs', [('<a class="btn btn-ghost" href="contact.html">Talk to us</a>', f'<a class="btn btn-ghost" href="{M}">Talk to us</a>', 1),
                                                  ('<a class="btn btn-green" href="contact.html">Talk to us</a>', f'<a class="btn btn-green" href="{M}">Talk to us</a>', 1)])
if N == '35':  # the foot of pictures.html is the foot of pricing.html, with one other link
    put('scripts/site/build-pictures.mjs', [("foot = abs(chrome.match(/<footer class=\"foot\">.*?<\\/footer>/s)[0]);", f"foot = abs(chrome.match(/<footer class=\"foot\">.*?<\\/footer>/s)[0]).replace('href=\"/contact.html\">Contact<', 'href=\"{M}\">Contact<');", 1)])
