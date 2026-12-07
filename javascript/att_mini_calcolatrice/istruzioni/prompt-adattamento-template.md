# Prompt: adattare attività a card e quiz casuale al template

Come usarlo: sostituisci i campi `[tra parentesi quadre]`, poi incolla il prompt nell'altra IA insieme a:
1. il codice del template (HTML, CSS, JS);
2. `attivita-minicalcolatrice.html` (contenuti dell'attività);
3. `questions.js` (batteria di 60 domande).

---

```
RUOLO
Sei uno sviluppatore front-end esperto di materiale didattico per istituti tecnici italiani. Lavori solo con HTML5, CSS3 e JavaScript vanilla (ES6+).

CONTESTO
Ti allego:
- il TEMPLATE del mio sito (HTML, CSS, JS) da usare come base grafica e strutturale;
- i CONTENUTI di un'attività didattica "Mini Calcolatrice + Convertitore di valuta" (teoria sul DOM, attività guidata, errori comuni, esercizi, soluzioni riservate al docente);
- il file questions.js con una batteria di 60 domande per un quiz.

La piattaforma di pubblicazione accetta SOLO file HTML, CSS e JavaScript statici. Quindi: nessun framework, nessuna libreria, nessun build, nessun backend, nessuna chiamata di rete. Se serve un font, usa quelli di sistema (o dimmi prima se il template ne usa di esterni).

OBIETTIVO
Trasforma i contenuti in un sito didattico a card, con un quiz casuale di 10 domande pescate dalla batteria, mantenendo lo stile del template.

PARTE A: ATTIVITÀ A CARD
1. Ogni parte dell'attività è UNA card (<article class="card">) con id proprio, in questo ordine:
   1) Teoria; 2) HTML di partenza; 3) Calcolatrice (passo 3); 4) Convertitore (passo 4); 5) Errori comuni; 6) Esercizi autonomi; 7) Quiz.
   Non cambiare, accorciare o riscrivere i testi e il codice dell'attività: portali fedelmente nelle card.
2. Modalità di visualizzazione: [SCEGLI UNA: "tutte le card visibili in una pagina scorrevole con indice in alto" / "una card alla volta con pulsanti Indietro e Avanti, indicatore di avanzamento e indice cliccabile"].
3. I blocchi di codice devono avere sfondo scuro, font monospace, scroll orizzontale su schermi piccoli (overflow-x: auto) e un pulsante "Copia" che usa navigator.clipboard (con fallback in caso di errore).
4. Le soluzioni e le domande di verifica "riservate al docente" vanno in elementi <details> dentro la card Esercizi, chiusi di default.
5. Il tema grafico deve usare le variabili CSS già presenti nel template. Se non ci sono, definiscile in :root.

PARTE B: QUIZ CASUALE (card 7 o pagina dedicata)
Usa il file questions.js così com'è (non modificare le domande). La struttura di ogni domanda è:
{ id, topic, q, code, options: [4 stringhe], answer: indice 0-3, explanation }
I topic sono 5: dom, eventi, value, conversione, debug (12 domande ciascuno).

Crea js/quiz.js con queste regole:
1. Caricamento: nell'HTML, prima <script src="js/questions.js"></script>, poi <script src="js/quiz.js"></script>, entrambi in fondo al body.
2. Mescolamento: funzione shuffle(array) con algoritmo Fisher-Yates che lavora su una copia. Vietato sort(() => Math.random() - 0.5).
3. Selezione bilanciata: funzione pickQuestions(total, perTopic) che per ogni topic mescola le domande di quel topic, ne prende `perTopic` (2) e poi mescola il risultato complessivo, ottenendo 10 domande (5 topic x 2).
4. Opzioni mescolate: funzione prepare(question) che trasforma le options in oggetti { text, correct } PRIMA di mescolarle, così l'indice della risposta giusta non si perde.
5. Anti-ripetizione: salva in localStorage (chiave "quizSeenIds", in JSON, con try/catch e gestione del caso null) gli id delle domande già uscite. Nei nuovi quiz pesca per prima cosa tra quelle non ancora viste; quando in un topic restano meno di 2 domande non viste, azzera gli id di quel topic.
6. Flusso: una domanda alla volta con barra di avanzamento "Domanda X di 10". Dopo la risposta: blocca i pulsanti, colora la risposta corretta in verde e quella sbagliata in rosso (non usare solo il colore: aggiungi anche un'icona o un testo "Corretto" / "Non esatto"), mostra la explanation, abilita "Avanti".
7. Se la domanda ha il campo code non vuoto, mostralo in un blocco <pre>.
8. Risultato finale: punteggio X/10, un messaggio in base al punteggio (9-10 ottimo, 6-8 buono, sotto 6 da rivedere), elenco dei topic in cui si è sbagliato di più con il consiglio di rileggere la card corrispondente (con link alla card), pulsanti "Nuovo quiz" (nuova selezione casuale) e "Torna alla teoria".
9. Inserimento testi nel DOM: usa SEMPRE textContent e createElement, MAI innerHTML con dati provenienti da questions.js.
10. Se questions.js non è caricato o ha meno di 10 domande, mostra un messaggio d'errore chiaro nella card invece di far andare in errore lo script.

VINCOLI DI QUALITÀ
- Codice ordinato, nomi di variabili e funzioni in inglese, commenti in italiano; const/let, mai var.
- Struttura cartelle: index.html, css/style.css, js/questions.js, js/quiz.js, js/app.js (navigazione card, copia codice, tema se previsto dal template). Nessun CSS o JS inline, tranne dove il template lo richiede.
- HTML semantico (header, nav, main, article, section, footer), un solo <h1>, gerarchia dei titoli corretta, lang="it".
- Responsive mobile-first (Flexbox/Grid), leggibile su smartphone a 360 px di larghezza.
- Accessibilità: focus visibile, pulsanti veri (<button>), aria-live="polite" sul feedback del quiz, contrasto sufficiente, rispetta prefers-reduced-motion e prefers-color-scheme se il template li gestisce.
- Il sito deve funzionare aprendo index.html direttamente da file (senza server) e anche caricato su un hosting statico.
- Nessun errore in Console.

CONSEGNA (in questo ordine)
1. Un breve elenco delle scelte fatte e di eventuali dubbi (massimo 8 righe).
2. L'albero delle cartelle.
3. Il codice COMPLETO di ogni file, uno per uno, in blocchi separati con il nome del file come titolo. Non omettere parti con "..." e non usare segnaposto.
4. Una checklist di test manuali (10 punti) per verificare: navigazione tra card, copia del codice, quiz (10 domande diverse a ogni avvio, opzioni mescolate, punteggio corretto, anti-ripetizione), layout mobile, Console senza errori.

Se qualcosa nel template è ambiguo o in conflitto con questi requisiti, segnalalo prima di procedere, ma NON modificare i contenuti didattici né le domande.
```

---

## Note per il docente

- **Prima di pubblicare:** apri il sito in locale, fai il quiz 3-4 volte e controlla che le 10 domande cambino e che il punteggio sia corretto.
- **Soluzioni visibili:** tutto il codice gira nel browser, quindi chi apre gli strumenti di sviluppo può vedere risposte e soluzioni. Va bene per autovalutazione; non è adatto a una verifica valutata.
- **Se l'altra IA tronca il codice:** chiedile di consegnare un file per volta (`index.html`, poi `style.css`, poi `quiz.js`, ecc.).
- **Aggiungere domande:** copia un oggetto in `questions.js`, usa un `id` nuovo e un `topic` esistente. Con almeno 12 domande per topic, il quiz resta bilanciato.
- **Nel `questions.js` la risposta corretta** è spesso nell'indice 1: non è un problema, perché il quiz mescola le opzioni a ogni domanda (punto 4 del prompt).
