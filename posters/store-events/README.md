# Vánoční eventy na Google Play

Schváleno 19. 12. 2026. Navržené trvání: po schválení obchodem do 6. 1. 2027.

| Soubor | Co to je |
|---|---|
| `<slug>/play.jpg` | hlavní obrázek 1920×1080, bez textu |
| `<slug>/detail.jpg` | na výšku 1080×1920, bez textu |
| `<slug>/texts.json` | `name` do 30 znaků, `short` do 50, `long` do 120, klíč je jazyk |

- **kaceny**: vánoční skin z placeného balíčku Svátky a sezóny. Obrázky jsou složené z pozadí a kačen ve hře.
- **papanek**: vánoční cukroví. Play Console appce propagační obsah zatím nenabízí (19. 12.), podklady čekají. Obrázky a texty jsou převzaté z repa Papanek (`app/fastlane/christmas_images`, `christmas.yaml`).

Skutečná pole v Play Console (19. 12. 2026): krátký popis do 80 znaků (`short`, slouží jako titulek),
popis do 500 znaků (`play_desc`, nesmí opakovat krátký popis), obrázek 1920×1080 bez textu.
`name`, `long` a `detail.jpg` Play nepoužívá, jsou ve formátu pro App Store.
