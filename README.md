# Note Count (Anki add-on)

Adds a column to Anki's deck list showing how many **notes** (or **cards**) each deck holds, including its subdecks.

![Deck list with the extra column](screenshot.png)

- **Notes** (default): a note with 2 cards (front/back, reverse) counts once. Good for "how many words/facts do I have".
- **Cards**: every card counts. Good for "how much review work is in this deck".
- Parent decks include all subdecks; cards in filtered decks still count for their home deck.
- Read-only: it only counts and never changes your collection, so it never triggers a full sync.

## Settings
Tools → Add-ons → select the add-on → **Config**:

```json
{ "count": "notes", "column_title": "" }
```

- `count`: `"notes"` or `"cards"`
- `column_title`: empty = automatic ("Notes" / "Cards"), or your own label, e.g. `"Words"` (used in the screenshot).

![Config window](config.png)

Tested on Anki 26.9.

## Install
In Anki: **Tools → Add-ons → Get Add-ons…**, paste the code **`1430563050`**, then restart Anki.

AnkiWeb page: https://ankiweb.net/shared/info/1430563050

Or download `deck_word_count.ankiaddon` from this repo and double-click it.

## License
MIT
