# Deck Word Count (Anki add-on)

Adds a **Words** column to Anki's deck list showing how many notes (words) each deck holds, including its subdecks.

![Deck list with the Words column](screenshot.png)

- Counts notes, not cards, so a word with 2 cards (front/back, reverse) counts once.
- Parent decks include all subdecks; cards in filtered decks still count for their home deck.
- Read-only: it only counts and never changes your collection, so it never triggers a full sync.

No settings. Disable it under Tools → Add-ons to remove the column. Tested on Anki 26.9.

## Install
In Anki: **Tools → Add-ons → Get Add-ons…**, paste the code **`1430563050`**, then restart Anki.

AnkiWeb page: https://ankiweb.net/shared/info/1430563050

Or download `deck_word_count.ankiaddon` from this repo and double-click it.

## License
MIT
