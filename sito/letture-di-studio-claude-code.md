# Per Claude Code · "Letture di studio" sul sito clepsi.it

Incolla questo testo in Claude Code, nella cartella del progetto del sito (quella da cui generi il sito pubblicato in archstefanomorelli-cell/clepsi.it).

---

Costruisci sul sito Clepsi la sezione **Letture di studio**, la rubrica di articoli di Clepsi (una lettura ogni due settimane, il mercoledì). Prima di toccare il codice, leggi come è fatto il progetto (layout, menu, piede, componenti, stili, come si genera e si pubblica) e riusa quello che c'è. Lavora su un ramo, fammi vedere il risultato in locale e pubblica solo dopo il mio OK.

## Riferimenti

- Mockup approvato: https://claude.ai/artifact/Lxrmm9Vb3dkxPjHZoVJ4nh, con tre tavole: "Letture di studio · indice", "Letture di studio · articolo n. 1" e "Modello della lettura" (i blocchi fissi di ogni articolo, segnati con le lettere A–O). Se non riesci ad aprirlo, segui la descrizione qui sotto.
- Contenuti: archivio GitHub archstefanomorelli-cell/clepsi-media, cartella `letture-di-studio/`. Ogni uscita ha una cartella `NN-cognome/` con un file `pagina.md`: è il file della pagina, frontmatter con i dati dei blocchi più il corpo in Markdown. Esempio completo: `letture-di-studio/01-manzoni/pagina.md`. Regole della rubrica: `letture-di-studio/MODELLO.md`, sezione "La pagina sul sito".

## Cosa costruire

