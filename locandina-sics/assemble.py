#!/usr/bin/env python3
"""Inlines the hand-drawn rope rule and the four line icons into poster.html."""
import pathlib
from icons import ICONS

# ── twisted rope rule, echoing the rope in the SICS lifebuoy ─────────
W, H, STEP = 172, 15, 11
strands = "".join(f'<path d="M{x},{H+3} L{x+13},-3"/>' for x in range(-16, W + 4, STEP))
rope = f'''<svg class="rope" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
    <defs><clipPath id="rp"><rect x="0" y="0" width="{W}" height="{H}" rx="7.5"/></clipPath></defs>
    <rect x="0" y="0" width="{W}" height="{H}" rx="7.5" fill="#EFD64A"/>
    <g clip-path="url(#rp)" stroke="#C4A415" stroke-width="2.3" stroke-linecap="round">{strands}</g>
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="6.5" fill="none" stroke="#A98D0B" stroke-width="1.7"/>
  </svg>'''

# ── drifting trail of paw prints ────────────────────────────────────
_paw = ('<g><ellipse cx="0" cy="6" rx="15" ry="12.5"/>'
        '<ellipse cx="-16" cy="-9" rx="6" ry="8" transform="rotate(-18 -16 -9)"/>'
        '<ellipse cx="-6" cy="-16" rx="6" ry="8.5" transform="rotate(-6 -6 -16)"/>'
        '<ellipse cx="6" cy="-16" rx="6" ry="8.5" transform="rotate(6 6 -16)"/>'
        '<ellipse cx="16" cy="-9" rx="6" ry="8" transform="rotate(18 16 -9)"/></g>')
_trail = [(1074, 448, 198, .70), (1020, 468, 208, .62), (968, 488, 200, .66),
          (914, 508, 212, .58), (862, 526, 202, .62), (812, 546, 210, .54)]
paws = ('<svg class="paws" viewBox="0 0 1169 1653" xmlns="http://www.w3.org/2000/svg">'
        + "".join(f'<g transform="translate({x},{y}) rotate({r}) scale({k})">{_paw}</g>'
                  for x, y, r, k in _trail) + '</svg>')

items = list(zip(["01", "02", "03", "04"], ICONS,
                 ["IL CANE BAGNINO", "IL CONDUTTORE", "IL PATTINO", "L'IMBRAGO"]))

kit = "\n      ".join(
    f'<div class="it"><div class="n">{n}</div>{svg}<div class="t">{t}</div></div>'
    for n, svg, t in items)

root = pathlib.Path(__file__).parent
html = (root / "locandina.html").read_text()
html = html.replace("<!--ROPE-->", rope).replace("<!--KIT-->", kit).replace("<!--PAWS-->", paws)
(root / "poster.html").write_text(html)
print("poster.html assembled —", html.count('class="it"'), "items, rope:", "clipPath" in rope)
