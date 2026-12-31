# Poster

## Účel
Barevné A4 plakáty série „Ananas&Bananas“ (appky z olin.now) k zalaminování: interaktivní editor v HTML, PDF přes Playwright a reklamní obrázky. Hlavní výstup je vánoční list (přední a zadní strana, jazyky cs, pt-BR, vi a další).

## Build a test
Vše ze složky `posters/`; gate ani testy v repu nejsou.
```
python3 -m venv .venv && .venv/bin/pip install playwright "qrcode[pil]" jinja2 pypdf pillow
.venv/bin/playwright install chromium
.venv/bin/python harvest.py                  # assets/ a harvest.json z olin.now
.venv/bin/python artifact/build_data.py      # obrázky do artifact/data.json
python3 artifact/build.py                    # složí artifact/plakatovna.html
.venv/bin/python build.py                    # PDF podle poster.json
.venv/bin/python artifact/pdf.py out/x.pdf cs   # vánoční list oboustranně (jazyky nebo all)
.venv/bin/python artifact/ads.py cs pt-BR vi    # Google Ads obrázky 1:1 a 1.91:1 do out/ads/
```

## Mapa
- `posters/artifact/` editor `template.html`, build skripty, `back.json` a `back-i18n.json` (zadní strana), `pdf.py`, `ads.py`.
- `posters/build.py`, `poster.json`, `templates/page.html`, `theme.css` dávkový build PDF; `qr.py` QR kódy.
- `posters/harvest.py` stahuje názvy, popisy, ikony a screenshoty z olin.now.
- `posters/store-events/` podklady vánočních eventů na Google Play (viz jeho README).
- `posters/out/` hotová PDF (jsou v gitu). `Prompts/00-POSTER_PLAN.md` plán.

## Invarianty
- Nový jazyk vánočního listu = další blok `XMAS` v `template.html` plus položka v `back-i18n.json`.
- Vánoční list bere appky z katalogu Ol1n Passu; QR vede na olin.now/pass. Příznak „v Passu“ musí odpovídat stavu v obchodě (StreamPoetry z Passu odešla).
- Jeden QR na appku pro oba obchody přes `olin.now/go/<slug>` (generuje repo `ol1n.now`).
- Změna `template.html` nebo `back*.json` vyžaduje přebuild `plakatovna.html` a znovu PDF; `data.json` a `back-data.json` jsou generované.

## Kam dál
`README.md`, `Prompts/00-POSTER_PLAN.md`, `posters/store-events/README.md`.
