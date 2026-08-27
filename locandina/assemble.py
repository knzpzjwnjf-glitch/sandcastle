#!/usr/bin/env python3
"""Inlines the hand-drawn emblem + equipment icons into poster.html."""
import pathlib

S = 'viewBox="0 0 100 100" fill="none" stroke="#A6DFEC" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"'
Y = "#F5C518"

elmo = f'''<svg {S}>
  <path d="M13,85 C13,70 27,64 50,64 C73,64 87,70 87,85"/>
  <path d="M13,85 C30,92 70,92 87,85"/>
  <rect x="26" y="54" width="48" height="10" rx="5"/>
  <path d="M27,55 C27,25 37,10 50,10 C63,10 73,25 73,55"/>
  <circle cx="50" cy="38" r="12.5" stroke="{Y}"/>
  <circle cx="30" cy="36" r="6"/><circle cx="70" cy="36" r="6"/>
  <circle cx="50" cy="16" r="4.4"/>
  <g fill="#A6DFEC" stroke="none">
    <circle cx="29" cy="86" r="2.5"/><circle cx="50" cy="88.5" r="2.5"/><circle cx="71" cy="86" r="2.5"/>
  </g>
</svg>'''

bombole = f'''<svg {S}>
  <rect x="25" y="30" width="21" height="58" rx="10.5"/>
  <rect x="54" y="30" width="21" height="58" rx="10.5"/>
  <path d="M35.5,30 V21 H64.5 V30"/>
  <circle cx="50" cy="14" r="5.6" stroke="{Y}"/>
  <path d="M46,48 H54"/><path d="M46,64 H54"/>
</svg>'''

ombelicale = f'''<svg {S}>
  <ellipse cx="48" cy="56" rx="30" ry="22"/>
  <ellipse cx="48" cy="56" rx="15" ry="10"/>
  <path d="M70,41 C 80,29 78,18 68,12"/>
  <rect x="61" y="4" width="15" height="12" rx="2.5" stroke="{Y}"/>
  <path d="M26,71 C 16,81 20,90 31,92"/>
</svg>'''

sagola = f'''<svg {S}>
  <rect x="31" y="8" width="30" height="54" rx="15"/>
  <path d="M39,14 V56"/>
  <path d="M48,42 C 48,62 27,60 27,73 C 27,86 50,83 63,91" stroke="{Y}"/>
</svg>'''

items = [
    ("01", elmo, "ELMO DA<br>PALOMBARO",
     "Il casco rigido che permette di respirare e parlare sott'acqua."),
    ("02", bombole, "AUTORESPIRATORE",
     "Le bombole che il palombaro porta con sé durante l'immersione."),
    ("03", ombelicale, "OMBELICALE",
     "Il fascio di cavi che dalla superficie porta aria, luce e voce."),
    ("04", sagola, "SAGOLA DI<br>SICUREZZA",
     "Il collegamento diretto con la squadra che resta in superficie."),
]

kit = "\n      ".join(
    f'<div class="it"><div class="n">{n}</div>{svg}'
    f'<div class="t">{t}</div><div class="p">{p}</div></div>'
    for n, svg, t, p in items)

root = pathlib.Path(__file__).parent
html = (root / "locandina.html").read_text()
emblem = (root / "emblem.svg").read_text().strip()
html = html.replace("<!--EMBLEM-->", emblem).replace("<!--KIT-->", kit)
(root / "poster.html").write_text(html)
print("poster.html assembled —", html.count('class="it"'), "kit items,",
      "emblem:", "PALOMBARI" in emblem)
