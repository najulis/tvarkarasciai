# Lietuvos traukinių tvarkaraščiai

Puslapis: https://najulis.github.io/tvarkarasciai/

Pasirenki išvykimo ir atvykimo stotis bei metus ir matai, kiek traukinių per dieną važiavo, kiek truko kelionė, visą tvarkaraštį ir jo šaltinį. Duomenys nuo 1861 m. iki dabar, ne visi metai pilni.

## Kas kur

- `index.html` – paruoštas puslapis, kurį rodo GitHub Pages.
- `img/` – senų tvarkaraščių nuotraukos.
- `src/*.txt` – perrašyti tvarkaraščiai, po failą metams. `p` gale reiškia lenkišką tvarkaraštį, `k` ir `l` kitus tų pačių metų šaltinius.
- `src/skelbimai.txt`, `src/skelb/` – laikraščių žinutės, kuriose nurodytas tik vienas laikas, ir jų iškarpos.
- `src/app.js`, `src/page.html` – puslapio kodas ir išvaizda.
- `src/build.sh` – iš `src/` duomenų surenka `index.html` ir `img/`.
- `src/chk.py` – patikrina metų duomenis, pvz. `python3 chk.py 1935`.

## Duomenų formatas

- `S` – šaltinis su nuoroda.
- `T` – lentelės pavadinimas ir puslapis.
- `@` – stotys iš eilės, atskirtos `;`.
- toliau po eilutę traukiniui: numeris, važiavimo dienos ir laikai (`atvykimas/išvykimas`, jei žinomas stovėjimas). `*` reiškia, kad važiavo ne kasdien.
- `src/dienos.txt` – tikslios traukinių važiavimo dienos ir sezonas: `metai | numeriai | lietuviškai | angliškai`; puslapyje rodomas tik lietuviškas tekstas.

## Surinkimas

    pip install pillow pyarrow
    ./src/build.sh

Senų tvarkaraščių nuotraukų ir knygų teisės priklauso jų autoriams, šaltiniai nurodyti prie kiekvienos lentelės.
