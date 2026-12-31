# Cards for the guide's Facebook Page: one look, made by script (31 Dec 2026)

This folder holds the generator of the first 19 cards and their captions. The pinned introduction (card Main, caption captions/pin.txt) is on the Page since 31 Dec 2026, about 01:03Z. Only the operator posts on the Page.

## Run

    npm i @fontsource/playfair-display @fontsource/dm-sans playwright
    FBPAGE_FONTS=node_modules/@fontsource FBPAGE_MARK=<the site's favicon-512.png, repository root on main> FBPAGE_OUT=out python3 gen.py
    node render.cjs out/jobs.json

gen.py writes one plain HTML page per card (out/html), render.cjs writes the PNG at exact size (out/png) and prints one line per card: ok, or CHECK with what runs over. The two cards with a large numeral print CHECK for the numeral's own glyph box only: look at the picture.

## The look

- Colours: the mark's navy #0b2a52, gold #dbaf5d and green #02534a on the site's paper #fcfaf7 and #f5f0e8, ink #121a1d, soft text #46565b. Gold never carries small text on paper.
- Type: Playfair Display for headlines and numerals, DM Sans for everything else; lining numerals; no text under 22 px on a 1080 px card.
- The doorway: an arch-topped navy panel, taken from the house in the mark, holds the one number or the one question of a card.
- A series tab top left (START HERE, POSTED PRICES, THE STATE RECORD, FOR FAMILIES, ASK US) and a slide count top right on a carousel.
- Bottom left the mark and the name; bottom right the source line.
- Sizes: 1080x1350 for the feed; 1080x1920 for a short video, with the top 250 px and the bottom 400 px left free.

## Rules for a card and its caption

1. Every figure and every sentence of fact is copied from a live page of the guide on the day the card is made and read again on the day it is posted; the card names the source and, for a figure, the day it was read.
2. No photo, no face, no generated picture, no emoji.
3. No community is named on a card. Nothing is ranked or recommended.
4. A story card tells a situation many families meet, in the second person or as a general case. Never an invented person, quote, review or result presented as real; never a real family's details.
5. The caption ends with the standard default line, once. The link carries its own arrival note (?ref=fb-page-...).
6. A general card does not name where the author works and does not link the tour request (ops/operator/disclosure-policy.md, section 0).
