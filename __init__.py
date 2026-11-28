"""Adds a "Words" column to the deck list: how many notes (words) each deck holds, subdecks included.
Read-only: only counts, never changes the collection."""
import json
from collections import defaultdict

from aqt import gui_hooks, mw


def _counts():
    col = mw.col
    names = {d.id: d.name for d in col.decks.all_names_and_ids()}
    ids = {name: did for did, name in names.items()}
    notes = defaultdict(set)
    # a card in a filtered deck still belongs to its home deck (odid)
    for did, odid, nid in col.db.all('select did, odid, nid from cards'):
        name = names.get(odid or did)
        while name:
            notes[name].add(nid)
            name = name.rpartition('::')[0]
    return {str(ids[n]): len(s) for n, s in notes.items() if n in ids}


def _inject(deck_browser, content):
    try:
        counts = _counts()
    except Exception:
        return
    content.tree += """
<style>.words-count{color:#888;padding-left:12px;text-align:end}</style>
<script>(function(){
  const c = %s;
  const h = document.querySelector('th.optscol');
  if (h && !document.querySelector('th.words-count')) {
    const th = document.createElement('th'); th.className = 'count words-count'; th.textContent = 'Words';
    h.parentNode.insertBefore(th, h);
  }
  document.querySelectorAll('tr[id]').forEach(tr => {
    const opts = tr.querySelector('td.opts');
    if (!opts || tr.querySelector('td.words-count')) return;
    const td = document.createElement('td'); td.className = 'words-count'; td.textContent = c[tr.id] || 0;
    tr.insertBefore(td, opts);
  });
})();</script>""" % json.dumps(counts)


gui_hooks.deck_browser_will_render_content.append(_inject)
