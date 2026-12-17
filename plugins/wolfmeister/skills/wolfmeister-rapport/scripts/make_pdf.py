#!/usr/bin/env python3
"""
Maakt een A4-pdf van een Wolfmeister-rapport (HTML-fragment volgens assets/TEMPLATE.html).

    python3 make_pdf.py rapport.html            -> rapport.pdf ernaast
    python3 make_pdf.py rapport.html --out x.pdf

Wrapt het fragment in een volledig document met printstijl en laat headless
Chrome/Chromium er een pdf van maken. De printregels hieronder zijn getest bij de
kannibalisatie-audit (Solar Concept, 2026); verander ze niet zonder te testen.
Controleert na afloop of de huisstijlletters (Figtree, Space Grotesk) in de pdf zitten.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KANDIDATEN = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
]


def vind_chrome() -> str:
    for k in KANDIDATEN:
        pad = k if k.startswith("/") else shutil.which(k)
        if pad and Path(pad).exists():
            return pad
    sys.exit("Geen Chrome, Chromium of Edge gevonden. Installeer Google Chrome.")


PRINT_CSS = """
<style>
@page { size: A4; margin: 12mm; }
html, body {
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
  background: #fff !important;
  font-size: 10.5pt;
}
.wrap { max-width: none !important; padding: 0 !important; }
.hero { padding: 26px 18px 22px !important; border-radius: 0; }
.hero .wrap { padding: 0 !important; }
.hero h1 { font-size: 26pt !important; }
.hero .lede { font-size: 11pt !important; }
.kpis { grid-template-columns: repeat(4, 1fr) !important; }
/* A4 valt onder het mobiele breekpunt (760px): kaartjes anders onder elkaar. */
.cards { grid-template-columns: repeat(3, 1fr) !important; }
.cards.two { grid-template-columns: repeat(2, 1fr) !important; }
.kpi .v { font-size: 15pt !important; }
section { padding: 20px 0 !important; break-inside: auto; }
/* Een kop of intro mag nooit als laatste op een pagina eindigen: dan staat de
   kop los van waar hij bij hoort en blijft de rest van het blad wit. Door de
   hele keten eyebrow > h2 > intro op break-after: avoid te zetten, verhuist
   het kopblok mee naar de pagina waar de inhoud begint. */
h2 { font-size: 16pt !important; break-after: avoid; }
h3 { break-after: avoid; }
.seyebrow { break-after: avoid; }
/* De intro blijft heel EN blijft aan de inhoud vastzitten. Alleen
   break-after volstaat niet: dan breekt de alinea zelf middenin een zin. */
.sintro { break-inside: avoid; break-after: avoid; }
/* Kleine blokken houden we heel; kaarten en conclusieblokken mogen intern
   breken. Getest: laat je een conclusieblok niet breken, dan schuift het in
   zijn geheel door en blijft er een half blad wit achter onder de kop. Dat
   kostte in de vorige versie pagina 9 bijna volledig. */
.chartbox, .brow, .kpis, .kpi { break-inside: avoid; }
.card { break-inside: avoid; }        /* korte kaartjes: altijd op één pagina */
.lead-card { break-inside: auto; }   /* lange conclusieblokken: mogen breken */
p, li { orphans: 2; widows: 2; }
table { font-size: 8.5pt; }
thead { display: table-header-group; }
tr, td, th { break-inside: avoid; }
.tablewrap { overflow: visible !important; }
.closing { padding: 30px 18px !important; }
.closing .wrap { padding: 0 !important; }
footer { padding: 16px 0 0 !important; }
a { text-decoration: none; }
</style>
"""


def main() -> None:
    p = argparse.ArgumentParser(description="Maakt een pdf van een Wolfmeister-rapport.")
    p.add_argument("bron", help="HTML-fragment van het rapport")
    p.add_argument("--out", dest="doel", help="pad van de pdf (standaard: naast de bron)")
    args = p.parse_args()

    bron = Path(args.bron)
    if not bron.exists():
        sys.exit(f"Bron niet gevonden: {bron}")
    html = bron.read_text(encoding="utf-8")
    if html.count("<style>") != 1:
        sys.exit("Het rapport moet precies één <style>-blok hebben (zie TEMPLATE.html).")
    doel = Path(args.doel) if args.doel else bron.with_suffix(".pdf")

    document = (
        '<!doctype html><html data-theme="light" lang="nl"><head>'
        '<meta charset="utf-8">'
        f'{html.split("<style>", 1)[0]}'
        f'<style>{html.split("<style>", 1)[1].split("</style>", 1)[0]}</style>'
        f'{PRINT_CSS}'
        '</head><body>'
        f'{html.split("</style>", 1)[1]}'
        '</body></html>'
    )
    with tempfile.TemporaryDirectory() as tmp:
        tijdelijk = Path(tmp) / "print.html"
        tijdelijk.write_text(document, encoding="utf-8")
        doel.parent.mkdir(parents=True, exist_ok=True)
        # --no-pdf-header-footer: anders staat het lokale bestandspad in de voettekst.
        cmd = [
            vind_chrome(), "--headless", "--disable-gpu",
            "--virtual-time-budget=20000",
            "--run-all-compositor-stages-before-draw",
            "--no-pdf-header-footer",
            f"--print-to-pdf={doel}",
            tijdelijk.as_uri(),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if not doel.exists():
            sys.exit(f"Geen pdf gemaakt.\n{r.stderr[-2000:]}")

    raw = doel.read_bytes()
    fonts = sorted({m.decode(errors="ignore").split("+")[-1] for m in re.findall(rb"/FontName\s*/([^\s/>]+)", raw)})
    print(f"[klaar] {doel}  ({len(raw) / 1024:.0f} kB)")
    print(f"[letters] {', '.join(fonts) or 'geen gevonden'}")
    if not any("Figtree" in f for f in fonts):
        print("[let op] Figtree zit niet in de pdf: gebruik TEMPLATE.html (ingebedde letters), niet de lichte variant.")


if __name__ == "__main__":
    main()
