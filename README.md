# Pescheria L'Ancora · website

One-page website for Pescheria L'Ancora, Via Marina 50, Fossacesia (CH). Fresh fish counter and takeaway kitchen, open since 2007.

Plain static HTML: no build step, no framework.

```
index.html        the whole site (styles inline, small script at the bottom for the mobile menu, menu tabs and reviews)
en/index.html     English version, generated: do not edit by hand
tools/crea_inglese.py  translations, and the script that writes en/index.html
favicon.ico, site.webmanifest, img/icona*   browser tab and home screen icons
img/anteprima-social.jpg   link preview for Facebook and WhatsApp (1200x630)
img/              logo, footer logo, wave pattern, fritto misto photo
design/tokens.json  colours, type and spacing from the L'Ancora design system
```

## English version

Edit `index.html` only, then run `python3 tools/crea_inglese.py` and commit both pages. The script stops and lists any Italian text that has no translation yet. Dish names stay in Italian with an English explanation underneath.

## Seasonal: New Year's Eve menu

The 31 December menu (`#capodanno`) and its banner hide themselves at midnight on 1 January 2027 (Rome time). To delete them, remove every block between `CAPODANNO` comments in `index.html` and `img/capodanno.svg`.

## Seasonal: January 2027 break

Closed 1 to 11 January 2027, reopening Tuesday 12 January. The blue banner and the holiday hours box hide themselves on 13 January 2027 (Rome time). To delete them, remove every block between `FESTIVITÀ` comments and the dated entries in the structured data, then regenerate the English page.

## Preview locally

Open `index.html` in a browser, or run `python3 -m http.server` in this folder and visit http://localhost:8000.

## Publish with GitHub Pages

1. Repository **Settings → Pages**.
2. Source: **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. The site goes live at `https://<user>.github.io/<repo>/` within a minute or two.

## Custom domain (e.g. pescherialancora.it)

1. In **Settings → Pages → Custom domain**, enter the domain. GitHub adds a `CNAME` file.
2. At the registrar, point DNS to GitHub Pages:
   - apex `@`: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `www`: CNAME to `<user>.github.io`
3. Tick **Enforce HTTPS** once the certificate is issued.

## Before going live

- Confirm opening hours, phone number and menu with the shop.
- Fonts load from Google Fonts. Under GDPR, self-hosting them is the safer option for an EU site.
- Add P.IVA and a privacy note in the footer if the accountant confirms they are required.
