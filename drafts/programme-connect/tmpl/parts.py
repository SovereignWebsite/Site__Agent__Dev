# Markup pieces the cell's pages share. ux owns what they contain and say; the designer owns how they look
# (assets/board.css). Every text value is escaped here. No inline style or script: classes only.
import html

E = html.escape

# Board states to classes, shared by every page.
STATE = {'running': 'ok', 'in progress': 'ok', 'done': 'ok', 'blocked': 'no', 'partly blocked': 'cond',
         'idle': 'muted', 'on hold': 'cond', 'waiting': 'cond'}


def state(text):
    key = str(text).split(' since')[0].strip().lower()
    return f'<span class="state {STATE.get(key, "muted")}">{E(str(text))}</span>'


def h(level, text, id_=None):
    attr = ' id="%s"' % E(id_) if id_ else ''
    return f'<h{level}{attr}>{E(text)}</h{level}>'


def p(text, cls=None):
    attr = ' class="%s"' % E(cls) if cls else ''
    return f'<p{attr}>{E(text)}</p>'


def link(href, text):
    return f'<a href="{E(href)}">{E(text)}</a>'


def items(values, empty='none'):
    values = [v for v in values if v]
    return '<ul>' + ''.join(f'<li>{E(str(v))}</li>' for v in values) + '</ul>' if values else E(empty)


def stats(pairs):
    """pairs: [(number, label)] as big tiles."""
    return '<div class="big">' + ''.join(f'<div><b>{E(str(n))}</b>{E(label)}</div>' for n, label in pairs) + '</div>'


def table(head, rows, caption=None):
    """head: column titles. rows: lists of cells; a cell is text, or ('html', markup) for markup a part made."""
    def cell(c):
        return c[1] if isinstance(c, tuple) and c and c[0] == 'html' else E(str(c))
    cap = f'<caption>{E(caption)}</caption>' if caption else ''
    th = ''.join(f'<th scope="col">{E(x)}</th>' for x in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="scroll"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def raw(markup):
    """Mark markup a part already made, for table cells."""
    return ('html', markup)


ACTIONS = (('answer', 'Answer'), ('decide', 'Decide'), ('comment', 'Comment'), ('ask', 'Ask'))


def item_card(item_id, title, detail, state_text=None, project=None, actions=True):
    """One thing on the board that may need Dinis. The action buttons stay hidden until lane.js finds a
    connected device; without it the card says how to connect."""
    acts = ''
    if actions:
        btns = ''.join(f'<button type="button" class="act" data-act="{a}" data-item="{E(item_id)}">{E(label)}</button>'
                       for a, label in ACTIONS)
        acts = (f'<div class="actions" hidden>{btns}</div>'
                '<p class="muted noconnect">Connect this device to answer from here.</p>')
    meta = ' '.join(x for x in (state(state_text) if state_text else '', E(project) if project else '') if x)
    return (f'<article class="item" id="item-{E(item_id)}" data-item="{E(item_id)}">'
            f'<h3>{E(title)}</h3>' + ('<p class="meta">%s</p>' % meta if meta else '') + f'<p>{E(detail)}</p>{acts}</article>')


def needs_you(cards, empty='Nothing waits on you right now.'):
    return '<section class="needs" aria-labelledby="needs">' + h(2, 'Needs you', 'needs') + (''.join(cards) or p(empty, 'muted')) + '</section>'


def chat_box():
    """The chat form; lane.js wires it. Hidden without a connected device."""
    return ('<section class="chat" aria-labelledby="chat" hidden>' + h(2, 'Chat with the programme manager', 'chat') +
            '<ol class="log" aria-live="polite"></ol>'
            '<label for="chat-text">Message</label><textarea id="chat-text" rows="3"></textarea>'
            '<button type="button" id="chat-send">Send</button><p id="chat-state" class="muted" aria-live="polite"></p>'
            '<p class="muted notice">What you send here goes to cl-8.programme-manager and may be acted on. '
            'Do not include anything private you would not want an agent to read.</p></section>')
