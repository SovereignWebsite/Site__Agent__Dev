'use strict';
// components/starter.js — the short talk, the wall of keys, and the copy button of this page.
// The rows come from the starter picture (scripts/site/build-starter.mjs). The agent in the talk
// is made up. Answers live in this page only: nothing is sent and nothing is kept.
/* starter:talk *//* /starter:talk */

RM.components.starter = (function () {
  var el   = RM.components.dom.el;
  var ASK  = [['yes', 'Yes'], ['ask', 'Ask me first'], ['never', 'Never']];
  var by   = function (id) { return document.getElementById(id); };
  var rows = RM.data.talk, given = {};

  function button(text, cls, press) {
    var b = el('button', { type: 'button', 'class': cls }, [text]);
    b.addEventListener('click', press);
    return b;
  }

  // What was answered so far, and for each `never` how to stop it.
  function licence() {
    var list = by('licence-list');
    list.replaceChildren();
    by('licence').hidden = !Object.keys(given).length;
    ASK.concat([['', 'Not answered yet']]).forEach(function (a) {
      var these = rows.filter(function (r) { return (given[r.id] || '') === a[0]; });
      if (!these.length) return;
      list.appendChild(el('dt', null, [a[1]]));
      these.forEach(function (r) {
        list.appendChild(el('dd', null, a[0] === 'never'
          ? [r.can, el('small', null, ['To stop it: ' + r.to_stop_it])] : [r.can]));
      });
    });
  }

  function clear() { var t = by('talk'); while (t.children.length > 1) t.lastChild.remove(); }

  function ask(n, focus) {
    clear();
    var talk = by('talk'), box;
    if (n === rows.length) {
      var again = button('Start again', 'wa-b2', function () { given = {}; licence(); ask(0, true); });
      box = el('div', { 'class': 'wa-it' }, [
        el('strong', null, ['That is your licence so far. Is it right?']),
        el('p', null, ['A real one goes through all that your agent can reach, and says what it does not know.']),
        el('a', { 'class': 'wa-go', href: 'assets/starter/riskmandate-starter.png', download: 'riskmandate-starter.png',
                  'data-event': 'policy.taken', 'data-value': 'starter' }, ['Now with your own: take the picture']),
        again]);
      talk.appendChild(box);
      again.focus({ preventScroll: true });
      return;
    }
    var r = rows[n];
    var pick = el('div', { 'class': 'wa-pick', role: 'group', 'aria-label': r.can }, ASK.map(function (a) {
      return button(a[1], '', function () { given[r.id] = a[0]; licence(); ask(n + 1, true); });
    }));
    box = el('div', { 'class': 'wa-it' }, [
      el('p', null, [(n ? 'I can also:' : 'Here I can:') + ' (' + (n + 1) + ' of ' + rows.length + ')']),
      el('strong', null, [r.can]),
      el('p', null, ['What could happen: ' + r.could_happen]),
      pick]);
    talk.appendChild(box);
    if (focus) pick.firstChild.focus({ preventScroll: true });
  }

  function wall() {
    var keys = Array.prototype.slice.call(by('wall').querySelectorAll('button'));
    function open(which) {
      keys.forEach(function (k) {
        k.setAttribute('aria-expanded', String(k === which));
        by(k.getAttribute('aria-controls')).hidden = k !== which;
      });
    }
    keys.forEach(function (k) { k.addEventListener('click', function () { open(k); }); });
    by('wall').classList.add('on');
    open(keys.filter(function (k) { return k.hasAttribute('data-first'); })[0] || keys[0]);
  }

  function copy() {
    var b = by('copy'), q = by('say');
    b.hidden = false;
    b.addEventListener('click', function () {
      Promise.resolve().then(function () { return navigator.clipboard.writeText(q.textContent); })
        .then(function () { b.textContent = 'Copied'; },
              function () { getSelection().selectAllChildren(q); b.textContent = 'Selected: copy it now'; })
        .then(function () { setTimeout(function () { b.textContent = 'Copy the sentence'; }, 4000); });
    });
  }

  licence(); ask(0); wall(); copy();
})();


