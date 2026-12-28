# 4kcollectionitalia-media

Pagina link in bio di @4kcollectionitalia e immagini dei post.

- `index.html`: la pagina. I titoli stanno nell'elenco `TITOLI`, una riga ciascuno; i campi sono spiegati lì sopra. Calendario in apertura, ripiani dei mesi, pulsanti e film di partenza si aggiornano da soli.
- `cover/`: foto scontornate e strisce dei dorsi (`dorso-*`) usate dalla pagina. `img/` e `video/`: contenuti dei post.
- `font/`: Bebas Neue e Roboto.

Aggiungere un titolo:

1. `python3 strumenti/copertina.py <foto o URL> "<titolo>"` crea foto e dorso e stampa i campi `img`, `campo`, `rap`, ecc. Guarda il risultato: se lo sfondo grigio resta, usa `--soglia 160`; se il colore è uguale a quello dei film vicini, scegline un altro con `--campo`. Senza foto si può saltare: compaiono riquadro e dorso gialli con il titolo.
2. Aggiungi la riga in `TITOLI` con `titolo`, `info`, `data`, `link` e, se c'è un post, `post`.
3. `node strumenti/controlla.js` deve rispondere "tutto ok" prima del push.

Link diretto a un titolo (storie, messaggi): `node strumenti/controlla.js link`.

## Regole di design

- Apertura: timeline delle date in cima, sfondo pieno nel colore del film (`campo`), steelbook in 3D, giorno d'uscita gigante, un solo pulsante nero.
- Il resto è nero `#0e0e10`, giallo `#f4c22f`, titoli Bebas Neue, testo Roboto.
- Movimenti: solo spostamento, rotazione e dissolvenza, 100-300 ms, senza rimbalzi; spenti con "riduci movimento".
- Niente prezzi, sconti, timer o "ultimi pezzi" sulla pagina.
