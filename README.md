# 4kcollectionitalia-media

Pagina link in bio di @4kcollectionitalia e immagini dei post.

- `index.html`: la pagina. I titoli stanno nell'elenco `TITOLI`, una riga ciascuno; i campi sono spiegati lì sopra. Ordine, mesi, filtri, "In arrivo"/"Già uscite" e film in apertura si aggiornano da soli.
- `cover/`: copertine usate dalla pagina. `img/` e `video/`: contenuti dei post.
- `font/`: Bebas Neue e Roboto.

Aggiungere un titolo:

1. `python3 strumenti/copertina.py <foto o URL> "<titolo>"` crea la copertina e stampa i campi `img`, `colore`, ecc. (guardala prima di pubblicare). Senza foto si può saltare: compare un riquadro giallo con il titolo.
2. Aggiungi la riga in `TITOLI` con `titolo`, `info`, `data`, `link` e, se c'è un post, `post`.
3. `node strumenti/controlla.js` deve rispondere "tutto ok" prima del push.

Link diretto a un titolo (storie, messaggi): `node strumenti/controlla.js link`.
