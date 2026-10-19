# Locandina — "Battesimo dell'Acqua"

Dimostrazione dei Palombari della Marina Militare per il Campus Estivo
PoolTeam La Spezia ASD — lunedì 31 agosto 2026, ore 10:30,
presso la piscina del Circolo Sottufficiali Marina Militare di La Spezia.

## File pronti (`out/`)

| File | Uso |
|---|---|
| `locandina_A3.pdf` | stampa — A3 (297 × 420 mm) |
| `locandina_A3_300dpi.png` | stampa / ritocchi — 3507 × 4959 px, 300 DPI |
| `locandina_web.jpg` | WhatsApp, social, e-mail |

## Da completare prima di stampare

Due campi sono lasciati come segnaposto puntinato:

1. l'**indirizzo** del Circolo, nella fascia "DOVE";
2. i contatti per **"INFO E ADESIONI"**, nella fascia gialla in fondo.

## Come modificare

Il testo si cambia in `locandina.html`; l'emblema e le icone stanno in
`emblem.svg` e in `assemble.py`. Poi:

```sh
python3 assemble.py     # genera poster.html
node export.js          # riscrive i tre file in out/
```

`poster.html` è generato: non va modificato a mano.

## Struttura

```
locandina.html   sorgente (layout + testi)   ← si modifica questo
emblem.svg       emblema Palombari ridisegnato in vettoriale
assemble.py      inserisce emblema e icone → poster.html
export.js        esporta PDF / PNG / JPG
render.js        anteprima rapida
measure.js       stampa le coordinate dei blocchi (per la messa a punto)
fonts.css        Big Shoulders Display, Archivo, Special Elite (incorporati)
img/             foto ritagliate e logo scontornato
```

## Note

- L'emblema dei Palombari è stato **ridisegnato in vettoriale**: l'immagine
  fornita era una foto di un rivenditore con il watermark sopra l'emblema,
  non utilizzabile in stampa. Se il reparto fornisce il file ufficiale,
  sostituire `emblem.svg`.
- Il logo del Campus è stato scontornato dal fondo bianco (`img/logo_campus.png`).
- Font: Big Shoulders Display (titoli) e Archivo (tutto il resto),
  entrambi Open Font License. Il corpo del testo nella metà bassa è
  dimensionato per essere letto senza ingrandire: minimo 21 px in tela,
  cioè circa 15 pt su A3.
