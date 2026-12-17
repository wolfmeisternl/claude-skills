# Wolfmeister Claude-skills

Gedeelde skills voor Claude Code en claude.ai van webbureau Wolfmeister.

## Skills

| Skill | Wat |
|---|---|
| `wolfmeister-rapport` | Rapporten in de huisstijl (navy/indigo/lime, Figtree en Space Grotesk) als HTML-artifact of A4-pdf. Combineert goed met de Google-tools in de Wolfmeister Brain-connector. Voorbeeld: `voorbeeld/solar-november-2026.pdf`. |

## Installeren

**Claude Code** (eenmalig per laptop):

```
/plugin marketplace add wolfmeisternl/claude-skills
/plugin install wolfmeister@wolfmeister
```

Bijwerken: `/plugin marketplace update wolfmeister`. Voor de pdf is Google Chrome (of Chromium/Edge) nodig.

**claude.ai** (chat): Instellingen → Capabilities → Skills → upload `dist/wolfmeister-rapport.zip`.
Maak die zip opnieuw na elke wijziging: `./bouw-zip.sh`.

## Gebruik

Vraag bijvoorbeeld: "Maak een maandrapport Search Console en GA4 voor Solar Concept over november, vergeleken met oktober, in onze huisstijl." Claude haalt de cijfers via de Brain-connector op en bouwt het rapport volgens de template.

## Onderhoud

- De huisstijl staat in `plugins/wolfmeister/skills/wolfmeister-rapport/assets/TEMPLATE.html` (letters ingebed) en `TEMPLATE-licht.html` (letters via Google Fonts, voor artifacts). Pas beide aan bij een stijlwijziging.
- Zet nooit de tekens `*/` in een CSS-commentaar in het stijlblok: dan sluit het commentaar te vroeg en vallen de kleurvariabelen weg (zo ging het mis met een regex-voorbeeld in de oorspronkelijke template).
- Printregels staan in `scripts/make_pdf.py` en zijn getest; controleer na een wijziging de pdf visueel.
