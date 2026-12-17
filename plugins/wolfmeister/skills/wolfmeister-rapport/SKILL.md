---
name: wolfmeister-rapport
description: Maakt rapporten in de huisstijl van Wolfmeister (navy/indigo/lime, Figtree en Space Grotesk, hero met KPI's, secties, staafdiagrammen, tabellen, slotband) als HTML-artifact of A4-pdf. Gebruik deze skill zodra iemand vraagt om een rapport, audit, maandrapport, analyse of overzicht "in onze huisstijl", "voor de klant", "als pdf" of "zoals het kannibalisatierapport", bijvoorbeeld een Search Console-, GA4-, SEO-, Google Ads- of website-rapport voor een klant van Wolfmeister.
---

# Wolfmeister-rapport in huisstijl

Rapporten voor klanten van webbureau Wolfmeister, in de huisstijl van de kannibalisatie-audit voor Solar Concept (2026). Schrijf in het Nederlands, tenzij anders gevraagd.

## Bestanden in deze skill

- `assets/TEMPLATE.html`: de huisstijl met ingebedde letters (117 kB) en een voorbeeld van elk onderdeel, met uitleg in commentaar. **Lees de body-markup en de commentaren** (alles na het stijlblok) voordat je begint, maar schrijf het stijlblok nooit zelf uit.
- `assets/TEMPLATE-licht.html`: dezelfde stijl, letters via Google Fonts (18 kB). Voor een artifact in de chat.
- `scripts/nieuw_rapport.py`: zet titel + stijlblok + jouw inhoud samen tot een rapportbestand.
- `scripts/make_pdf.py`: maakt er een A4-pdf van met headless Chrome, met geteste printregels, en controleert of de letters zijn ingebed.

## Werkwijze

1. **Bepaal** klant, onderwerp, periode en lezer (klant of intern). Vraag alleen door als dat echt onduidelijk is.
2. **Haal de data op, verzin niets.** Elk cijfer in het rapport komt uit een bron:
   - Wolfmeister Brain-connector: `google_list_properties` (juiste property), `gsc_search_analytics`, `gsc_list_sitemaps`, `gsc_inspect_url`, `ga4_run_report` (ook periodevergelijking), `gtm_get_container`, en `google_api_request` voor de rest.
   - Klantcontext en eerdere afspraken: `search_brain` (map `clients/<klant>/`).
   - Data van de gebruiker (exports, csv's).
   Ontbreekt data, zeg dat dan in het rapport of aan de gebruiker; vul nooit aan met schattingen die als feit lijken.
3. **Bouw de inhoud** met de onderdelen uit de template (hieronder). Opbouw: hero, 2 tot 6 secties, slotband, footer.
4. **Lever op**:
   - **Claude Code (met bestanden):** schrijf alleen de body-markup naar bv. `inhoud.html`, en dan:
     ```bash
     python3 <skill>/scripts/nieuw_rapport.py --titel "Rapportsoort · Klant" --body inhoud.html --out rapport/<naam>.html
     python3 <skill>/scripts/make_pdf.py rapport/<naam>.html
     ```
     Controleer de uitvoer van make_pdf: bij `[letters]` moeten Figtree en SpaceGrotesk staan.
     Bekijk daarna de pdf visueel (bv. pagina's rasteren met pymupdf): geen kop los onderaan een pagina, geen half lege pagina's (meer dan ongeveer 20% wit is het nakijken waard; de slotpagina mag rond 40% zitten).
   - **Chat (claude.ai):** maak een HTML-artifact op basis van `assets/TEMPLATE-licht.html`: neem de `<title>`, de fontlinks en het stijlblok letterlijk over en vervang de body door jouw inhoud. Voor een pdf: in de browser afdrukken naar pdf (A4, achtergrondafbeeldingen aan), of het rapport later in Claude Code met make_pdf.py omzetten.
5. **Deel niets openbaar.** Rapporten bevatten klantcijfers; artifacts en pdf's alleen delen met het team of de klant zelf.

## Onderdelen (classes uit de template)

- **Hero** (`.hero`): `.eyebrow` "Klant · Rapportsoort · maand jaar", `h1` met precies één `<em>` (lime) voor de kernconclusie, `.lede` van 2 tot 4 zinnen, **precies vier** `.kpi`'s in `.kpis` (`.v` waarde, `.v.warn` voor een probleemcijfer, `.l` label met optioneel `<span class="mono">` toelichting zoals "was 54,1"), en `.meta` met bron en meetperiode.
- **Sectie** (`section > .wrap`): altijd de keten `.seyebrow` → `h2` → `.sintro`. De `h2` beweert iets ("De vraag verschuift naar thuisbatterij"), geen categorie ("Zoekwoorden").
- **Conclusieblok** `.lead-card` (varianten `.lime` positief, `.alert` probleem): conclusie vet, dan onderbouwing. Mag over een pagina breken.
- **Kaartjes** `.cards` (3 naast elkaar, `.cards.two` voor 2) met `.card` > `.num`, `h3`, korte `p`. Kort houden: een kaartje breekt nooit.
- **Staafdiagram** `.charts` > `.chartbox` > `.ctitle`, rijen `.brow` (`.cat`, `.track` > `.bar` met `style="width:NN%"` of `.bar.q` voor de tweede reeks, `.val`), en altijd een `.axis` met de eenheid. Breedte = waarde / maximum × 100.
- **Tabel** in `.tablewrap`: cijferkolommen `class="n"`, URL's `td.u` met `<code>`, extra regel `<span class="pos">`. Labels: `.pill` met `p-ok`, `p-done` (groen), `p-weak`, `p-dup` (oranje), `p-cann` (rood), `p-hold` (grijs).
- **Slotband** `.closing`: `.seyebrow`, `h2`, 2 tot 4 zinnen, en `.takeaway` met precies één `<em>`: de zin die de klant onthoudt (een keuze of consequentie, geen samenvatting).
- **Footer**: "wolfmeister · Rapportsoort Klant · maand jaar" en de bronnen.

## Schrijfregels

- Geen em-dashes (—) in lopende tekst. Komma's, dubbele punten of twee zinnen. (Een streepje als leeg tabelvak mag.)
- Geen drieslagen als conclusie, en geen afgekapte antithese-fragmenten in koppen ("Niet X. Wel Y.").
- Niet over het rapport zelf schrijven ("in dit rapport", "in de vorige versie"). Begin bij de stand van zaken en bij wat er al gedaan is, met bewijs uit de data.
- Schrijf voor een lezer die de brondata niet kent. Leg vaktaal uit in gewone taal (vertoningen, CTR, positie, canonical, sessies).
- Nederlandse getalnotatie: 28.360, 41,8, 9,4%. Datums als "8 augustus – 4 september 2026" (en-dash tussen datums mag).
- Verifieer voordat je concludeert. Een lege cel of ontbrekende rij betekent zelden "bestaat niet"; check het.
- Conclusies eerst, details daarna. Elke sectie moet los te lezen zijn.
- Merkzoekopdrachten (de eigen naam) apart houden bij SEO-analyses; ze vertekenen klik- en CTR-cijfers.
- Wees eerlijk over wat niet gaat gebeuren en waarom; dat maakt de rest geloofwaardig.
