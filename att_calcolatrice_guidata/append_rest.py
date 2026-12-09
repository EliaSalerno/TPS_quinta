# Append remaining cards (8-12) and closing markup to the guided index.html
p = r"D:/progetti_git/TPS_QUINTA/att_calcolatrice_guidata/index.html"

rest = r"""
        <!-- CARD 8: LAB 3 -->
        <article class="card" id="lab3" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 8 · Laboratorio — Passo 3 (il cuore)</span>
            <h2>Lab 3: operatori e uguale</h2>
          </header>
          <p><strong>Obiettivo:</strong> far funzionare <code>+ − × ÷</code> e <code>=</code>, con operazioni concatenate come una calcolatrice reale.</p>
          <p><strong>Concetti di teoria che usi qui:</strong> stato (<code>previousValue</code>, <code>operator</code>, <code>waitingForSecond</code>) (Card 3), <code>Number()</code>/<code>String()</code> (Card 3), <code>switch</code> e <code>return</code> (Card 4), oggetto mappa <code>symbols</code> (Card 4), <code>format/toPrecision</code> (Card 4).</p>

          <h3>Ragionamento (leggi con calma)</h3>
          <p>Una calcolatrice vera lavora a "operazione in sospeso": quando premi <code>8 +</code> non calcola ancora, <em>ricorda</em> 8 e "+". Quando poi inserisci <code>2</code> e premi <code>=</code> (o un altro operatore) esegue il calcolo.</p>
          <ul>
            <li><code>previousValue</code> = il primo numero (numero, non stringa).</li>
            <li><code>operator</code> = l'operazione da fare (<code>"+"</code>, <code>"-"</code>, <code>"*"</code>, <code>"/"</code>).</li>
            <li><code>waitingForSecond</code> = "ho appena premuto un operatore, il prossimo numero deve ricominciare da capo".</li>
          </ul>
          <p><strong>Esecuzione immediata:</strong> se premi <code>2 + 3 ×</code>, quando arriva <code>×</code> c'è già una somma in sospeso con il secondo numero pronto: quindi calcoliamo prima <code>2+3=5</code>, mostriamo 5, e mettiamo in sospeso <code>5 ×</code>. Per questo <code>2 + 3 × 4 =</code> dà <code>20</code> (non 14), come le calcolatrici base.</p>

          <h3>Tabella di traccia</h3>
          <p>Segui cosa succede dentro le variabili per <code>8 + 2 =</code> e poi un nuovo <code>5</code>:</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Tasto</th><th>currentInput</th><th>previousValue</th><th>operator</th><th>waitingForSecond</th></tr></thead>
              <tbody>
                <tr><td>(inizio)</td><td><code>"0"</code></td><td><code>null</code></td><td><code>null</code></td><td><code>false</code></td></tr>
                <tr><td><code>8</code></td><td><code>"8"</code></td><td><code>null</code></td><td><code>null</code></td><td><code>false</code></td></tr>
                <tr><td><code>+</code></td><td><code>"8"</code></td><td><code>8</code></td><td><code>"+"</code></td><td><code>true</code></td></tr>
                <tr><td><code>2</code></td><td><code>"2"</code></td><td><code>8</code></td><td><code>"+"</code></td><td><code>false</code></td></tr>
                <tr><td><code>=</code></td><td><code>"10"</code></td><td><code>null</code></td><td><code>null</code></td><td><code>true</code></td></tr>
                <tr><td><code>5</code></td><td><code>"5"</code></td><td><code>null</code></td><td><code>null</code></td><td><code>false</code></td></tr>
              </tbody>
            </table>
          </div>

          <h3>Codice (completa i 5 blank <code>___</code>)</h3>
          <div class="code-block">
            <div class="code-bar"><span class="code-lang">app.js — Passo 3 (aggiunte/sostituzioni)</span><button type="button" class="copy-btn" aria-label="Copia il codice">Copia</button></div>
            <pre><code>// ===== 2) Stato =====
let currentInput = "0";
let previousValue = null;
let operator = null;
let waitingForSecond = false;
const MAX_DIGITS = 12;
const symbols = { "+": "+", "-": "−", "*": "×", "/": "÷" };

function format(number) {
  // Arrotonda a 12 cifre significative per evitare 0.30000000000000004
  return String(Number(number.toPrecision(12)));
}

function calculate(a, b, op) {
  switch (op) {
    case "+": return a + b;
    case "-": return a - b;
    case "*": return a * ___;   // (1)
    case "/": return b === 0 ? ___ : a / b; // (2) null = errore
    default:  return b;
  }
}

function updateDisplay() {
  display.textContent = currentInput.replace(".", ",");
}

function chooseOperator(nextOperator) {
  const inputValue = Number(currentInput);

  if (operator !== null &amp;&amp; !waitingForSecond) {
    // c'è già un'operazione in sospeso e il secondo numero è pronto: calcolo prima
    const result = calculate(previousValue, inputValue, ___); // (3)
    if (result === null) { showError(); return; }
    previousValue = result;
    currentInput = format(result);
  } else if (operator === null) {
    // prima volta che premo un operatore: salvo il numero corrente
    previousValue = ___; // (4)
  }
  // se c'era un operatore ma aspettavo il secondo numero: cambio solo operatore

  operator = nextOperator;
  waitingForSecond = ___; // (5)
}

function equals() {
  if (operator === null || waitingForSecond) return;
  const result = calculate(previousValue, Number(currentInput), operator);
  if (result === null) { showError(); return; }
  currentInput = format(result);
  previousValue = null;
  operator = null;
  waitingForSecond = true; // il prossimo numero deve ripartire da capo
}

// Aggiungi questi case nello switch di handleKey:
//   case "operator":  chooseOperator(value);  break;
//   case "equals":    equals();               break;</code></pre>
          </div>

          <div class="note warn">
            <p><strong>Nota:</strong> <code>showError()</code> la scriviamo nel Lab 4. Per ora, per testare, crea una versione temporanea: <code>function showError() { currentInput = "Errore"; }</code> (poi la sostituirai).</p>
          </div>

          <h3>Cosa deve succedere (test)</h3>
          <ul>
            <li><code>8 + 2 =</code> → <code>10</code></li>
            <li><code>5 − 8 =</code> → <code>-3</code></li>
            <li><code>2 + 3 × 4 =</code> → <code>20</code> (esecuzione immediata)</li>
            <li><code>5 + × 3 =</code> → <code>15</code> (cambio operatore)</li>
            <li><code>5 + 3 = + 2 =</code> → <code>10</code> (continua dal risultato)</li>
          </ul>

          <details>
            <summary>Riservato al docente — soluzioni Lab 3</summary>
            <p>Blank nell'ordine: (1) <code>b</code> · (2) <code>null</code> · (3) <code>operator</code> · (4) <code>inputValue</code> · (5) <code>true</code>.</p>
          </details>
        </article>

        <!-- CARD 9: LAB 4 -->
        <article class="card" id="lab4" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 9 · Laboratorio — Passo 4</span>
            <h2>Lab 4: casi limite (errore, percentuale, decimali)</h2>
          </header>
          <p><strong>Obiettivo:</strong> rendere la calcolatrice robusta: gestire divisione per zero, percentuale e numeri decimali "strani".</p>
          <p><strong>Concetti di teoria che usi qui:</strong> <code>hasError</code> nello stato (Card 3), <code>null</code> come segnale di errore + <code>return</code> guardia (Card 4), <code>toPrecision</code> (Card 4).</p>

          <h3>Codice (completa i 3 blank <code>___</code>)</h3>
          <div class="code-block">
            <div class="code-bar"><span class="code-lang">app.js — Passo 4 (aggiunte)</span><button type="button" class="copy-btn" aria-label="Copia il codice">Copia</button></div>
            <pre><code>// Aggiungi hasError allo stato
let hasError = false;

function format(number) {
  // FORNITA GIÀ COMPLETA: arrotonda a 12 cifre significative
  // e toglie zeri/rumore binario (es. 0.1 + 0.2 -&gt; "0.3")
  return String(Number(number.toPrecision(12)));
}

function showError() {
  currentInput = "Errore";
  previousValue = null;
  operator = null;
  waitingForSecond = true;
  hasError = ___; // (1)
}

function percent() {
  if (hasError) return;
  currentInput = format(Number(currentInput) / ___); // (2)
}

function handleKey(key) {
  // Se c'è un errore, qualunque tasto (tranne nulla) riparte da zero
  if (hasError) {
    resetCalculator();
    hasError = ___; // (3) resetCalculator non lo azzera: lo facciamo qui
  }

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

// Aggiorna anche resetCalculator per azzerare hasError:
function resetCalculator() {
  currentInput = "0";
  previousValue = null;
  operator = null;
  waitingForSecond = false;
  hasError = false;
}</code></pre>
          </div>

          <h3>Cosa deve succedere (test)</h3>
          <ul>
            <li><code>5 ÷ 0 =</code> → <code>Errore</code>. Poi premi <code>7</code> → riparte da <code>7</code>.</li>
            <li><code>0 , 1 + 0 , 2 =</code> → <code>0,3</code> (non <code>0,30000000000000004</code>).</li>
            <li><code>2 0 0 %</code> → <code>2</code>.</li>
            <li><code>1 ÷ 3 =</code> → <code>0,333333333333</code>.</li>
          </ul>

          <details>
            <summary>Riservato al docente — soluzioni Lab 4</summary>
            <p>Blank nell'ordine: (1) <code>true</code> · (2) <code>100</code> · (3) <code>false</code>.</p>
          </details>
        </article>

        <!-- CARD 10: LAB 5 -->
        <article class="card" id="lab5" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 10 · Laboratorio — Passo 5 (rifinitura)</span>
            <h2>Lab 5: operatore attivo, espressione e tastiera</h2>
          </header>
          <p><strong>Obiettivo:</strong> rendere la calcolatrice più chiara e comoda: evidenziare l'operatore scelto, mostrare l'espressione in alto, supportare la tastiera fisica.</p>
          <p><strong>Concetti di teoria che usi qui:</strong> <code>classList.toggle</code> (Card 2), oggetto mappa <code>symbols</code> (Card 4), evento <code>keydown</code>.</p>

          <h3>Teoria breve: evento <code>keydown</code></h3>
          <p>Quando premi un tasto della tastiera, il browser genera un evento <code>keydown</code> su <code>document</code>. <code>event.key</code> indica il tasto premuto (es. <code>"7"</code>, <code>"+"</code>, <code>"Enter"</code>, <code>"Backspace"</code>, <code>"Escape"</code>). <code>event.preventDefault()</code> impedisce il comportamento predefinito del browser.</p>

          <h3>Codice (completa i 3 blank <code>___</code>)</h3>
          <div class="code-block">
            <div class="code-bar"><span class="code-lang">app.js — Passo 5 (aggiunte)</span><button type="button" class="copy-btn" aria-label="Copia il codice">Copia</button></div>
            <pre><code>const expression = document.getElementById("expression");

function updateDisplay() {
  display.textContent = currentInput.replace(".", ",");
  expression.textContent = (operator !== null &amp;&amp; previousValue !== null)
    ? format(previousValue) + " " + symbols[operator]
    : "";

  // Evidenzio l'operatore attivo
  keys.forEach(function (key) {
    const isActive = key.dataset.action === "operator"
      &amp;&amp; key.dataset.value === ___        // (1) confronta con l'operatore corrente
      &amp;&amp; waitingForSecond;
    key.classList.toggle("active", ___);  // (2) accendo/spengo la classe
  });
}

// Tastiera fisica
document.addEventListener("keydown", function (event) {
  let key;
  if (event.key &gt;= "0" &amp;&amp; event.key &lt;= "9") {
    key = document.querySelector('.key[data-value="' + event.key + '"]');
  } else if (event.key === "." || event.key === ",") {
    key = document.querySelector('.key[data-action="decimal"]');
  } else if (event.key === "Enter" || event.key === "=") {
    key = document.querySelector('.key[data-action="equals"]');
  } else if (event.key === "Backspace") {
    key = document.querySelector('.key[data-action="backspace"]');
  } else if (event.key === "Escape") {
    key = document.querySelector('.key[data-action="clear"]');
  } else if (["+", "-", "*", "/", "%"].includes(event.key)) {
    key = document.querySelector('.key[data-value="' + event.key + '"]');
  }

  if (key) {
    event.___();   // (3) evita comportamenti predefiniti del browser
    handleKey(key);
  }
});</code></pre>
          </div>

          <h3>Cosa deve succedere (test)</h3>
          <ul>
            <li>Premi <code>8</code> poi <code>+</code> → il tasto <code>+</code> resta evidenziato e sopra il display appare <code>8 +</code>.</li>
            <li>Premi un altro operatore → l'evidenziazione si sposta.</li>
            <li>Dopo <code>=</code> nessun operatore è evidenziato e la riga espressione è vuota.</li>
            <li>Usa la tastiera: cifre, <code>+</code> <code>-</code> <code>*</code> <code>/</code>, <code>Invio</code>, <code>Backspace</code>, <code>Esc</code>, <code>.</code> funzionano.</li>
          </ul>

          <details>
            <summary>Riservato al docente — soluzioni Lab 5</summary>
            <p>Blank nell'ordine: (1) <code>operator</code> · (2) <code>isActive</code> · (3) <code>preventDefault</code>.</p>
          </details>
        </article>

        <!-- CARD 11: ERRORI E COLLAUDO -->
        <article class="card" id="collaudo" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 11 · Verifica pratica</span>
            <h2>Errori comuni e collaudo</h2>
          </header>

          <h3>Errori comuni (sintomo → causa → soluzione)</h3>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Sintomo</th><th>Causa probabile</th><th>Soluzione</th></tr></thead>
              <tbody>
                <tr><td>Cliccando i tasti non succede nulla</td><td>Selettore sbagliato o script caricato male</td><td>Controlla <code>querySelectorAll(".key")</code> e che <code>&lt;script src="app.js"&gt;</code> sia in fondo al body</td></tr>
                <tr><td><code>TypeError: ... of null</code></td><td><code>getElementById</code> non trova l'elemento (id scritto male)</td><td>Controlla che l'id nell'HTML corrisponda esattamente</td></tr>
                <tr><td>Il calcolo parte subito (al caricamento)</td><td>Hai messo le parentesi: <code>handleKey(key)</code></td><td>Passa una funzione anonima: <code>function () { handleKey(key); }</code></td></tr>
                <tr><td>Le cifre si aggiungono al risultato dopo <code>=</code></td><td><code>waitingForSecond</code> non gestito</td><td>Dopo <code>=</code> metti <code>waitingForSecond = true</code>; in <code>inputDigit</code> se è true riparti da capo</td></tr>
                <tr><td>Vengono due virgole nello stesso numero</td><td>Manca il controllo <code>includes(".")</code></td><td>Aggiungi il punto solo se non è già presente</td></tr>
                <tr><td><code>0.1 + 0.2</code> dà <code>0.30000000000000004</code></td><td>Imprecisione binaria dei decimali</td><td>Usa <code>format()</code> con <code>toPrecision(12)</code></td></tr>
                <tr><td>Divisione per zero dà <code>Infinity</code></td><td>Caso non gestito</td><td>In <code>calculate</code> se <code>b === 0</code> restituisci <code>null</code>, poi mostra <code>Errore</code></td></tr>
                <tr><td>Dopo <code>Errore</code> la calcolatrice è bloccata</td><td><code>hasError</code> non azzerato</td><td>Al primo tasto dopo l'errore fai <code>resetCalculator()</code></td></tr>
                <tr><td>L'operatore sbagliato resta evidenziato</td><td><code>classList.toggle</code> non aggiornato</td><td>Aggiorna le classi dentro <code>updateDisplay()</code> (unico punto)</td></tr>
                <tr><td><code>=</code> viene usato come assegnazione</td><td>Hai scritto <code>if (operator = "+")</code></td><td>Usa il confronto stretto <code>===</code></td></tr>
              </tbody>
            </table>
          </div>

          <h3>Checklist di collaudo (prova a mano)</h3>
          <p>Spunta mentalmente ogni caso. Se uno fallisce, riguarda il passo indicato.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Sequenza tasti</th><th>Display atteso</th><th>Controlla</th></tr></thead>
              <tbody>
                <tr><td><code>8 + 2 =</code></td><td><code>10</code></td><td>Lab 3</td></tr>
                <tr><td><code>0 , 1 + 0 , 2 =</code></td><td><code>0,3</code></td><td>Lab 4 (format)</td></tr>
                <tr><td><code>5 ÷ 0 =</code></td><td><code>Errore</code></td><td>Lab 4</td></tr>
                <tr><td><code>2 + 3 × 4 =</code></td><td><code>20</code></td><td>Lab 3 (immediata)</td></tr>
                <tr><td><code>5 + × 3 =</code></td><td><code>15</code></td><td>Lab 3 (cambio op.)</td></tr>
                <tr><td><code>7 ±</code> poi <code>±</code></td><td><code>-7</code> poi <code>7</code></td><td>Lab 2</td></tr>
                <tr><td><code>1 2 ⌫</code></td><td><code>1</code></td><td>Lab 2</td></tr>
                <tr><td><code>9 ⌫</code></td><td><code>0</code></td><td>Lab 2</td></tr>
                <tr><td><code>5 + 3 = + 2 =</code></td><td><code>10</code></td><td>Lab 3</td></tr>
                <tr><td><code>2 0 0 %</code></td><td><code>2</code></td><td>Lab 4</td></tr>
                <tr><td><code>1 ÷ 3 =</code></td><td><code>0,333333333333</code></td><td>Lab 4 (format)</td></tr>
                <tr><td><code>3 , , 5</code></td><td><code>3,5</code></td><td>Lab 2 (doppia virgola)</td></tr>
                <tr><td><code>=</code> (da solo)</td><td><code>0</code></td><td>Lab 3</td></tr>
                <tr><td><code>5 + 3 = 4</code></td><td><code>4</code> (numero nuovo)</td><td>Lab 2/3</td></tr>
                <tr><td><code>5 − 8 =</code></td><td><code>-3</code></td><td>Lab 3</td></tr>
                <tr><td><code>5 ÷ 0 = 7</code></td><td><code>7</code> (riparte)</td><td>Lab 4</td></tr>
                <tr><td><code>5 + =</code></td><td><code>5</code> (ignorato)</td><td>Lab 3</td></tr>
                <tr><td><code>0 0 0 7</code></td><td><code>7</code></td><td>Lab 1</td></tr>
                <tr><td><code>4 × 2 + 1 =</code></td><td><code>9</code></td><td>Lab 3</td></tr>
              </tbody>
            </table>
          </div>
        </article>

        <!-- CARD 12: ESERCIZI E QUIZ -->
        <article class="card" id="quiz" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 12 · Esercizi e verifica</span>
            <h2>Esercizi e quiz</h2>
          </header>

          <h3>Esercizi (dal più semplice al più difficile)</h3>
          <ol>
            <li><strong>Doppio zero:</strong> aggiungi il tasto <code>00</code> (funziona come due zeri, ma non deve creare <code>00</code> da solo).</li>
            <li><strong>Limite con messaggio:</strong> quando si raggiungono 12 cifre, mostra brevemente un messaggio sotto il display ("Massimo 12 cifre").</li>
            <li><strong>Percentuale stile calcolatrice:</strong> fai in modo che <code>200 + 10 %</code> calcoli il 10% di 200 e mostri <code>220</code> quando premi <code>=</code> (più difficile: richiede di usare <code>previousValue</code>).</li>
            <li><strong>Tasto radice quadrata:</strong> aggiungi <code>√</code> che calcola la radice del numero mostrato (gestisci il negativo come errore).</li>
            <li><strong>Memoria (M+, MR, MC):</strong> aggiungi tre tasti per memorizzare un numero, richiamarlo e azzerare la memoria.</li>
            <li><strong>Storico:</strong> mostra sotto la calcolatrice le ultime 5 operazioni eseguite.</li>
          </ol>

          <details>
            <summary>Riservato al docente — tracce di soluzione (sintesi)</summary>
            <ul>
              <li><strong>00:</strong> in <code>inputDigit</code> tratta <code>"00"</code> come caso speciale: se <code>currentInput === "0"</code> non fare nulla; altrimenti concatena <code>"00"</code> rispettando il limite cifre.</li>
              <li><strong>Limite:</strong> aggiungi un <code>&lt;div id="hint"&gt;</code> e in <code>inputDigit</code> quando il limite è raggiunto scrivi il messaggio e lo svuoti al tasto successivo.</li>
              <li><strong>% stile calcolatrice:</strong> in <code>percent()</code> se esiste <code>previousValue</code> e operatore <code>+/-</code> calcola <code>previousValue * (currentInput/100)</code>; per <code>*</code>/<code>/</code> usa <code>currentInput/100</code>.</li>
              <li><strong>√:</strong> se <code>Number(currentInput) &lt; 0</code> chiama <code>showError()</code>, altrimenti <code>currentInput = format(Math.sqrt(Number(currentInput)))</code>.</li>
              <li><strong>Memoria:</strong> aggiungi una variabile di stato <code>memory = 0</code> e tre azioni <code>mem-plus</code>, <code>mem-recall</code>, <code>mem-clear</code>.</li>
              <li><strong>Storico:</strong> array di stringhe <code>history</code>; a ogni <code>equals</code> valido fai <code>history.unshift(...)</code> e tieni solo 5 elementi, poi renderizza la lista.</li>
            </ul>
          </details>

          <h3>Quiz di verifica</h3>
          <p class="quiz-intro">10 domande casuali: 2 per ognuno dei 5 argomenti. Le domande cambiano a ogni avvio. Scegli una risposta e leggi la spiegazione.</p>

          <div class="quiz-shell">
            <div class="quiz-top">
              <span id="question-counter" class="quiz-counter">Domanda 1 di 10</span>
              <span id="score-counter" class="quiz-score">Punteggio: 0</span>
            </div>
            <div class="progress-track quiz-progress-track" aria-hidden="true">
              <div id="quiz-progress-bar" class="progress-fill" style="width: 10%;"></div>
            </div>

            <p id="quiz-loading" class="quiz-loading">Caricamento del quiz...</p>

            <section id="quiz-stage" hidden>
              <h3 id="question-text" class="question-text"></h3>
              <pre id="question-code" class="question-code" hidden><code></code></pre>
              <div id="options-list" class="options-list" aria-label="Opzioni di risposta"></div>

              <div id="feedback-box" class="feedback" aria-live="polite" aria-atomic="true" hidden>
                <span id="feedback-icon" class="feedback-icon" aria-hidden="true"></span>
                <div>
                  <p id="feedback-title" class="feedback-title"></p>
                  <p id="feedback-text" class="feedback-text"></p>
                </div>
              </div>

              <div class="quiz-actions">
                <button id="next-btn" type="button" class="btn btn-primary" disabled>Avanti</button>
              </div>
            </section>

            <section id="quiz-summary" hidden aria-live="polite">
              <span class="eyebrow">Risultato finale</span>
              <h3 class="summary-heading">Verifica completata</h3>
              <p id="summary-message" class="summary-message"></p>

              <div class="summary-grid">
                <div class="stat">
                  <span>Risposte corrette</span>
                  <strong id="summary-score">0 / 10</strong>
                </div>
                <div class="stat">
                  <span>Percentuale</span>
                  <strong id="summary-percent">0%</strong>
                </div>
              </div>

              <div id="summary-topics" class="summary-topics"></div>

              <div class="quiz-actions">
                <button id="new-quiz-btn" type="button" class="btn btn-secondary">Nuovo quiz</button>
                <button id="back-theory-btn" type="button" class="btn btn-primary" data-target="teoria-dom">Torna alla teoria</button>
              </div>
            </section>

            <div id="quiz-error" class="quiz-error" hidden></div>
          </div>
        </article>
      </div>

      <div class="card-controls">
        <button id="prev-card" type="button" class="btn btn-secondary">← Indietro</button>
        <button id="next-card" type="button" class="btn btn-primary">Avanti →</button>
      </div>
    </main>

    <footer class="site-footer">
      <div class="app-shell footer-inner">
        <span>Template didattico HTML · CSS · JS — Classe 5ª Informatica</span>
        <a href="#quiz" data-target="quiz">Vai al quiz →</a>
      </div>
    </footer>
  </div>

  <script src="js/questions.js"></script>
  <script src="js/quiz.js"></script>
  <script src="js/app.js"></script>
</body>
</html>
"""

with open(p, 'a', encoding='utf-8') as f:
    f.write(rest)
print('ok')
