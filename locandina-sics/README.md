# Locandina — "Cani da Salvataggio"

Dimostrazione della Scuola Italiana Cani Salvataggio (SICS) per il Campus
Estivo PoolTeam La Spezia ASD — lunedì 7 settembre 2026, ore 10:00,
presso la piscina del Circolo Sottufficiali Marina Militare di La Spezia.

Stessa famiglia grafica della locandina dei Palombari (`../locandina`):
linea di galleggiamento, carta avorio sopra, acqua profonda sotto.
Qui l'accento passa al rosso e al giallo del salvagente SICS.

## File pronti (`out/`)

| File | Uso |
|---|---|
| `locandina_sics_A3.pdf` | stampa — A3 (297 × 420 mm) |
| `locandina_sics_A3_300dpi.png` | stampa / ritocchi — 3507 × 4959 px, 300 DPI |
| `locandina_sics_web.jpg` | WhatsApp, social, e-mail |

## Da completare prima di stampare

L'**indirizzo** del Circolo, nella fascia "DOVE".

## Come modificare

Il testo si cambia in `locandina.html`; le icone stanno in `icons.py`
(`python3 icons.py` ne genera un'anteprima in `out/icons.html`). Poi:

```sh
python3 assemble.py     # genera poster.html
node export.js          # riscrive i tre file in out/
```

`poster.html` è generato: non va modificato a mano.

## Struttura

```
locandina.html   sorgente (layout + testi)   ← si modifica questo
icons.py         le quattro icone disegnate a mano (+ anteprima)
assemble.py      inserisce corda, impronte e icone → poster.html
export.js        esporta PDF / PNG / JPG
render.js        anteprima rapida
measure.js       stampa le coordinate dei blocchi (per la messa a punto)
fonts.css        Big Shoulders Display e Archivo (incorporati)
img/             foto ritagliate e loghi scontornati
```

## Note

- Il logo SICS è stato scontornato dal fondo bianco: il flood fill parte
  dal bordo, così i settori bianchi del salvagente restano pieni.
- La foto di gruppo arrivava ruotata (EXIF orientation 6) ed è stata
  raddrizzata.
- La foto della vasca nella fascia "DOVE" è quella del Circolo, non quella
  della dimostrazione: la seconda è di un'altra piscina e usarla come
  "dove" sarebbe fuorviante.
- Le foto ritraggono minori: prima di stampare o pubblicare, verificare le
  liberatorie. Il taglio della foto grande esclude i volti; nella cartolina
  piccola i visi sono a pochi pixel.
