# Specifica tecnica: sito didattico "Mini Calcolatrice + Convertitore di valuta"

Documento destinato a un agente IA che deve implementare (o adattare a un template esistente) la soluzione descritta. Leggilo per intero prima di scrivere codice.

## 1. Scopo

Realizzare un sito statico didattico per studenti di classe 5ª che hanno solo le basi di JavaScript e non conoscono la manipolazione del DOM. Il sito contiene:

1. un'**attività guidata** presentata a **card** (una card per ogni parte);
2. un **quiz casuale** di 10 domande, pescate da una batteria di 60, sugli argomenti dell'attività.

## 2. Vincoli non negoziabili

- Solo **HTML5, CSS3 e JavaScript vanilla (ES6+)**. La piattaforma di pubblicazione accetta solo questi tipi di file.
- Nessun framework, libreria, build step, backend o chiamata di rete. Nessuna CDN.
- Deve funzionare aprendo `index.html` direttamente da file e anche su un hosting statico.
- `const`/`let`, mai `var`. Nomi di variabili e funzioni in inglese, commenti in italiano, testi dell'interfaccia in italiano.
- I dati provenienti da `questions.js` vanno inseriti nel DOM con `textContent` e `createElement`. **Mai `innerHTML` con quei dati.**
- Non modificare i testi didattici né le domande: vanno portati fedelmente.
- Nessun errore in Console.

## 3. File di input forniti

| File | Contenuto | Ruolo |
|---|---|---|
| `attivita-minicalcolatrice.html` | Teoria, HTML di partenza, passi 3 e 4 con `___` da completare, errori comuni, esercizi, soluzioni docente | Sorgente dei contenuti delle card |
| `questions.js` | `const questionBank = [...]` con 60 domande | Sorgente dati del quiz, da usare senza modifiche |
| Template del sito (se fornito) | HTML, CSS, JS di base | Stile e struttura da mantenere |

## 4. Struttura del progetto

```
index.html
css/style.css
js/questions.js     (fornito, non modificare)
js/quiz.js          (da scrivere)
js/app.js           (navigazione card, copia codice, eventuale tema)
```

