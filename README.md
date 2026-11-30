# Bari Car Care — bozza sito servizi auto a Bari

Sito statico multipagina (nessuna build su Netlify): car detailing e servizi per l'auto a Bari e provincia.
Nome «Bari Car Care» provvisorio, fino alla scelta del dominio.

- Pagine generate da `tools/build.py` con i testi in `tools/content.py`:
  `cd tools && python3 build.py` riscrive `index.html`, le cartelle dei servizi, `preventivo/`, `privacy/` e `sitemap.xml`.
- `assets/` — stile, script, immagini, og.jpg · `fonts/` — font locali (Barlow Condensed, Manrope)
- noindex finché è bozza (`netlify.toml`, `robots.txt`, meta; `NOINDEX` in build.py)
- Testi tra [parentesi quadre] = da confermare.

Realizzato da ClickBari.
