# Clepsi · il conto dell'attività di studio (istruzioni per Claude Code)

18/12/2026 · deciso con Stefano dopo l'incontro con Nicola (Diverserighestudio).

## Cosa serve

Un titolare vuole sapere quanto tempo e quanti soldi va in quello che non è commessa: sito, contabilità, conferenze, preventivi. Le mezze giornate «Attività di studio» sono già registrate (`half_days.kind = 'studio'`), ma oggi nessuno le vede sommate.

Va aggiunto **solo il conto**, per gli amministratori: quante giornate, che parte del tempo lavorato, quanto costano. Esempio di frase: «Dicembre: 9 giornate in attività di studio, il 18% del tempo lavorato, circa 1.300 €».

Non si cambia nient'altro:
- la domanda delle 19 resta identica, senza categorie o tap in più;
- i margini delle commesse non cambiano: questo conto non si carica sulle commesse;
- non si crea nessuna commessa «Studio».

## Il calcolo

Su un periodo (di base il mese in corso, Europe/Rome), per uno studio:

- **Giornate in attività di studio** = somma di `share` × 0,5 delle righe `half_days` con `kind = 'studio'` (una mezza giornata divisa su più voci conta per la sua parte).
- **Giornate sulle commesse** = la stessa somma per `kind = 'project'`.
- **Parte del tempo lavorato** = giornate di studio ÷ (giornate di studio + giornate sulle commesse). Le assenze (`kind = 'absent'`) restano fuori.
- **Costo** = per ogni mezza giornata di studio: costo della giornata di quella persona in vigore quel giorno ÷ 2 × `share`. Il costo della giornata si calcola esattamente come in `project_finance` (da `member_costs`: tipo, `annual_amount_cents`, `annual_days`, coefficiente dello studio per i dipendenti, `valid_from`/`valid_to`, stime con `is_estimate`). Riusa quella logica, non riscriverla diversa. La quota spese di studio (`annual_overhead_cents`) qui non si aggiunge.
- Se una persona non ha un costo, le sue giornate contano nelle giornate ma non nel costo, e il risultato lo dice («costo parziale: manca il costo di 1 persona»). Se alcuni costi sono stime, il risultato lo segnala.

## Database

Una funzione nuova, sullo stile di quelle esistenti (`security definer`, `search_path = ''`, controllo `private.is_admin(p_studio)`, altrimenti errore 42501):

`studio_time_summary(p_studio uuid, p_from date, p_to date)` → jsonb con:
- `studio_days`, `project_days`, `studio_share` (0–1), `studio_cost_cents`, `missing_cost_members` (numero), `has_estimates` (bool);
- `by_member`: per persona attiva o con mezze giornate nel periodo, `member_id`, `name`, `studio_days`, `studio_cost_cents`;
- `by_month`: gli ultimi 6 mesi interi fino a `p_to`, ciascuno con `month`, `studio_days`, `studio_share`, `studio_cost_cents`.

Nessuna tabella nuova. La funzione la possono chiamare solo gli amministratori: capo commessa e collaboratori non vedono né il conto né la scheda.

## Nell'app (solo amministratori)

1. **Home del titolare**, sotto l'elenco delle commesse: una scheda «Attività di studio» con il mese in corso in una riga: giornate (arrotondate alla mezza giornata), percentuale del tempo lavorato, costo arrotondato alle decine di euro con «circa». Se nel mese non c'è nessuna mezza giornata di studio: «Nessuna attività di studio segnata a <mese>».
2. **Toccando la scheda** si apre una schermata con:
   - gli ultimi 6 mesi, uno per riga (o barre semplici): giornate, percentuale, costo;
   - sotto, il mese scelto diviso per persona: nome, giornate, costo.
3. Testi nei file di traduzione (italiano subito; chiavi pronte per spagnolo e inglese), valuta e formato numeri dello studio. Mai «ore»: sempre giornate e mezze giornate.
4. Stile come il resto della Home: tema chiaro, Bricolage Grotesque per i numeri, DM Sans per il testo, stato con parola e non solo colore.

## Prove

- Test della funzione: mezza giornata divisa su studio e commessa (share 0,5); assenze escluse dalla percentuale; cambio di costo a metà mese (`valid_from`) che vale solo dai giorni dopo; persona senza costo; costo stimato; chiamata da capo commessa e da collaboratore rifiutata.
- Test a mano sullo studio di esempio e su uno studio con dati: il numero di giornate coincide con un conto fatto sulla settimana dello studio.
- Telefono piccolo (iPhone SE o Android compatto): la scheda in Home non va a capo male.

## Come lavorare

Su un ramo nuovo. Prima di pubblicare: screenshot della scheda e della schermata a Stefano e il suo OK. Niente modifiche alle funzioni esistenti oltre a quello che serve per riusare il calcolo del costo della giornata; se serve estrarlo in una funzione privata comune, fallo e verifica che `project_finance` dia gli stessi risultati di prima.
