# Builds the guided index.html (appends lab cards)
path = 'D:/progetti_git/TPS_QUINTA/att_calcolatrice_guidata/index.html'

LAB = r"""
        <!-- CARD 6: LAB 1 -->
        <article class="card" id="lab1" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 6 · Laboratorio — Passo 1</span>
            <h2>Lab 1: display e cifre</h2>
          </header>
          <p><strong>Obiettivo:</strong> mostrare sul display le cifre che l'utente preme, costruendo numeri a più cifre.</p>
          <p><strong>Concetti di teoria che usi qui:</strong> <code>querySelectorAll</code> + <code>forEach</code> (Card 2), <code>dataset</code> (Card 2), funzione anonima nel listener (Card 2), stato + <code>updateDisplay</code> (Card 3), stringhe/concatenazione (Card 3).</p>

          <h3>Ragionamento</h3>
          <ul>
            <li>Prendiamo il display e tutti i tasti.</li>
            <li>Teniamo in <code>currentInput</code> (stringa) il numero che si sta scrivendo.</li>
            <li>Quando premi una cifra: se il display è <code>"0"</code> lo sostituisco, altrimenti concateno in coda. Limite 12 cifre.</li>
            <li>Ogni azione finisce con <code>updateDisplay()</code>.</li>
          </ul>

          <h3>Codice (completa i 4 blank <code>___</code>)</h3>
          <div class="code-block">
            <div class="code-bar"><span class="code-lang">app.js — Passo 1</span><button type="button" class="copy-btn" aria-label="Copia il codice">Copia</button></div>
            <pre><code>// ===== 1) Elementi della pagina =====
const display = document.getElementById("display");
const keys = document.___(" .key"); // seleziona tutti i tasti (selettore CSS di classe)

// ===== 2) Stato della calcolatrice =====
let currentInput = "0"; // numero che si sta scrivendo (stringa)
const MAX_DIGITS = 12;

// ===== 3) Aggiorna il display (UNICO punto che scrive sullo schermo) =====
function updateDisplay() {
  // Mostro la virgola italiana al posto del punto interno
  display.textContent = currentInput.replace(".", ",");
}

// ===== 4) Azione: inserimento cifra =====
function inputDigit(digit) {
  if (currentInput === "0") {
    // sostituisco lo zero iniziale con la cifra premuta
    currentInput = ___;
  } else if (currentInput.length &lt; MAX_DIGITS) {
    // concateno la cifra in coda (stringa + stringa)
    currentInput = currentInput + ___;
  }
  // se ho già 12 cifre, ignoro il tasto
}

// ===== 5) Gestione click sui tasti =====
function handleKey(key) {
  const action = key.dataset.___; // leggiamo il tipo di tasto (digit, operator, ...)
  const value = key.dataset.value;

  if (action === "digit") {
    inputDigit(value);
  }
  updateDisplay();
}

// Collego tutti i tasti: per ogni tasto ascolto il click
keys.___(function (key) {
  key.addEventListener("click", function () {
    handleKey(key);
  });
});

// Mostro lo stato iniziale
updateDisplay();</code></pre>
          </div>

          <h3>Cosa deve succedere (test)</h3>
          <ul>
            <li>Premi <code>7</code> → display <code>7</code> (lo zero viene sostituito).</li>
            <li>Premi <code>1</code>, <code>2</code>, <code>3</code> → display <code>123</code>.</li>
            <li>Premi <code>0</code>, <code>0</code>, <code>7</code> da situazione iniziale → deve restare <code>7</code> (niente <code>007</code>).</li>
          </ul>

          <h3>Perché funziona così</h3>
          <p><code>currentInput</code> è una <strong>stringa</strong> proprio per poter fare concatenazione (<code>"1" + "2"</code> = <code>"12"</code>). Se fosse un numero, <code>1 + 2</code> farebbe <code>3</code>. Il controllo <code>currentInput === "0"</code> evita gli zeri iniziali inutili. <code>updateDisplay()</code> è l'unica funzione che tocca il DOM.</p>

          <details>
            <summary>Riservato al docente — soluzioni Lab 1</summary>
            <p>Blank nell'ordine: <code>querySelectorAll</code> · <code>digit</code> · <code>digit</code> · <code>action</code> · <code>forEach</code>.</p>
          </details>
        </article>

        <!-- CARD 7: LAB 2 -->
        <article class="card" id="lab2" tabindex="-1" hidden>
          <header class="card-head">
            <span class="eyebrow">Card 7 · Laboratorio — Passo 2</span>
            <h2>Lab 2: virgola, C, ⌫, ±</h2>
          </header>
          <p><strong>Obiettivo:</strong> completare l'inserimento dei numeri (virgola decimale) e aggiungere i tasti di correzione.</p>
          <p><strong>Concetti di teoria che usi qui:</strong> metodi di stringa <code>includes</code>, <code>slice</code>, <code>startsWith</code> (Card 3), stato booleano <code>waitingForSecond</code> (Card 3), <code>switch</code> e <code>return</code> (Card 4).</p>

          <h3>Ragionamento</h3>
          <ul>
            <li><strong>Virgola:</strong> internamente usiamo il punto <code>"."</code> (JS usa il punto per i decimali), ma sul display mostreremo la virgola. Se il numero contiene già un punto, non ne aggiungo un altro. Se l'utente preme la virgola dopo un operatore, il numero deve partire da <code>"0."</code>.</li>
            <li><strong>C:</strong> riporta tutto allo stato iniziale.</li>
            <li><strong>⌫:</strong> toglie l'ultimo carattere; se resta vuoto o solo <code>"-"</code>, torna a <code>"0"</code>. Se stiamo aspettando il secondo numero, ignoriamo.</li>
            <li><strong>±:</strong> cambia segno. Sullo <code>"0"</code> non fa nulla.</li>
          </ul>

          <h3>Codice (completa i 5 blank <code>___</code>)</h3>
          <div class="code-block">
            <div class="code-bar"><span class="code-lang">app.js — aggiunte del Passo 2</span><button type="button" class="copy-btn" aria-label="Copia il codice">Copia</button></div>
            <pre><code>// ===== 2) Stato (aggiungi waitingForSecond) =====
let currentInput = "0";
let waitingForSecond = false; // true = il prossimo numero ricomincia da capo
const MAX_DIGITS = 12;

function inputDigit(digit) {
  if (waitingForSecond) {
    currentInput = digit;          // riparto da capo
    waitingForSecond = false;
  } else if (currentInput === "0") {
    currentInput = digit;
  } else if (currentInput.replace("-", "").replace(".", "").length &lt; MAX_DIGITS) {
    currentInput = currentInput + digit;
  }
}

function inputDecimal() {
  if (waitingForSecond) {
    currentInput = ___;             // (1) riparto da "0."
    waitingForSecond = false;
  } else if (!currentInput.___(".")) { // (2) aggiungo solo se NON c'è già
    currentInput = currentInput + ".";
  }
}

function resetCalculator() {
  currentInput = "0";
  waitingForSecond = ___;           // (3) torno allo stato iniziale
}

function backspace() {
  if (waitingForSecond) return;
  currentInput = currentInput.length &gt; 1 ? currentInput.___(0, -1) : "0"; // (4)
  if (currentInput === "-") currentInput = "0";
}

function toggleSign() {
  if (currentInput === "0") return;
  currentInput = currentInput.startsWith("-")
    ? currentInput.slice(1)
    : ___ + currentInput;           // (5) aggiungo il meno davanti
}

function handleKey(key) {
  const action = key.dataset.action;
  const value = key.dataset.value;
  switch (action) {
    case "digit":     inputDigit(value);   break;
    case "decimal":   inputDecimal();      break;
    case "clear":     resetCalculator();   break;
    case "backspace": backspace();         break;
    case "sign":      toggleSign();        break;
  }
  updateDisplay();
}</code></pre>
          </div>

          <h3>Cosa deve succedere (test)</h3>
          <ul>
            <li><code>3 , , 5</code> → display <code>3,5</code> (la seconda virgola viene ignorata).</li>
            <li><code>1 2 ⌫</code> → <code>1</code>; poi <code>⌫</code> → <code>0</code>.</li>
            <li><code>7 ±</code> → <code>-7</code>; di nuovo <code>±</code> → <code>7</code>.</li>
            <li><code>C</code> riporta a <code>0</code>.</li>
          </ul>

          <h3>Perché funziona così</h3>
          <p>La virgola è gestita come carattere <code>"."</code> dentro la stringa di stato (comodo per <code>Number()</code> dopo), ma <code>updateDisplay()</code> la mostra come <code>","</code>. <code>slice(0, -1)</code> è il modo più semplice per "togliere l'ultimo carattere". Il flag <code>waitingForSecond</code> prepara il terreno al passo successivo.</p>

          <details>
            <summary>Riservato al docente — soluzioni Lab 2</summary>
            <p>Blank nell'ordine: (1) <code>"0."</code> · (2) <code>includes</code> · (3) <code>false</code> · (4) <code>slice</code> · (5) <code>"-"</code>.</p>
          </details>
        </article>
"""
open(path, 'a', encoding='utf-8').write(LAB)
print('ok')
