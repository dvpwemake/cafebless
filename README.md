# cafebless.com

Password-gated decks for Tina's new salon. Each folder holds `index.html` (slide 1 in the clear + the gate), `deck.enc` and the share image. No password is stored in this repo.

| Address | Deck |
|---|---|
| `/` | for customers and merchants, 10 slides, no fundraising: investor slides 9, 10, 12 dropped and the wording adapted by `adapt-business.py` (owner 2026-12-08: moved here from /business/, which is gone) |
| `/invest/` | investor deck, 13 slides, its own password and share image |

`build.py <deck.html> <password> [<out dir> <url path> <title> <deck title>]` builds one folder from a deck, `gate-snippet.html` and `aes-js.min.js` (aes-js 3.1.2, MIT); `make-og-image.py <cover.png> <folder>/og-image.jpg` makes its share image. The plain decks are never committed (this repo is public).

```
python3 adapt-business.py <investor-deck.html> <tmp>/business.html
python3 build.py <tmp>/business.html <password> . / "Tina's New Salon" "Tina&rsquo;s New Salon"
python3 make-og-image.py <cover.png> og-image.jpg
```

The gate uses no WebCrypto, so it works on plain http as well as https. It is casual protection for a landing page, not strong security.

The encrypted deck is a separate file, `deck.enc`, fetched only after a password is typed. Keep `index.html` small (about 250 KB): Apple's link-preview engine (Messages) aborts on a 4.5 MB page with 'Frame load interrupted', and the shared link then shows no preview. Test after any change: build a tiny Swift tool around `LPMetadataProvider` and run it on the page.
