"""Note Count: adds a column to the deck list with how many notes (or cards) each deck holds, subdecks included.
Settings (Tools > Add-ons > Config): "count" = "notes" or "cards"; "column_title" = your own label, empty = automatic.
Read-only: only counts, never changes the collection."""
import html
import json
from collections import defaultdict

from aqt import gui_hooks, mw

DEFAULTS = {"count": "notes", "column_title": ""}


def _config():
    conf = dict(DEFAULTS)
    conf.update(mw.addonManager.getConfig(__name__) or {})
    return conf


def _counts(by_cards):
    col = mw.col
    names = {d.id: d.name for d in col.decks.all_names_and_ids()}
    ids = {name: did for did, name in names.items()}
    found = defaultdict(set) if not by_cards else defaultdict(int)
    # a card in a filtered deck still belongs to its home deck (odid)
    for cid, did, odid, nid in col.db.all("select id, did, odid, nid from cards"):
        name = names.get(odid or did)
        while name:
            if by_cards:
                found[name] += 1
            else:
                found[name].add(nid)
            name = name.rpartition("::")[0]
    return {str(ids[n]): (v if by_cards else len(v)) for n, v in found.items() if n in ids}


def _inject(deck_browser, content):
    try:
        conf = _config()
        by_cards = str(conf.get("count", "notes")).lower() == "cards"
        title = conf.get("column_title") or ("Cards" if by_cards else "Notes")
        counts = _counts(by_cards)
    except Exception:
        return
    content.tree += """
<style>.deck-size-count{color:#888;padding-left:12px;text-align:end}</style>
<script>(function(){
  const c = %s;
  const h = document.querySelector('th.optscol');
  if (h && !document.querySelector('th.deck-size-count')) {
    const th = document.createElement('th'); th.className = 'count deck-size-count'; th.textContent = %s;
    h.parentNode.insertBefore(th, h);
  }
  document.querySelectorAll('tr[id]').forEach(tr => {
    const opts = tr.querySelector('td.opts');
    if (!opts || tr.querySelector('td.deck-size-count')) return;
    const td = document.createElement('td'); td.className = 'deck-size-count'; td.textContent = c[tr.id] || 0;
    tr.insertBefore(td, opts);
  });
})();</script>""" % (json.dumps(counts), json.dumps(html.unescape(str(title))))


gui_hooks.deck_browser_will_render_content.append(_inject)
