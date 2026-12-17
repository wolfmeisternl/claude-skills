#!/usr/bin/env python3
"""
Zet een rapport in elkaar: <title> + het volledige stijlblok uit assets/TEMPLATE.html
(huisstijl met ingebedde letters) + de inhoud die je zelf schrijft.

    python3 nieuw_rapport.py --titel "GSC-maandrapport · Solar Concept" --body inhoud.html --out rapport.html

inhoud.html bevat alleen de body-markup (hero, secties, slotband, footer), zonder
<html>, <head>, <body> of <style>. Zo hoeft de 117 kB aan stijl en letters nooit
uitgeschreven te worden.
"""
import argparse
import html
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "TEMPLATE.html"

p = argparse.ArgumentParser()
p.add_argument("--titel", required=True)
p.add_argument("--body", required=True, help="bestand met alleen de body-markup")
p.add_argument("--out", required=True)
a = p.parse_args()

t = TEMPLATE.read_text(encoding="utf-8")
stijl = t.split("<style>", 1)[1].split("</style>", 1)[0]
body = Path(a.body).read_text(encoding="utf-8")
if "<style" in body or "<html" in body.lower() or "<body" in body.lower():
    sys.exit("De body mag geen <style>, <html> of <body> bevatten: alleen de inhoud.")
Path(a.out).write_text(f"<title>{html.escape(a.titel)}</title>\n<style>{stijl}</style>\n{body}", encoding="utf-8")
print(f"[klaar] {a.out}")
