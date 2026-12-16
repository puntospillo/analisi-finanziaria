# Analisi Finanziaria

Dashboard sul rischio del mercato azionario americano (S&P 500): indice di rischio 0–100, quota in azioni consigliata per profilo (modello 2.0: allocazione adattiva + segnali precoci + rientro a tranche), valutazione di mercato con fonti, idee da approfondire, mercati esteri e materie prime, indicatori di sentiment e macro, prova sul passato.

**Sito:** https://puntospillo.github.io/analisi-finanziaria/ · versione in fondo alla pagina (v2.8).

## Come si aggiorna (solo su richiesta, con Claude)
- **«aggiorna»** → `bash tools/aggiorna.sh`: scarica i dati di borsa, ricalcola, controlla che la pagina si apra, esegue `tools/verifica.py` (controlli di coerenza sui dati) e pubblica (circa 1 minuto e mezzo). Se qualcosa fallisce i file pubblicati restano invariati.
- **«aggiorna tutto»** → `bash tools/aggiorna.sh --no-push`, `python3 tools/contesto.py`, ricerca (≤8 ricerche per la valutazione + notizie per fonte → `python3 tools/notizie.py /tmp/notizie_nuove.json`), `nuova.json` secondo `tools/VALUTAZIONE.md`, `python3 tools/valutazione.py nuova.json`, `bash tools/pubblica.sh "<messaggio>"`.

## File
`index.html` pagina · `lib/` librerie (d3, jsPDF, html-to-image) · `ifi_data.json` dati e indice · `extra_data.json` serie per i segnali precoci e S&P 500 con dividendi (`SPXTR`), agganciate per data · `valutazione.json` ultima valutazione · `update_status.json`, `valutazione_stato.json` stato · `archivio/` report mensili e opportunità · `cache/` dati riusati tra un aggiornamento e l'altro · `code/` calcolo · `tools/` comandi.

## Versione 2.8 (16/12/2026)
- «Da seguire» approfondito: livelli, analisi, scenari, articoli.

## Versione 2.7 (16/12/2026)
- Indicatori esterni: barre annuali nei riquadri, medie mensili nelle finestre (dati giornalieri fino a 1 anno).

## Versione 2.6 (16/12/2026)
- Grandi investitori: barre divergenti rialzo/ribasso; date degli assi non sovrapposte.

## Versione 2.5 (16/12/2026)
- Indicatori esterni in formato compatto.

## Versione 2.4 (16/12/2026)
- Spread BTP-Bund: linea su 10 anni (`code/spread_storico.csv` dal 2020, mensile FRED prima, Teleborsa dopo); logica in `code/spread.py`.
- Spiegazione accanto ai grafici di borse e materie prime; calendario a elenco; indicatori esterni raggruppati con nomi chiari.

## Versione 2.3 (16/12/2026)
Riquadro «Aggiornata» della valutazione di mercato più piccolo.

## Versione 2.2 (16/12/2026)
Vista orizzontale (PC e iPad): Consiglio, indice di rischio e sei riquadri affiancati e alla stessa altezza.

## Versione 2.1 (16/12/2026)
Indice di rischio e segnale di shock più compatti.

## Versione 2.0 (16/12/2026)
Numerazione ripartita da 2.0 (solo il numero). Grafici interattivi nelle finestre al clic; materie prime in pagina come prima con il dettaglio al clic; quota mese per mese su una riga scorrevole. Le sezioni qui sotto usano la numerazione precedente.

## Versione 2.7.6 (15/12/2026)
Indicazione riscritta quando i segnali precoci sono confermati (quota di oggi e motivo; il limite del profilo è a parte); percentuale del profilo in evidenza in tutti i punti dello schermo; la scheda «Modello di rischio» usa lo stesso indice mostrato in alto. Tolte alcune regole CSS non usate (confronto pixel per pixel: cambia solo il numero di versione).

## Ottimizzazione 2.7.1 (21/11/2026)
Tolti 42 regole CSS e 3 costanti JavaScript non usati (circa 3 KB); aspetto e calcoli invariati (confronto pixel per pixel). Per ottimizzare di nuovo: cercare classi CSS e costanti mai citate, attenzione alle classi costruite dinamicamente (es. `nf-` + fonte), poi confrontare screenshot prima/dopo.

**Nota sull'indice:** nella pagina l'indice è (fragilità + stress + 0,5 × «Grandi investitori») / 2,5; il gruppo «Grandi investitori» usa i dati CFTC settimanali con circa 3 giorni di ritardo e può far scendere l'indice anche in una seduta di crollo.

## Modello 2.3 (13/11/2026)
Blocco degli aumenti dopo uno shock forte (almeno 2 condizioni su 3): massimo 10 sedute dal primo shock, sblocco anticipato da 3 sedute con indice di rischio sotto 60 e S&P sopra la media a 20 giorni. Salita +20 punti a settimana, tendenza come quarto voto di ripresa, volatilità che non taglia oltre il 65%. Nel Consiglio: azione rispetto alla seduta precedente, indicazione Proteggi / Neutro / Rientro, ultime 15 sedute e dettaglio da inizio mese. Prove sul passato con i dividendi reinvestiti. Dati FRED scaricati serie per serie (FRED non risponde all'intestazione `Mozilla/5.0`).

## Notizie 2.6 (14/11/2026)
Pagina a quattro colonne (Notizie dal web, Milano Finanza, Scenari Economici, ZeroHedge) in `notizie.json`: nuove in alto con «NUOVA», 7 giorni in linea, «Prosegui» fino a un mese, «Archivio» fino a un anno, articoli a pagamento con lucchetto e senza link. Regole di ricerca e schema in `tools/VALUTAZIONE.md`; unione con `tools/notizie.py`. Il tasto «Chiudi» è sempre in alto in ogni finestra.

## Novità 2.5 (14/11/2026)
Quattro profili con volatilità obiettivo (Prudente 8%, Bilanciato 10%, Dinamico e Reattivo 12%) e blocco dopo shock diverso: Prudente e Bilanciato 15 sedute, Dinamico 10, Reattivo 5 (nuovo: tetto 70%, rientro ogni 3 sedute, +20 con conferme, aumenti anche a metà settimana). Il modello di base si calcola per profilo (`computeAAVAll` → `AVP`). Questionario a 6 domande (4 rischio, 2 operatività).

## Novità 2.4 (13/11/2026)
Riquadro Italia (ETF EWI) negli «Altri mercati azionari», con approfondimento al clic: FTSE MIB in euro, confronto con le altre borse, settori, principali titoli e spread BTP-Bund (OECD via FRED). Dati in `indici.json` → `italia`.

## Avvertenza
Indicazioni generali basate su dati di mercato e su regole studiate sul passato; il modello 2.0 non è validato. Non è consulenza finanziaria personalizzata. Le idee sono spunti da approfondire.
