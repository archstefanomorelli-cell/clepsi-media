# Letture di studio · modello della rubrica

Rubrica di Clepsi decisa con Stefano il 5/12/2026. Ogni uscita parte dal lavoro di una persona riconosciuta da architetti e ingegneri (un libro, un'intervista, una ricerca, un progetto), lo collega a un problema concreto dello studio (tempo, commesse, compensi, organizzazione) e chiude con una domanda ai lettori. Serve a dare spessore culturale a Clepsi e a creare un gancio: dopo l'uscita Stefano scrive di persona alla persona citata, con il link. Collegata al percorso con tre studi riconosciuti (STATO.md, sezione "Percorso con tre studi riconosciuti").

L'uscita n. 1 (cartella `01-manzoni/`) è il modello per tono, struttura, lunghezza, tavole e controlli. Prima di preparare un'uscita nuova si rileggono `01-manzoni/articolo.md`, `01-manzoni/tavole.json` e `01-manzoni/didascalia.md`.

## Calendario

Ogni due settimane, il mercoledì. Si salta la settimana tra Natale e Capodanno.

| N. | Uscita | Persona / opera | Gancio per | Stato |
|---|---|---|---|---|
| 1 | gio 17/12/2026 (spostata dal 16/12) | Beatrice Manzoni, Caporarello, Saviozzi · "L'architetto. Sette sfide manageriali" (Egea 2014, 2ª ed. 2019) | Beatrice Manzoni (nome A) | uscita il 17/12 (LinkedIn 9:00, Instagram 13:00; link in pagina.md) |
| 2 | mer 13/1/2027 | Daniele Devoti e Davide Zamuner (ArchiStrategy) · "Progetta lo studio non solo gli edifici. I 6 pilastri per uscire dal caos, difendere i margini e costruire uno studio che regge" (ZeL Edizioni, 2026). Stefano non ha letto il libro: si scrive solo da fonti pubbliche (scheda dell'editore, presentazioni, post e caroselli di ArchiStrategy su LinkedIn e Instagram, articoli del loro blog) e lo si dice nel messaggio | Devoti e Zamuner, ArchiStrategy (partner possibile: consulenti per studi, Padova) | pronta (31/12, in attesa dell'OK di Stefano; cartella `02-devoti-zamuner/`) |
| 3 | mer 27/1/2027 | Filippo Bricolo intervistato da Emilio Faroldi · "La professione dell'architetto" (https://re.public.polimi.it/retrieve/e0c31c11-44d9-4599-e053-1705fe0aef77/La%20professione%20dell%e2%80%99architetto.%20Emilio%20Faroldi%20intervista%20Filippo%20Bricolo.pdf) | Bricolo Falsarella (nome A) | da preparare |
| 4 | mer 10/2/2027 | Emilio Faroldi · l'architetto come "direttore d'orchestra" (EQUILIBRI 1/2018, https://re.public.polimi.it/bitstream/11311/1055458/1/emilio%20faroldi_EQUILIBRI.pdf) | Faroldi (nome C) e, di riflesso, Bricolo | da preparare |
| 5 | mer 24/2/2027 | TAMassociati · un loro scritto o intervento sul progetto e sullo studio (da cercare) | TAMassociati (nome A) | da preparare |
| 6 | mer 10/3/2027 | ifdesign o C+S Architects · un'intervista o un testo sulla professione (da cercare) | ifdesign / C+S (nomi A) | da preparare |

Riserva, dal percorso con tre studi riconosciuti (doc: https://claude.ai/artifact/9xhcSj4dSPceWq5V2UaaFu), da usare dopo la n. 6 o al posto di un nome senza testo adatto: Labics (Roma; Maria Claudia Clemente insegna alla Sapienza), Studio Albori (Milano), Andrea Barocci (ingegnere strutturista, autore su Ingenio, già presidente ISI · Ingegneria Sismica Italiana), Lorenzo Jurina (Politecnico di Milano, Tecnica delle costruzioni), Studio de Miranda Associati (Mario de Miranda, IUAV), Emilio Faroldi Associati, Archistrategy (consulenza e podcast per studi). Prima di scegliere un nome si ricontrollano ruoli e dati sulle fonti. I nomi A sono anche seguiti da Stefano su LinkedIn e commentati dal controllo del lunedì (STATO.md): l'uscita su di loro va coordinata con quei commenti, non deve sembrare un assedio.

Se per un nome non si trova un testo adatto, si sceglie un'altra persona riconosciuta (docenti, Ordini, CNAPPC, CNI, ricerche Cresme o Inarcassa) e si scrive il motivo nella colonna. Lo stato passa a "pronta" quando i file sono nell'archivio, a "uscita" quando Stefano conferma la pubblicazione.

## Cosa contiene ogni uscita

Una cartella `NN-cognome/` con:
- `articolo.md`: l'articolo per LinkedIn, con le fonti in fondo.
- `tavole.json` e le tavole `01-...jpg` … `07-...jpg`, generate con `python3 strumenti/tavole_letture.py letture-di-studio/NN-cognome` (font in `strumenti/fonts/`, serve Playwright con Chromium).
- `didascalia.md`: testo Instagram, titolo e anteprima LinkedIn.
- `messaggio.md`: il messaggio di Stefano alla persona citata, più cosa leggere prima di mandarlo.
- `pagina.md`: i dati per la pagina sul sito, con lo stesso frontmatter di `01-manzoni/pagina.md` (vedi "La pagina sul sito").
- Una bozza con note in Claude Docs (se il connettore c'è), con le sezioni: Prima di pubblicare (checklist), L'articolo, L'opera in breve, Fonti. Link in fondo ad `articolo.md`.

## L'articolo

- 600-900 parole. Titolo che è una tesi, non una domanda. Firma: *Clepsi*. Sottotitolo: *Letture di studio · n. N*.
- Apre con una scena o un fatto preciso preso dall'opera o dalla persona (n. 1: Koolhaas e la slide barrata).
- Poi l'opera: autori, anno, editore o testata, la tesi in parole nostre.
- Poi i numeri: com'era allora e com'è oggi, ogni numero con la sua fonte ufficiale (CNAPPC, Inarcassa, Cresme, CNI, ISTAT). Se un dato non è verificabile su una fonte aperta, non si usa.
- Poi il punto pratico: la domanda semplice dello studio (la commessa ci fa guadagnare? quante giornate ci sono andate?). Clepsi non si nomina mai nel testo, solo come firma. Si parla di giornate e mezze giornate, mai di ore come metodo.
- Chiude con una domanda ai lettori, al voi su LinkedIn.
- Mai citare più di una frase breve (sotto le 15 parole) per fonte: si parafrasa. Mai dire cosa contiene un libro oltre quello che risulta da indice, scheda dell'editore, recensioni o articoli degli autori. Mai inventare citazioni.
- Niente sconti, niente prezzi, niente link all'app nel testo. Il fondatore non compare.

## Le tavole Instagram (7, formato 1080x1350)

Stessa sequenza della n. 1:
1. `copertina`: la tesi in grande, una parola in oliva, sottotitolo; piede con l'opera e gli autori.
2. `testo`: la scena d'apertura (una parola o frase in grande, due paragrafi brevi).
3. `elenco` oppure `testo`: l'opera (titolo, editore, anno) e i suoi punti, con in evidenza quelli vicini al tempo e alle commesse.
4. `numeri`: allora.
5. `numeri`: oggi, con le fonti nel piede.
6. `testo`: la domanda semplice.
7. `domanda` (lime): la domanda ai lettori al tu, piede "L'articolo completo è su LinkedIn: link in bio."

Testi brevi: in una tavola al massimo 45 parole oltre al titolo. Dopo la generazione si guarda un foglio di prova con tutte le tavole e si sistema ciò che va a capo male o resta troppo vuoto (campo `px`).

## La didascalia Instagram

Al tu. Prima riga "Letture di studio · n. N", poi 2-3 paragrafi brevi (scena, tesi, domanda semplice), la domanda per i commenti, "L'articolo completo, con le fonti, è su LinkedIn: link in bio.", 3 hashtag. Niente sconti.

## Il messaggio alla persona citata

Lo manda Stefano in persona, dal suo profilo LinkedIn o per email, al lei, 2-3 giorni dopo l'uscita. Tre righe al massimo: chi è, che con Clepsi abbiamo scritto un articolo che parte dal suo lavoro, il link, e la richiesta di un parere ("se le sembra una lettura corretta"). Nessuna proposta dell'app. In `messaggio.md` si scrive anche cosa Stefano deve leggere prima di mandarlo.

## Pubblicazione

- Ordine del mercoledì (deciso da Stefano il 5/12/2026): prima il sito (8:30), poi LinkedIn (9:00), poi Instagram (13:00). Così per Google l'originale è clepsi.it, e i social possono portare alla pagina della lettura.
- **Dal 17/12/2026 pubblica Claude** (deciso da Stefano: «sì» a pubblicare ogni numero come la n. 1). L'OK di Stefano sull'uscita (quello che mette `bozza: false`) vale anche per la pubblicazione: non serve un secondo OK. Lo fa l'attività programmata «Clepsi · Letture di studio: programma l'uscita» (sul PC di Stefano, martedì e mercoledì alle 7:41 e alle 18:41): il martedì sera (o il mercoledì mattina, se il PC era spento) programma articolo e carosello; il mercoledì sera controlla che siano usciti e scrive i link.
- Preparazione dei file: `python3 strumenti/pubblica_lettura.py letture-di-studio/NN-cognome` crea `copertina-linkedin.jpg` (1920x1080, dalla tavola di copertina) e `articolo-linkedin.html` (corpo dell'articolo per l'editor, senza titolo).
- LinkedIn, mercoledì alle 9, articolo dalla pagina Clepsi (metodo usato il 17/12 con Claude in Chrome): https://www.linkedin.com/article/new/?author=urn%3Ali%3Afsd_company%3A145340493 (in alto deve comparire «Clepsi · Singolo articolo»); finestra di benvenuto → «Inizia». Copertina: prima di cliccare «Carica dal computer» si intercetta il selettore dei file con uno script (`HTMLInputElement.prototype.click` che, per gli input file, li aggiunge alla pagina invece di aprire il selettore), poi `file_upload` di `copertina-linkedin.jpg` dalla cartella di lavoro → «Avanti»; alla fine si rimette il click originale. Titolo: clic sul campo «Qualifica» e type del titolo di `articolo.md`. Corpo: focus sull'editor («Contenuto editor articolo») e un evento `paste` con DataTransfer `text/html` = `articolo-linkedin.html` (i `##` diventano titoli, le fonti un elenco con link). «Avanti» → testo di presentazione (prima riga «Letture di studio · n. N», 2 frasi sull'opera e la domanda semplice, la domanda ai lettori al voi, 3 hashtag) → icona dell'orologio: data già giusta se si programma il giorno stesso, altrimenti si sceglie; Ora: aprire l'elenco e scegliere l'opzione «09:00» → «Avanti» → controllare «Pubblicazione: mer …, 09:00» → «Programma» → «Il tuo articolo è stato programmato».
- Instagram, mercoledì alle 13, carosello **da Meta Business Suite** (non Metricool: non consuma i 20 post del mese). business.facebook.com/latest/home?business_id=1475279821143198 → «Crea post»; «Pubblica su»: togliere la spunta alla pagina Facebook Clepsi, resta solo clepsi.official (Facebook solo se Stefano lo chiede). Stesso intercetto del selettore, poi «Aggiungi foto/video» e `file_upload` delle 7 tavole in ordine in una sola chiamata. Testo = sezione Instagram di `didascalia.md` (fino agli hashtag; il menu dei suggerimenti hashtag si chiude con un clic fuori). «Imposta data e ora» → data, ora 13 e minuti 00 → «Programma». Verifica in business.facebook.com/latest/posts/scheduled_posts (Instagram, data e ora giuste).
- Bio di Instagram: un link alla pagina della lettura sul sito (https://www.clepsi.it/letture-di-studio/<slug>, titolo «Letture di studio»), che sostituisce quello della lettura precedente; clepsi.it/installa resta. Per la n. 1 il link è andato prima all'articolo LinkedIn, perché il sito non era ancora online. I link della bio da Instagram web non si cambiano («La modifica dei link è disponibile solo su mobile», verificato il 17/12): li cambia Stefano dall'app sul telefono; Claude gli manda il link esatto e il titolo.
- Dopo l'uscita: `link_linkedin` (URL dell'articolo) e `link_instagram` (URL del carosello) in `pagina.md`, stato «uscita» nel calendario, commit e push, una riga a Stefano.
- Sito: esce da solo. Sul PC di Stefano l'attività programmata «Letture di studio: pubblica sul sito (ogni mattina)» gira ogni giorno alle 8:30. Pubblica le letture con `bozza: false` e data arrivata che non sono ancora online, e ripubblica quelle già online quando il loro `pagina.md` cambia. Per esempio, quando arrivano `link_linkedin` e `link_instagram`, i link compaiono sul sito il mattino dopo. Non serve dire niente a Claude Code. L'attività del giovedì mette `bozza: false` dopo l'OK di Stefano; i link dopo l'uscita li scrive l'attività che programma l'uscita. Se il PC è spento, la pubblicazione parte alla prima accensione con Claude aperto; a mano basta dire a Claude Code, nella cartella CLEPSI, «pubblica la lettura n. N».
- Il controllo del mattino del giorno dopo segnala commenti e risposte sotto l'articolo e il carosello.

## Controlli prima di consegnare

- Ogni numero, data, nome, titolo e ruolo controllato sulla pagina della fonte (aperta davvero, non solo lo snippet di ricerca).
- Nessuna affermazione sull'opera oltre quello che le fonti dicono.
- Nessuna frase citata oltre le 15 parole, al massimo una per fonte.
- Tavole guardate una per una: nessun testo tagliato, font giusti (lo script stampa "font ok").
- Data della tavola uguale alla data di uscita del calendario.

## La pagina sul sito

Mockup e modello: https://claude.ai/artifact/Lxrmm9Vb3dkxPjHZoVJ4nh (tavole "indice", "articolo n. 1" e "Modello della lettura"). Ogni lettura usa lo stesso layout, a blocchi fissi:

A · Testata a riquadri (n., data, minuti di lettura, stato) · B · Titolo con una parola in oliva e attacco di una o due frasi · C · Scheda della fonte (Dal libro / Dall'intervista / Dalla ricerca, titolo, autori, editore o testata e anno) · D · Indice generato dai titoli `##` · E · Apertura con capolettera · F · Sezioni `##`, da 3 a 4 · G · Elenco dell'opera con 1-2 punti in evidenza (facoltativo) · H · I numeri, allora e oggi, 3 + 3 con fonte · I · La domanda semplice in corsivo, con una parola sottolineata in lime · L · La domanda ai lettori su fondo lime, con "Rispondi su LinkedIn" · M · Fonti con link · N · Prossima lettura (solo il tema, niente nomi finché non è uscita) · O · Copertina per l'indice generata dai dati: numero a contorno lime, titolo breve con una parola in lime, fonte breve. Nessuna immagine del carosello sul sito.

`pagina.md` è il file che va sul sito così com'è (esempio completo: `01-manzoni/pagina.md`): nel frontmatter i dati dei blocchi (testata, titolo, fonte, elenco, numeri, domande, fonti, prossima, link LinkedIn e Instagram vuoti finché l'uscita non è pubblicata), nel corpo il testo della lettura in Markdown, dalla scena d'apertura alla fine dell'ultima sezione, con le sezioni `##` e tre segnaposto su una riga da soli dove vanno i blocchi: `<!-- elenco -->` (facoltativo), `<!-- numeri -->`, `<!-- domanda-semplice -->`. La domanda ai lettori, le fonti e la prossima lettura le aggiunge la pagina dal frontmatter. `minuti`: parole della lettura (testo, elenco, numeri e domande) diviso 200, arrotondato per eccesso. In `fonti` la prima voce è l'opera stessa (autori, titolo, editore, anno), non le schede che ne parlano; poi gli articoli e le ricerche da cui vengono fatti e numeri (deciso da Stefano il 17/12/2026). `bozza: true` finché Stefano non dà l'OK. Il menu del sito ha "Letture di studio" dopo "Risorse". Il sito li legge da lì: chi costruisce la pagina (Claude Code) fa un solo componente e una pagina indice che si riempiono da questi file.
