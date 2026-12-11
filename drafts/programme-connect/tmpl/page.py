# The shared page frame for the cell's pages (programme/, agents/, sessions/, programme/connect/).
# One function, page(), returns a whole document: head with the 14 share tags, canonical link, strict CSP,
# one stylesheet (assets/board.css), skip link, main and footer. No inline script or style, so the CSP needs
# no 'unsafe-inline'. Every value a caller passes as text is escaped here; body and parts are HTML built by
# tmpl/parts.py, which escapes its own values.
import html

E = html.escape
BASE = 'https://sovereignwebsite.github.io/Site__Agent__Programme-Manager'
AREA = '/factory/dinis-cruz/cl-8/'          # the cell's area under the site root
SITE_NAME = 'Programme Manager'
CARD = BASE + '/assets/share/card-1200x630.jpg'
LANE_HOST = 'https://dev.send.sgraph.ai'    # only the connect page and pages with lane.js may talk to it


def csp(lane=False):
    connect = "'self' " + LANE_HOST if lane else "'self'"
    return ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
            f"connect-src {connect}; base-uri 'none'; form-action 'none'")


def up(path):
    """Relative prefix from a page at AREA + path back to AREA, so the pages keep working if the site moves."""
    return '../' * len([p for p in path.strip('/').split('/') if p])


def page(*, title, description, path, body, mark='', footer='', scripts=(), lane=False):
    """path is relative to the area, e.g. 'programme/' or 'programme/connect/'. scripts are area-relative too."""
    url = BASE + AREA + path
    root = up(path)
    tags = ''.join(f'\n<script src="{E(root + s)}" defer></script>' for s in scripts)
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{E(csp(lane))}">
<meta name="referrer" content="no-referrer">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(SITE_NAME)}">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{E(url)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:image" content="{E(CARD)}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(SITE_NAME)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(description)}">
<meta name="twitter:image" content="{E(CARD)}">
<link rel="canonical" href="{E(url)}">
<link rel="stylesheet" href="{E(root)}assets/board.css">{tags}
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<main id="main">
{f'<p class="mark">{E(mark)}</p>' if mark else ''}
{body}
</main>
<footer><p>{E(footer)}</p></footer>
</body>
</html>
'''
