# Fizzwick: single-file brand shop

`fizzwick.html` is a complete, shoppable small-brand website in one file. Open it in any browser; it works offline. It makes no network requests at all: the fonts are embedded and every image and the map are inline SVG.

**Pages:** home, shop (filter + sort), 4 collections, 11 products, recipes and 6 recipe pages, story, stockists with an interactive map, wholesale application, FAQ with search, delivery, contact, bag (drawer + page, promo code `FIZZ10`), checkout with validation, order confirmation, 4 legal pages and a 404.

**Make it yours:** edit the data blocks at the top of the `<script>` in `src/index.html`: `BRAND`, `DELIVERY`, `PRODUCTS` (each has its own `color`), `COLLECTIONS`, `RECIPES`, `STOCKISTS`, `FAQS` and `LEGAL`. Then rebuild:

    python3 build.py        # inlines fonts/ into src/index.html -> fizzwick.html

**Before going live:**
- The checkout is a demo. No payment is taken and card details never leave the page. Wire the submit handler in `checkout()` to your payment provider.
- The contact and wholesale forms show a confirmation and offer a pre-filled email. Point them at your form backend if you have one.
- The legal text is a starting template. Have it reviewed for your jurisdiction.

Fonts: Anton and Space Grotesk, SIL Open Font License (see `fonts/`).