Ordine di caricamento in fondo al `<body>` (l'ordine è obbligatorio, `quiz.js` usa `questionBank`):

```html
<script src="js/questions.js"></script>
<script src="js/quiz.js"></script>
<script src="js/app.js"></script>
```

## 5. Parte A: attività a card

Ogni parte è un `<article class="card" id="...">` dentro `<main>`. Ordine e id:

| # | id | Titolo | Contenuto |
|---|---|---|---|
| 1 | `teoria` | Teoria | 4 concetti: DOM, `getElementById`, `.value`/`.textContent`, `addEventListener` + esempio "Saluta" |
| 2 | `html` | HTML di partenza | Pagina completa da copiare + nota sullo `<script>` in fondo al body |
| 3 | `calcolatrice` | La calcolatrice | Passo 3 con `___` da completare + test |
| 4 | `convertitore` | Il convertitore | Passo 4, oggetto `rates`, esempio di calcolo + test |
| 5 | `errori` | Errori comuni | Tabella sintomo / causa / soluzione |
| 6 | `esercizi` | Esercizi autonomi | 4 esercizi + `<details>` "Riservato al docente" (verifica, soluzioni dei `___`, soluzioni esercizi) |
| 7 | `quiz` | Quiz | Contenitore del quiz (vedi sezione 6) |

Requisiti:

- **Modalità di navigazione**: scegli in base al template. (a) tutte le card visibili con indice in alto che collega a `#id`; (b) una card alla volta con pulsanti Indietro/Avanti. Nella modalità (b) usa l'attributo `hidden` e una funzione `showCard(i)`:

```js
const cards = document.querySelectorAll(".card");
let index = 0;
function showCard(i) {
  cards.forEach((card, n) => { card.hidden = n !== i; });
}
```

- **Blocchi di codice**: `<pre><code>` con sfondo scuro, font monospace, `overflow-x: auto`, pulsante "Copia" con `navigator.clipboard.writeText` (gestisci il fallimento con un messaggio, non con un errore in Console).
- **Soluzioni docente**: dentro `<details>`, chiusi di default.
- **Stile**: riusa le variabili CSS del template. Se mancano, definiscile in `:root` (colori, sfondo, testo, bordo, accento).

## 6. Parte B: quiz casuale

### 6.1 Contratto dati (`questions.js`)

```js
const questionBank = [
  { id: 1, topic: "dom", q: "...", code: "", options: ["a","b","c","d"], answer: 1, explanation: "..." },
  // ... 60 elementi
];
```

- `topic` ∈ `dom | eventi | value | conversione | debug`, 12 domande ciascuno.
- `answer` è l'indice (0–3) nell'array `options` originale.
- `code` può essere stringa vuota; se non vuota va mostrata in un `<pre>`.

### 6.2 Algoritmo

**shuffle** (Fisher-Yates su una copia). È vietato `sort(() => Math.random() - 0.5)` perché produce una distribuzione sbilanciata.

```js
function shuffle(array) {
  const copy = [...array];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}
```

**prepare**: le opzioni vanno trasformate in oggetti PRIMA di essere mescolate, altrimenti l'indice `answer` diventa errato.

```js
function prepare(question) {
  const options = question.options.map((text, i) => ({ text, correct: i === question.answer }));
  return { ...question, options: shuffle(options) };
}
```

**pickQuestions**: selezione bilanciata, 2 domande per topic = 10 totali, privilegiando quelle non ancora uscite.

```js
function pickQuestions(perTopic) {
  const seen = loadSeen();                         // array di id
  const topics = [...new Set(questionBank.map(q => q.topic))];
  let picked = [];
  topics.forEach(topic => {
    const all = questionBank.filter(q => q.topic === topic);
    let fresh = all.filter(q => !seen.includes(q.id));
    if (fresh.length < perTopic) {                 // poche domande nuove: azzera solo questo topic
      removeSeenOfTopic(all);
      fresh = all;
    }
    picked = picked.concat(shuffle(fresh).slice(0, perTopic));
  });
  saveSeen(picked.map(q => q.id));                 // aggiunge gli id ai già visti
  return shuffle(picked).map(prepare);
}
```

**Anti-ripetizione** in `localStorage`, chiave `"quizSeenIds"` (JSON). Ogni accesso va in `try/catch` e gestisce `null` e JSON non valido, restituendo `[]`. Se `localStorage` non è disponibile il quiz deve funzionare comunque, senza anti-ripetizione.

```js
function loadSeen() {
  try {
    const raw = localStorage.getItem("quizSeenIds");
    const data = raw ? JSON.parse(raw) : [];
    return Array.isArray(data) ? data : [];
  } catch (e) {
    return [];
  }
}
```

### 6.3 Flusso e interfaccia

1. Avvio: `pickQuestions(2)`, stato `{ questions, current: 0, score: 0, wrongTopics: {} }`.
2. Per ogni domanda mostra: "Domanda X di 10", barra di avanzamento, testo (`textContent`), eventuale `<pre>` con `code`, 4 pulsanti `<button>` per le opzioni.
3. Alla risposta: disabilita i pulsanti, evidenzia la corretta in verde e l'eventuale errata in rosso. **Non basta il colore**: aggiungi testo o icona ("Corretto" / "Non esatto"). Mostra `explanation` in una regione con `aria-live="polite"`. Abilita "Avanti" e dagli il focus.
4. Se sbagli, incrementa `wrongTopics[topic]`.
5. Schermata finale: punteggio `X/10`, messaggio (9–10 ottimo, 6–8 buono, sotto 6 da rivedere), elenco dei topic con più errori con link alla card corrispondente, pulsanti "Nuovo quiz" (nuova selezione) e "Torna alla teoria".
6. Corrispondenza topic → card per i link:

| topic | card da ripassare |
|---|---|
| `dom` | `#teoria` |
| `eventi` | `#teoria` |
| `value` | `#teoria` |
| `conversione` | `#convertitore` |
| `debug` | `#errori` |

7. **Gestione errori**: se `questionBank` non esiste o ha meno di 10 domande, mostra un messaggio chiaro nella card del quiz e non eseguire altro codice del quiz.

## 7. Accessibilità e responsive

- HTML semantico (`header`, `nav`, `main`, `article`, `footer`), un solo `<h1>`, `lang="it"`.
- Mobile-first con Flexbox/Grid, utilizzabile a 360 px.
- Focus visibile su tutti gli elementi interattivi, contrasto sufficiente, rispetto di `prefers-reduced-motion` e `prefers-color-scheme` se già gestiti dal template.
- Tutti i controlli sono veri `<button>`.

## 8. Criteri di accettazione (checklist di test)

- [ ] `index.html` aperto da file funziona senza errori in Console.
- [ ] Tutte le 7 card sono presenti, nell'ordine corretto, con testi e codice identici all'originale.
- [ ] La navigazione tra card funziona (indice o Avanti/Indietro) anche da tastiera.
- [ ] Il pulsante "Copia" copia il codice; se la clipboard non è disponibile appare un messaggio.
- [ ] Il quiz propone sempre 10 domande, 2 per ognuno dei 5 topic.
- [ ] In 5 avvii successivi le domande cambiano e le opzioni compaiono in ordine diverso.
- [ ] La risposta segnata corretta è davvero quella giusta anche dopo il mescolamento (controlla almeno 5 domande a mano).
- [ ] Il punteggio finale coincide con le risposte date.
- [ ] Con `localStorage` svuotato o bloccato il quiz funziona.
- [ ] Dopo diversi quiz non escono ripetizioni finché ci sono domande nuove nel topic.
- [ ] Nessun uso di `innerHTML` con dati di `questions.js` (cercalo nel codice).
- [ ] Layout leggibile a 360 px di larghezza.

## 9. Formato di consegna richiesto all'agente

1. Elenco delle scelte fatte e dei dubbi (massimo 8 righe).
2. Albero delle cartelle.
3. Codice **completo** di ogni file, in blocchi separati con il nome del file come titolo. Niente `...` e niente segnaposto.
4. Esito della checklist della sezione 8.

Se un requisito è in conflitto con il template, segnalalo prima di procedere. Non modificare i contenuti didattici né le domande.

## 10. Estensioni possibili (solo se richieste)

- Modalità "ripasso errori": al nuovo quiz privilegiare i topic più sbagliati.
- Salvataggio del miglior punteggio in `localStorage`.
- Timer opzionale per domanda.
- Tema chiaro/scuro con switch salvato in `localStorage`.
