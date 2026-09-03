#!/usr/bin/env python3
"""The four line icons. Imported by assemble.py; run directly to preview them."""
S = ('viewBox="0 0 100 100" fill="none" stroke="#FFF3E4" stroke-width="3.8" '
     'stroke-linecap="round" stroke-linejoin="round"')
R, Y = "#F2565D", "#EFD64A"

CANE = f'''<svg {S}>
  <path d="M26,30 C26,19 37,12 50,12 C63,12 74,19 74,30 L74,46
           C74,63 63,74 50,74 C37,74 26,63 26,46 Z"/>
  <path d="M26,27 C15,22 7,31 8,45 C9,58 17,65 26,61"/>
  <path d="M74,27 C85,22 93,31 92,45 C91,58 83,65 74,61"/>
  <path d="M37,53 C37,47 63,47 63,53 C63,65 57,72 50,72 C43,72 37,65 37,53 Z"/>
  <path d="M45,56 C45,52 55,52 55,56 C55,60 52,62 50,62 C48,62 45,60 45,56 Z"
        fill="#FFF3E4" stroke="none"/>
  <circle cx="39" cy="39" r="3.8" fill="#FFF3E4" stroke="none"/>
  <circle cx="61" cy="39" r="3.8" fill="#FFF3E4" stroke="none"/>
  <path d="M28,72 C36,83 64,83 72,72" stroke="{Y}"/>
  <circle cx="50" cy="86" r="4.2" stroke="{Y}"/>
</svg>'''

CONDUTTORE = f'''<svg {S}>
  <path d="M27,33 C28,17 37,8 50,8 C63,8 72,17 73,33"/>
  <path d="M21,33 H79" stroke="{Y}" stroke-width="5"/>
  <path d="M34,35 C34,50 41,58 50,58 C59,58 66,50 66,35"/>
  <path d="M16,94 C16,71 31,60 50,60 C69,60 84,71 84,94"/>
  <path d="M58,63 C67,70 70,78 68,84" stroke="{Y}"/>
  <circle cx="66" cy="88" r="5.5" stroke="{Y}"/>
</svg>'''

PATTINO = f'''<svg {S}>
  <path d="M4,52 C18,38 38,32 58,32 L84,32 C93,32 97,40 97,52
           C97,64 93,72 84,72 L58,72 C38,72 18,66 4,52 Z"/>
  <path d="M72,38 V66 M58,52 H86" stroke="{R}" stroke-width="7"/>
  <path d="M28,46 C28,39 39,39 39,46"/>
  <path d="M45,42 C45,35 56,35 56,42"/>
  <circle cx="14" cy="52" r="3.4" stroke="{Y}" stroke-width="3"/>
</svg>'''

IMBRAGO = f'''<svg {S}>
  <path d="M34,13 C34,4 66,4 66,13" stroke="{Y}" stroke-width="5"/>
  <path d="M38,15 L30,30 M62,15 L70,30" stroke="{Y}"/>
  <path d="M24,32 C24,25 76,25 76,32 L80,64 C80,81 67,93 50,93
           C33,93 20,81 20,64 Z"/>
  <path d="M22,48 H78" stroke="{Y}"/>
  <path d="M25,68 H75" stroke="{Y}"/>
  <rect x="42" y="60" width="16" height="13" rx="3" stroke="{R}" stroke-width="4"/>
</svg>'''

ICONS = [CANE, CONDUTTORE, PATTINO, IMBRAGO]

if __name__ == "__main__":
    import pathlib
    cells = "".join(f'<div class="c">{s}<span>{n}</span></div>' for s, n in
                    zip(ICONS, ["cane", "conduttore", "pattino", "imbrago"]))
    pathlib.Path("out/icons.html").write_text(f'''<!doctype html><meta charset="utf-8">
<style>body{{margin:0;background:#0A2542;display:flex;gap:24px;padding:24px;
font-family:system-ui;color:#fff}}
.c{{text-align:center}} svg{{width:200px;height:200px;display:block}}
span{{font-size:14px;letter-spacing:.1em}}</style>{cells}''')
    print("out/icons.html")