1. **Menu.** Nel menu principale aggiungi "Letture di studio" subito **dopo "Risorse"** (desktop e menu mobile), con stato attivo (sottolineatura lime) sulle pagine della rubrica. Aggiungi il link anche nel piede.
2. **Contenuti.** Una collezione di contenuti `letture` (in Astro: content collection con schema zod) che contiene i file `pagina.md` copiati dall'archivio, rinominati `NN-slug.md`. Schema dal frontmatter dell'esempio: `numero`, `slug`, `bozza`, `data`, `minuti`, `titolo`, `parola_evidenziata`, `titolo_breve`, `attacco`, `fonte` (tipo, titolo, autori, editore_anno, breve), `elenco` (voci, evidenza: numeri delle voci da evidenziare; facoltativo), `numeri` (allora_anno, allora[], oggi[] con valore, testo, chiave facoltativo), `domanda_semplice`, `parola_domanda`, `domanda_lettori`, `link_linkedin`, `link_instagram` (possono essere vuoti), `fonti[]` (testo, url), `prossima` (data, tema).
3. **Uno script `npm run letture`** che copia nella collezione i `pagina.md` da una copia locale di clepsi-media (percorso in una variabile, es. `CLEPSI_MEDIA=../clepsi-media`, con `git pull` prima), così per pubblicare una lettura nuova bastano: script, build, push.
4. **Regola di pubblicazione.** In pagina compaiono solo le letture con `bozza: false` e `data` uguale o precedente al giorno della build. Le altre non generano pagine, né nell'indice né nella sitemap.
5. **Pagina indice** `/letture-di-studio/`, come la tavola "indice" del mockup:
   - testata scura con etichetta "La rubrica di Clepsi · ogni due settimane", titolo enorme "Letture di studio." con "studio" sottolineato in lime (come "mentre la fai." della home) e il testo di presentazione;
   - "Ultima lettura": la copertina generata (vedi blocco O) a sinistra con ombra lime sfalsata, a destra titolo con la parola evidenziata in oliva, attacco, riquadro "Dal libro" a bordo nero, pulsanti "Leggi la lettura" e "Anche su Instagram" (quest'ultimo solo se c'è `link_instagram`);
   - fascia "01 · 02 · 03" con il metodo (Una fonte che conta / I numeri, verificati / Una domanda per lo studio), testi come nel mockup;
   - "Tutte le letture": registro a righe con bordi neri da 2px (numero grande, data, titolo, fonte breve, stato "Da leggere"); su schermi stretti la tabella scorre in orizzontale dentro un riquadro. Le letture future non si mostrano;
   - fascia lime con la domanda dell'ultima lettura e il pulsante "Rispondi su LinkedIn" (solo se c'è `link_linkedin`);
   - **niente modulo di iscrizione via mail per ora** (lo aggiungiamo quando sceglieremo un servizio d'invio).
6. **Pagina della lettura** `/letture-di-studio/<slug>/`, come le tavole "articolo n. 1" e "Modello della lettura", a blocchi fissi:
   - A · testata a riquadri: "Letture di studio · n. N", data, minuti di lettura, "Online";
   - B · titolo grande con `parola_evidenziata` in oliva, poi l'attacco;
   - C · nella colonna di sinistra, scheda della fonte (fascia nera con `fonte.tipo`, poi titolo, autori, editore e anno);
   - D · sotto, l'indice "In questa lettura" generato dai titoli `##` del corpo più "Fonti", con ancore; poi i pulsanti di condivisione (LinkedIn, Instagram se c'è il link, "Copia il link");
   - E · il corpo: il primo paragrafo più grande con capolettera in Bricolage oliva;
   - F · sezioni `##` con i paragrafi;
   - al posto dei segnaposto nel corpo: `<!-- elenco -->` → G, elenco numerato con le voci in `elenco.evidenza` evidenziate (fondo lime chiaro, testo nero in grassetto); `<!-- numeri -->` → H, riquadro a due colonne "Allora · anno" (chiaro) e "Oggi" (nero, con il valore `chiave` in lime); `<!-- domanda-semplice -->` → I, citazione in Instrument Serif corsivo tra due righe nere, con `parola_domanda` sottolineata in lime. Un segnaposto assente = blocco assente;
   - L · in fondo al testo, riquadro lime "E nel vostro studio?" con `domanda_lettori` e "Rispondi su LinkedIn" (solo se c'è il link);
   - M · "Fonti": elenco di link da `fonti`;
   - N · fascia "Prossima lettura · data" con il solo tema (mai nomi), e il pulsante "Tutte le letture";
   - il piede del sito con l'invito "Prova l'app".
   Colonna di testo larga al massimo circa 760px, corpo 20px, interlinea ampia. Su telefono la colonna di sinistra va sopra il testo.
7. **Blocco O · copertina generata.** Nessuna immagine da preparare: un riquadro 4:5 nero con in alto "Letture di studio" e la data, il numero a due cifre grande con solo il contorno lime, `titolo_breve` su due righe con `parola_evidenziata` in lime, in basso `fonte.breve` e il marchio. Usala nell'indice e, se il progetto lo permette senza complicazioni, anche come immagine Open Graph generata in build (1200×630, stessa grafica). **Sul sito non vanno mai le tavole del carosello Instagram.**
8. **SEO e indicizzazione** (oggi le pagine del sito faticano a essere indicizzate, quindi curale bene): titolo e meta description da `titolo` e `attacco`, canonical, Open Graph, dati strutturati `Article` (autore e editore: Clepsi; data di pubblicazione = `data`), pagine nella sitemap, feed RSS `/letture-di-studio/rss.xml`, link interno alla rubrica dalla home o da "Risorse" se c'è un posto naturale.

## Stile

Usa i token e i font che il sito ha già: carta `#F6F5F1`, nero `#121214`, lime `#D4FF3A`, oliva `#4A5A00`, testo scuro `#2E2D33`, grigio `#55545C`, bordi chiari `#D9D7CF`; titoli in Bricolage Grotesque 800 con spaziatura stretta, testo in DM Sans, citazioni in Instrument Serif corsivo. Pulsanti a pillola come quelli del sito. Contrasti AA, link e pulsanti veri, layout che regge da 360px in su.

## Prima di pubblicare

Mostrami in locale indice e lettura n. 1 (desktop e telefono). Controlla: menu con "Letture di studio" dopo "Risorse", nessun segnaposto `<!-- … -->` visibile, i link vuoti nascosti, la lettura con `bozza: true` o data futura assente ovunque, sitemap e RSS aggiornati. Poi pubblica come pubblichi di solito il sito.

## Dopo

Scrivi nel README del progetto come si pubblica una lettura nuova (pull di clepsi-media, `npm run letture`, build, push). Se vedi un modo semplice per pubblicare automaticamente le letture alla loro data (per esempio una build programmata), proponimelo senza farlo.
