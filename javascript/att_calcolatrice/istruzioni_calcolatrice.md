# Specifica per agente IA: Attività 2 "Calcolatrice a pulsanti"

Documento destinato a un agente IA che deve **generare la seconda attività didattica** (livello più alto della "Mini Calcolatrice + Convertitore di valuta"): una calcolatrice non scientifica **simile a quella reale**, con **soli pulsanti** (niente `<select>`, niente `<option>` per scegliere le operazioni). Leggi tutto il documento prima di scrivere.

---

## 1. Scopo e posizionamento

- **Destinatari:** studenti di classe 5ª di istituto tecnico (17-18 anni).
- **Prerequisiti (dall'Attività 1):** `getElementById`, `.value`, `.textContent`, `addEventListener("click", funzione)`, `Number()`, `if/else`, funzioni, oggetti semplici (`rates[from]`), uso della Console (F12).
- **Durata prevista:** 5-6 ore.
- **Obiettivo:** passare da "un click, un calcolo" a un'applicazione con **stato**: una calcolatrice che ricorda cosa è stato premuto e si comporta come quella del telefono.
- **Prodotto finale per lo studente:** una pagina con display e tastierino (cifre, virgola, `+ − × ÷`, `=`, `C`, `⌫`, `±`, `%`), che gestisce operazioni concatenate, errori e numeri decimali.

## 2. Vincoli non negoziabili

- Solo **HTML5, CSS3 e JavaScript vanilla (ES6+)**: la piattaforma accetta solo questi file statici.
- Nessun framework, libreria, build, backend o chiamata di rete. Nessuna CDN. Font di sistema.
- Deve funzionare aprendo `index.html` da file e su hosting statico.
- `const`/`let`, mai `var`. Variabili e funzioni **in inglese**, commenti e testi **in italiano**.
- **Vietato `eval()` e `new Function()`** per calcolare le espressioni (nemmeno come "soluzione rapida").
- Niente `innerHTML` per i dati del quiz; per il display si usa `textContent`.
- Nessun errore in Console.
- Il livello resta accessibile: **niente array di dati complessi, cicli `for`, classi, moduli, `async`**. Gli unici strumenti nuovi sono quelli della sezione 4.

## 3. Specifica funzionale della calcolatrice

### 3.1 Tasti (griglia 4 colonne x 5 righe)

| Riga | Colonna 1 | Colonna 2 | Colonna 3 | Colonna 4 |
|---|---|---|---|---|
| 1 | `C` | `⌫` | `%` | `÷` |
| 2 | `7` | `8` | `9` | `×` |
| 3 | `4` | `5` | `6` | `−` |
| 4 | `1` | `2` | `3` | `+` |
| 5 | `±` | `0` | `,` | `=` |

Le operazioni sono **pulsanti**: nessun `<select>`.

### 3.2 Display

- Display principale (`#display`): numero in corso o risultato, con **virgola decimale** italiana (internamente si usa il punto).
- Riga piccola sopra (`#expression`): primo operando e operatore in sospeso (es. `8 +`), vuota dopo `=`.
- Massimo 12 cifre digitabili.

### 3.3 Regole di comportamento

| Regola | Comportamento |
|---|---|
| Cifra | Sostituisce lo `0` iniziale; si aggiunge in coda; dopo un operatore o un `=` inizia un numero nuovo |
| Virgola | Una sola per numero; se è il primo tasto dopo un operatore parte da `0,` |
| Operatore | Se c'è già un'operazione in sospeso con il secondo numero inserito, **la esegue subito** (esecuzione immediata, come le calcolatrici base: `2 + 3 × 4 =` dà `20`, non `14`) |
| Cambio operatore | Premere due operatori di fila sostituisce il primo (`5 + × 3 =` dà `15`) |
| `=` | Esegue l'operazione in sospeso; senza operazione, o se manca il secondo numero, non fa nulla |
| `C` | Azzera tutto |
| `⌫` | Cancella l'ultima cifra; con un solo carattere torna `0`; non agisce sul risultato |
| `±` | Cambia il segno del numero mostrato; su `0` non fa nulla |
| `%` | Versione semplice: divide il numero mostrato per 100 |
| Divisione per zero | Mostra `Errore`; il tasto successivo azzera e riparte |
| Decimali | `0,1 + 0,2 =` deve dare `0,3` (arrotondamento a 12 cifre significative) |
| Operatore attivo | Il tasto dell'operatore scelto resta evidenziato finché si attende il secondo numero |
| Tastiera fisica | Cifre, `+ - * /`, `Enter`/`=`, `.`/`,`, `Backspace`, `Escape`, `%` |

### 3.4 Casi di test (collaudati sulla soluzione di riferimento)

Sequenza di tasti → display atteso. Da inserire nella card finale come checklist per lo studente.

| Sequenza | Display |
|---|---|
| `8 + 2 =` | `10` |
| `0 , 1 + 0 , 2 =` | `0,3` |
| `5 ÷ 0 =` | `Errore` |
| `2 + 3 × 4 =` | `20` |
| `5 + × 3 =` | `15` |
| `7 ±` | `-7` |
| `7 ± ±` | `7` |
| `1 2 ⌫` | `1` |
| `9 ⌫` | `0` |
| `5 + 3 = + 2 =` | `10` |
| `2 0 0 %` | `2` |
| `1 ÷ 3 =` | `0,333333333333` |
| `3 , , 5` | `3,5` |
| `=` (da solo) | `0` |
| `5 + 3 = 4` | `4` (numero nuovo) |
| `5 − 8 =` | `-3` |
| `5 ÷ 0 = 7` | `7` (riparte dopo l'errore) |
| `5 + =` | `5` (ignorato) |
| `0 0 0 7` | `7` |
| `4 × 2 + 1 =` | `9` |

## 4. Nuovi concetti didattici (e solo questi)

| # | Concetto | Dove serve |
|---|---|---|
| 1 | `querySelectorAll(".key")` e `forEach` per collegare tanti pulsanti con poche righe | Collegare i 20 tasti |
| 2 | Attributi `data-*` e `element.dataset` (`data-action`, `data-value`) | Distinguere i tasti senza un `id` ciascuno |
| 3 | **Stato**: variabili che "ricordano" (`currentInput`, `previousValue`, `operator`, `waitingForSecond`, `hasError`) | Calcolatrice reale |
| 4 | Pattern **"cambio lo stato → aggiorno il display"** (`updateDisplay()`) | Un'unica funzione che scrive sullo schermo |
| 5 | `switch` / `case` / `break` | Scegliere l'azione del tasto e l'operazione |
| 6 | Funzione anonima nel listener: `function () { handleKey(key); }` e perché non `handleKey(key)` | Passare un argomento al click |
| 7 | Metodi di stringa: `includes`, `slice`, `startsWith`, `replace`; conversione `String`↔`Number` | Gestire virgola, `⌫`, `±` |
| 8 | Numeri decimali e arrotondamento: `toPrecision(12)` | `0.1 + 0.2` |
| 9 | `classList.toggle("active", condizione)` | Evidenziare l'operatore |
| 10 | (Estensione) `keydown`, `event.key`, `preventDefault()` | Tastiera fisica |
| 11 | (Sfida) Event delegation: `event.target.closest(".key")` | Un solo listener per tutti i tasti |

Per ogni concetto la card di teoria deve contenere: spiegazione di 3-5 righe con analogia, esempio minimo funzionante **in un contesto diverso dalla calcolatrice** (es. pulsanti per cambiare colore a un riquadro, contatore con +/−) e una riga "Perché serve nel progetto".

## 5. Struttura dell'attività a card

Ogni parte è un `<article class="card" id="...">`. Non omettere né riordinare.

| # | id | Titolo | Contenuto |
|---|---|---|---|
| 1 | `obiettivi` | Cosa costruiamo | Anteprima della calcolatrice, elenco funzioni, prerequisiti, durata |
| 2 | `teoria` | Teoria: 4 strumenti nuovi | Concetti 1-6 (vedi sezione 4) con micro-esempi in contesti diversi |
| 3 | `base` | Pronti: HTML e CSS | HTML della sezione 6.1 e CSS della 6.2 **da copiare così com'è**, più spiegazione di `data-*` |
| 4 | `passo1` | Passo 1: display e cifre | `inputDigit` e collegamento dei tasti con `querySelectorAll` + `forEach`. Blank `___` (max 5) |
| 5 | `passo2` | Passo 2: virgola, C, ⌫, ± | `inputDecimal`, `resetCalculator`, `backspace`, `toggleSign` con metodi di stringa. Blank (max 5) |
| 6 | `passo3` | Passo 3: operatori e uguale | Il cuore: stato, `chooseOperator`, `equals`, `calculate` con `switch`. Tabella di traccia (6.4) e diagramma di flusso testuale. Blank (max 5) |
| 7 | `passo4` | Passo 4: casi limite | Divisione per zero, `hasError`, `format()` con `toPrecision`, `%`. `format` è **fornita già completa** con spiegazione |
| 8 | `passo5` | Passo 5: rifinitura | `classList.toggle` per l'operatore attivo, riga `#expression`, tastiera fisica |
| 9 | `errori` | Errori comuni | Tabella sintomo / causa / soluzione (sezione 8) |
| 10 | `esercizi` | Esercizi | 6 esercizi (sezione 9) + `<details>` "Riservato al docente" con soluzioni |
| 11 | `test` | Collaudo | Checklist dei casi della sezione 3.4 da provare a mano |
| 12 | `quiz` | Quiz | Quiz casuale di 10 domande da una batteria di 60 (sezione 10) |

Regole didattiche per i passi:

- Ogni passo: obiettivo in una frase, codice con blank `___` (**al massimo 5 per passo**), "Cosa deve succedere" (test manuale), "Perché funziona così" (3-4 righe).
- Il codice che i blank completano deve essere **quello della soluzione di riferimento** (sezione 7): niente varianti.
- Mostra sempre il file `app.js` "fin qui" a fine passo, così lo studente può riallinearsi se si è perso.
- Le soluzioni dei blank (nell'ordine) vanno solo in `<details>` "Riservato al docente".

## 6. File di partenza (da copiare nell'attività)

### 6.1 `index.html`

```html
<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Calcolatrice</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="calculator">
    <div class="screen">
      <div id="expression" class="expression" aria-hidden="true"></div>
      <div id="display" class="display" role="status" aria-live="polite">0</div>
    </div>

    <div id="keys" class="keys">
      <button class="key key-function" data-action="clear" data-key="Escape">C</button>
      <button class="key key-function" data-action="backspace" data-key="Backspace" aria-label="Cancella ultima cifra">⌫</button>
      <button class="key key-function" data-action="percent" data-key="%" aria-label="Percentuale">%</button>
      <button class="key key-operator" data-action="operator" data-value="/" data-key="/" aria-label="Diviso">÷</button>

      <button class="key" data-action="digit" data-value="7" data-key="7">7</button>
      <button class="key" data-action="digit" data-value="8" data-key="8">8</button>
      <button class="key" data-action="digit" data-value="9" data-key="9">9</button>
      <button class="key key-operator" data-action="operator" data-value="*" data-key="*" aria-label="Per">×</button>

      <button class="key" data-action="digit" data-value="4" data-key="4">4</button>
      <button class="key" data-action="digit" data-value="5" data-key="5">5</button>
      <button class="key" data-action="digit" data-value="6" data-key="6">6</button>
      <button class="key key-operator" data-action="operator" data-value="-" data-key="-" aria-label="Meno">−</button>

      <button class="key" data-action="digit" data-value="1" data-key="1">1</button>
      <button class="key" data-action="digit" data-value="2" data-key="2">2</button>
      <button class="key" data-action="digit" data-value="3" data-key="3">3</button>
      <button class="key key-operator" data-action="operator" data-value="+" data-key="+" aria-label="Più">+</button>

      <button class="key key-function" data-action="sign" aria-label="Cambia segno">±</button>
      <button class="key" data-action="digit" data-value="0" data-key="0">0</button>
      <button class="key" data-action="decimal" data-key="." aria-label="Virgola">,</button>
      <button class="key key-equals" data-action="equals" data-key="Enter" aria-label="Uguale">=</button>
    </div>
  </main>

  <script src="app.js"></script>
</body>
</html>
```

Note per l'agente: lo `<script>` resta in fondo al body; **nessun** `<select>`; i tasti sono veri `<button>`.

### 6.2 `style.css` (base; l'agente può adattarlo allo stile del template mantenendo la struttura)

```css
:root {
  --bg: #eef1f6; --body: #ffffff; --screen: #101826; --screen-ink: #f2f6ff; --screen-mute: #8fa0bb;
  --key: #e6eaf2; --key-ink: #1b2430; --fn: #cfd7e6; --op: #2457d6; --op-ink: #ffffff; --accent: #ffb703;
}
@media (prefers-color-scheme: dark) {
  :root { --bg: #0e131c; --body: #1a2230; --key: #2a3547; --key-ink: #e8edf5; --fn: #3a4760; --op: #5b8cff; --op-ink: #0b0f17; }
}
* { box-sizing: border-box; }
body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: var(--bg); font-family: system-ui, "Segoe UI", sans-serif; }
.calculator { width: min(92vw, 360px); background: var(--body); padding: 16px; border-radius: 18px; box-shadow: 0 10px 30px rgb(0 0 0 / .18); }
.screen { background: var(--screen); color: var(--screen-ink); border-radius: 12px; padding: 12px 16px; margin-bottom: 14px; text-align: right; overflow: hidden; }
.expression { min-height: 1.4em; color: var(--screen-mute); font-size: 1rem; }
.display { font-size: 2.4rem; line-height: 1.2; overflow-x: auto; white-space: nowrap; }
.keys { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.key { font: inherit; font-size: 1.3rem; padding: 16px 0; border: 0; border-radius: 12px; background: var(--key); color: var(--key-ink); cursor: pointer; }
.key:hover { filter: brightness(1.06); }
.key:active { transform: scale(.96); }
.key:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.key-function { background: var(--fn); }
.key-operator, .key-equals { background: var(--op); color: var(--op-ink); }
.key-operator.active { background: var(--accent); color: #1b2430; }
@media (prefers-reduced-motion: reduce) { .key:active { transform: none; } }
```

### 6.3 Struttura file consegnati agli studenti

```
calcolatrice/
├── index.html     (fornito)
├── style.css      (fornito)
└── app.js         (lo scrivono loro, passo per passo)
```

### 6.4 Tabella di traccia (da inserire nel Passo 3)

Esempio `8 + 2 =` seguito da `5`:

| Tasto | currentInput | previousValue | operator | waitingForSecond |
|---|---|---|---|---|
| (inizio) | `"0"` | `null` | `null` | `false` |
| `8` | `"8"` | `null` | `null` | `false` |
| `+` | `"8"` | `8` | `"+"` | `true` |
| `2` | `"2"` | `8` | `"+"` | `false` |
| `=` | `"10"` | `null` | `null` | `true` |
| `5` | `"5"` | `null` | `null` | `false` |

Aggiungi una seconda traccia per la concatenazione `2 + 3 × 4 =` (al tasto `×` viene eseguito `2 + 3`, `previousValue` diventa `5`).

## 7. Soluzione di riferimento: `app.js` (collaudata)

È la **fonte di verità**: tutti i passi, i blank e le soluzioni devono derivare da questo codice. Verificata con 25 sequenze di tasti, comprese quelle della sezione 3.4. Se la modifichi, rifai i test.

```js
// ===== 1) Elementi della pagina =====
const display = document.getElementById("display");
const expression = document.getElementById("expression");
const keys = document.querySelectorAll(".key");

// ===== 2) Stato della calcolatrice =====
let currentInput = "0";        // numero che si sta scrivendo (stringa)
let previousValue = null;      // primo operando (numero) oppure null
let operator = null;           // "+", "-", "*", "/" oppure null
let waitingForSecond = false;  // true: il prossimo numero ricomincia da capo
let hasError = false;          // true dopo un errore (es. divisione per zero)

const MAX_DIGITS = 12;
const symbols = { "+": "+", "-": "−", "*": "×", "/": "÷" };

// ===== 3) Funzioni di supporto =====
function format(number) {
  // Arrotonda a 12 cifre significative: 0.1 + 0.2 diventa 0.3
  return String(Number(number.toPrecision(12)));
}

function calculate(a, b, op) {
  switch (op) {
    case "+": return a + b;
    case "-": return a - b;
    case "*": return a * b;
    case "/": return b === 0 ? null : a / b; // null = errore
    default: return b;
  }
}

function updateDisplay() {
  display.textContent = currentInput.replace(".", ",");

  if (operator !== null && previousValue !== null) {
    expression.textContent = format(previousValue).replace(".", ",") + " " + symbols[operator];
  } else {
    expression.textContent = "";
  }

  // Evidenzia l'operatore scelto finché si aspetta il secondo numero
  keys.forEach(function (key) {
    const isActive =
      key.dataset.action === "operator" &&
      key.dataset.value === operator &&
      waitingForSecond;
    key.classList.toggle("active", isActive);
  });
}

// ===== 4) Azioni dei tasti =====
function inputDigit(digit) {
  if (waitingForSecond) {
    currentInput = digit;
    waitingForSecond = false;
  } else if (currentInput === "0") {
    currentInput = digit;
  } else if (currentInput.replace("-", "").replace(".", "").length < MAX_DIGITS) {
    currentInput = currentInput + digit;
  }
}

function inputDecimal() {
  if (waitingForSecond) {
    currentInput = "0.";
    waitingForSecond = false;
  } else if (!currentInput.includes(".")) {
    currentInput = currentInput + ".";
  }
}

function chooseOperator(nextOperator) {
  const inputValue = Number(currentInput);

  if (operator !== null && !waitingForSecond) {
    // C'è già un'operazione in sospeso: la eseguo subito (come una calcolatrice reale)
    const result = calculate(previousValue, inputValue, operator);
    if (result === null) {
      showError();
      return;
    }
    previousValue = result;
    currentInput = format(result);
  } else if (operator === null) {
    previousValue = inputValue;
  }
  // Se operator c'è già e waitingForSecond è true, si cambia solo l'operatore

  operator = nextOperator;
  waitingForSecond = true;
}

function equals() {
  if (operator === null || waitingForSecond) return;

  const result = calculate(previousValue, Number(currentInput), operator);
  if (result === null) {
    showError();
    return;
  }
  currentInput = format(result);
  previousValue = null;
  operator = null;
  waitingForSecond = true;
}

function backspace() {
  if (waitingForSecond) return;
  currentInput = currentInput.length > 1 ? currentInput.slice(0, -1) : "0";
  if (currentInput === "-") currentInput = "0";
}

function toggleSign() {
  if (currentInput === "0") return;
  currentInput = currentInput.startsWith("-")
    ? currentInput.slice(1)
    : "-" + currentInput;
}

function percent() {
  currentInput = format(Number(currentInput) / 100);
}

function resetCalculator() {
  currentInput = "0";
  previousValue = null;
  operator = null;
  waitingForSecond = false;
  hasError = false;
}

function showError() {
  resetCalculator();
  currentInput = "Errore";
  hasError = true;
  waitingForSecond = true;
}

// ===== 5) Gestione dei click =====
function handleKey(key) {
  if (hasError) resetCalculator(); // dopo un errore si riparte da zero

  const action = key.dataset.action;
  const value = key.dataset.value;

  switch (action) {
    case "digit":     inputDigit(value);      break;
    case "decimal":   inputDecimal();         break;
    case "operator":  chooseOperator(value);  break;
    case "equals":    equals();               break;
    case "clear":     resetCalculator();      break;
    case "backspace": backspace();            break;
    case "sign":      toggleSign();           break;
    case "percent":   percent();              break;
  }
  updateDisplay();
}

keys.forEach(function (key) {
  key.addEventListener("click", function () {
    handleKey(key);
  });
});

// ===== 6) Tastiera fisica (estensione) =====
document.addEventListener("keydown", function (event) {
  let pressed = event.key;
  if (pressed === ",") pressed = ".";
  if (pressed === "=") pressed = "Enter";

  const key = document.querySelector('[data-key="' + pressed + '"]');
  if (key === null) return;

  event.preventDefault();
  handleKey(key);
});

updateDisplay();
```

Ordine consigliato di costruzione per i passi: `1)` elementi + `inputDigit` + `updateDisplay` semplificato + collegamento tasti; `2)` `inputDecimal`, `resetCalculator`, `backspace`, `toggleSign`; `3)` stato completo, `calculate`, `chooseOperator`, `equals`; `4)` `showError`, `hasError`, `format`, `percent`; `5)` `classList.toggle`, `#expression`, tastiera.

Nei passi 1-3 il `handleKey` e `updateDisplay` crescono: parti dalla versione minima e mostra come si arricchiscono, senza cambiare i nomi.

## 8. Errori comuni (da inserire nella card `errori`)

| Sintomo | Causa probabile | Soluzione |
|---|---|---|
| Premendo `8` e `2` appare `10` invece di `82` | Si è fatta una somma: `currentInput` è un numero invece di una stringa | Le cifre si concatenano come testo; si converte con `Number()` solo quando si calcola |
| `5 + 3` dà `53` | Manca `Number(currentInput)` | Convertire prima di `calculate` |
| Non succede nulla al click sui tasti | `querySelectorAll(".key")` non trova nulla (classe diversa) o script prima del contenuto | Controllare la classe e la posizione dello `<script>` |
| Errore `handleKey is not a function` / il click scatta all'apertura della pagina | Si è scritto `addEventListener("click", handleKey(key))` | Usare `function () { handleKey(key); }` |
| `dataset.value` è `undefined` | Tasti come `C` o `=` non hanno `data-value` | Usare `data-action` per la funzione e `data-value` solo dove serve |
| Il secondo numero si attacca al primo | Manca il flag `waitingForSecond` | Aggiornarlo in `chooseOperator` e `equals` |
| `switch` esegue anche i casi sotto | Manca `break` | Aggiungere `break` (oppure `return`) |
| Il display non cambia ma le variabili sì | Manca la chiamata a `updateDisplay()` | Chiamarla alla fine di `handleKey` |
| Compare `0.30000000000000004` | Numeri decimali binari imprecisi | Usare `format()` con `toPrecision(12)` |
| `Infinity` sul display | Manca il controllo `b === 0` | Controllare prima di dividere e mostrare `Errore` |
| Più di una virgola | Manca `includes(".")` | Controllare prima di aggiungerla |

## 9. Esercizi (card `esercizi`)

| # | Livello | Consegna | Nota per le soluzioni |
|---|---|---|---|
| 1 | Base | Cambia `MAX_DIGITS` a 8 e verifica il limite | Una riga |
| 2 | Base | Aggiungi il tasto `00` | **Trappola:** con la logica attuale `0` + `00` darebbe `"00"`. Soluzione: se `currentInput === "0"` ignorare `00`; altrimenti aggiungerlo rispettando `MAX_DIGITS` |
| 3 | Intermedio | Percentuale come le calcolatrici reali: `200 + 10 %` deve dare `220` | In `percent()`: se `operator !== null && previousValue !== null`, `currentInput = format(previousValue * Number(currentInput) / 100)`; altrimenti dividere per 100 |
| 4 | Intermedio | Messaggio di errore personalizzato ("Non si divide per zero") e display rosso con una classe CSS | `showError(message)` + `display.classList.add("error")`, da rimuovere in `resetCalculator` |
| 5 | Sfida | Memoria `MC`, `MR`, `M+`, `M−` | Nuova variabile `memoryValue = 0`, nuovi `data-action`, nuovi `case`; `MR` scrive `format(memoryValue)` in `currentInput` e imposta `waitingForSecond = false` |
| 6 | Sfida | Sostituisci il `forEach` con **un solo listener** sul contenitore `#keys` (event delegation) | `document.getElementById("keys").addEventListener("click", function (event) { const key = event.target.closest(".key"); if (key === null) return; handleKey(key); });` Spiegare perché `closest` e non solo `target` |

Fornisci soluzioni **complete** di tutti e 6 gli esercizi dentro `<details>` "Riservato al docente".

## 10. Quiz: batteria di 60 domande

Genera un nuovo `questions.js` con **60 domande, 5 argomenti x 12**, nello **stesso formato** del quiz dell'Attività 1:

```js
const questionBank = [
  { id: 1, topic: "selettori", q: "...", code: "", options: ["a","b","c","d"], answer: 1, explanation: "..." },
  // ... id da 1 a 60, univoci
];
```

| topic | Contenuti da coprire (12 domande ciascuno) | Card da ripassare |
|---|---|---|
| `selettori` | `querySelectorAll`, `forEach`, `data-*`/`dataset`, `classList.toggle`, funzione anonima nel listener, cosa restituisce `querySelector` se non trova nulla | `#teoria` |
| `stato` | Cos'è lo stato, ruolo di `waitingForSecond`, `hasError`, `previousValue`, pattern "stato → `updateDisplay`", cosa succede dopo `=`, cosa dopo un errore | `#passo3` |
| `logica` | `switch`/`break`, esecuzione immediata (`2 + 3 × 4`), cambio operatore, tracce di sequenze di tasti, divisione per zero, `%` | `#passo3` |
| `stringhe` | `includes`, `slice(0, -1)`, `startsWith`, `replace`, `"5" + "3"`, `Number("")`, `toPrecision`, perché `0.1 + 0.2` non fa `0.3` | `#passo2` e `#passo4` |
| `debug` | Errori della sezione 8: lettura di Console, `null`, `undefined`, `NaN`, `Infinity`, listener che parte subito, `break` mancante, `=` al posto di `===` | `#errori` |

Regole:

- 4 opzioni, **una sola corretta**, distrattori plausibili (errori tipici reali degli studenti).
- Mix di tipi: teoria breve, lettura di codice (`code` valorizzato), traccia di una sequenza di tasti ("cosa mostra il display dopo `7 + 3 × 2 =`?"), "trova l'errore".
- **Verifica ogni risposta numerica eseguendo il codice di riferimento** della sezione 7.
- Le domande non devono dipendere l'una dall'altra.
- `explanation` di 1-2 frasi, che spiega il perché.
- Distribuisci `answer` tra 0, 1, 2, 3 in modo vario (il quiz mescola comunque le opzioni).
- Dopo la generazione, esegui un controllo automatico: 60 domande, id univoci, 12 per topic, 4 opzioni, `answer` tra 0 e 3.

Esempi del livello atteso:

```js
{ id: 1, topic: "selettori", q: "Cosa restituisce document.querySelectorAll(\".key\")?", code: "",
  options: ["Il primo elemento con classe key","Una raccolta di tutti gli elementi con classe key","Una stringa","Un numero"], answer: 1,
  explanation: "querySelectorAll restituisce tutti gli elementi che corrispondono, su cui si può usare forEach." },
{ id: 2, topic: "logica", q: "Qual è il display dopo questa sequenza di tasti?", code: "7 + 3 × 2 =",
  options: ["13","20","14","6"], answer: 1,
  explanation: "L'esecuzione è immediata: al tasto × viene calcolato 7 + 3 = 10, poi 10 × 2 = 20." },
{ id: 3, topic: "stringhe", q: "Cosa vale currentInput dopo currentInput.slice(0, -1) se prima era \"125\"?", code: "",
  options: ["\"12\"","\"25\"","\"1\"","\"125\""], answer: 0,
  explanation: "slice(0, -1) toglie l'ultimo carattere." }
```

Il quiz (`quiz.js`) è lo stesso dell'Attività 1: caricamento `questions.js` poi `quiz.js`, `shuffle` Fisher-Yates, `prepare` per mescolare le opzioni mantenendo l'indice corretto, `pickQuestions(2)` per topic (10 totali), anti-ripetizione in `localStorage` con chiave **diversa** (`"quizSeenIdsCalc2"`) per non interferire con l'Attività 1, schermata finale con i topic sbagliati e link alle card. Se il quiz esiste già nel progetto, riutilizzalo cambiando solo mappa topic → card e chiave di storage. Se i due quiz convivono nello stesso sito, rinomina la variabile in `questionBankCalc2`.

## 11. Stile e tono

- Italiano chiaro, tono incoraggiante, frasi brevi, niente gergo non spiegato.
- Spiega sempre il **perché**, non solo il come.
- Analogie utili: lo stato è "la memoria a breve termine della calcolatrice"; `waitingForSecond` è "il cartello: il prossimo numero è nuovo".
- Nessuna soluzione completa del progetto prima del passo corrispondente: ogni passo rivela solo il codice del passo.
- Spiega i pezzi più difficili con tabelle di traccia, non con paragrafi lunghi.

## 12. Accessibilità e responsive

- HTML semantico, un solo `<h1>` nelle pagine dell'attività, `lang="it"`, titoli gerarchici.
- Card leggibili a 360 px; blocchi di codice con `overflow-x: auto` e pulsante "Copia" (`navigator.clipboard`, con gestione del fallimento).
- Tasti veri `<button>` con `aria-label` dove il simbolo è ambiguo; focus visibile; `aria-live="polite"` sul display.
- Colore mai unico segnale: nel quiz usare anche testo/icona per corretto/errato.
- Rispetto di `prefers-reduced-motion` e `prefers-color-scheme`.

## 13. Consegna richiesta all'agente

1. Elenco delle scelte fatte e dei dubbi (massimo 8 righe).
2. Albero delle cartelle (sito dell'attività + progetto di partenza degli studenti).
3. Codice **completo** di ogni file, un blocco per file con il nome come titolo: pagina dell'attività a card, CSS, JS di navigazione/copia, `quiz.js`, `questions.js` (60 domande). Niente `...`, niente segnaposto.
4. Soluzioni docente complete (blank dei passi, 6 esercizi, domande di verifica).
5. Esito della checklist qui sotto.

### Checklist di accettazione

- [ ] La calcolatrice finale è identica per comportamento alla sezione 3 e supera **tutti** i casi della 3.4.
- [ ] Nessun `<select>`/`<option>` per le operazioni; nessun `eval`.
- [ ] Ogni passo ha al massimo 5 blank e le soluzioni coincidono con il codice di riferimento.
- [ ] Le 12 card esistono, nell'ordine e con gli id indicati.
- [ ] I micro-esempi di teoria usano contesti diversi dalla calcolatrice e funzionano.
- [ ] `questions.js`: 60 domande, id univoci, 12 per topic, risposte numeriche verificate col codice.
- [ ] Il quiz propone 10 domande diverse a ogni avvio, 2 per topic, con opzioni mescolate e punteggio corretto.
- [ ] Nessun `innerHTML` con dati del quiz.
- [ ] Nessun errore in Console; layout leggibile a 360 px.

Se un requisito è in conflitto con il template del sito, segnalalo prima di procedere. Non cambiare il comportamento della sezione 3 senza chiedere.
