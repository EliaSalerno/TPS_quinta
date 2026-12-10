# Guida completa alla manipolazione del DOM in JavaScript

Questa guida copre tutto ciò che serve per lavorare con il DOM in JavaScript "vanilla", senza librerie: dalla selezione degli elementi agli eventi, dalle performance alla sicurezza, con esempi pronti da copiare.

## 1. Cos'è il DOM

Il **DOM** (Document Object Model) è la rappresentazione ad albero della pagina HTML che il browser costruisce e mette a disposizione di JavaScript. Ogni tag, attributo e frammento di testo diventa un **nodo**.

```html
<body>
  <h1 id='titolo'>Ciao</h1>
  <p class='testo'>Un paragrafo</p>
</body>
```

L'albero risultante: `document` → `html` → `body` → (`h1`, `p`) → nodi di testo.

I tipi di nodo principali:

- **Element**: i tag HTML (`div`, `p`, `a`...)
- **Text**: il testo contenuto negli elementi
- **Comment**: i commenti HTML
- **Document**: la radice (`document`)
- **DocumentFragment**: contenitore leggero non attaccato alla pagina

L'oggetto globale `document` è il punto di ingresso per tutto. Ricorda di eseguire il codice quando il DOM è pronto: metti lo script con `defer` oppure a fine `body`, oppure usa:

```js
document.addEventListener('DOMContentLoaded', () => {
  console.log('DOM pronto');
});
```

## 2. Selezionare elementi

### Metodi moderni (consigliati)

```js
// Primo elemento che corrisponde al selettore CSS (oppure null)
const titolo = document.querySelector('#titolo');

// Tutti gli elementi che corrispondono (NodeList statica)
const paragrafi = document.querySelectorAll('p.testo');

// Si può cercare anche dentro un elemento
const link = document.querySelector('nav').querySelectorAll('a');
```

### Metodi classici

```js
document.getElementById('titolo');          // un elemento
document.getElementsByClassName('testo');   // HTMLCollection live
document.getElementsByTagName('p');         // HTMLCollection live
document.getElementsByName('email');        // per attributo name
```

### NodeList vs HTMLCollection

| | NodeList (`querySelectorAll`) | HTMLCollection (`getElementsBy...`) |
|---|---|---|
| Aggiornamento | statica (snapshot) | **live** (si aggiorna da sola) |
| `forEach` | sì | no |
| Conversione in array | `Array.from(x)` oppure `[...x]` | `Array.from(x)` oppure `[...x]` |

### Controllare se un elemento corrisponde

```js
el.matches('.attivo');        // true/false
el.closest('.card');          // antenato più vicino che corrisponde (o null)
el.contains(altroElemento);   // true se altroElemento è discendente
```

**Buona pratica:** controlla sempre che il risultato non sia `null` prima di usarlo, oppure usa l'optional chaining: `document.querySelector('#x')?.classList.add('ok')`.

## 3. Navigare nel DOM

A partire da un elemento puoi spostarti nell'albero:

```js
const el = document.querySelector('.card');

el.parentElement;            // genitore
el.children;                 // figli (solo elementi)
el.firstElementChild;        // primo figlio elemento
el.lastElementChild;         // ultimo figlio elemento
el.previousElementSibling;   // fratello precedente
el.nextElementSibling;       // fratello successivo
```

Esistono anche le versioni che includono i nodi di testo e commento (`childNodes`, `firstChild`, `nextSibling`, `parentNode`), ma nella pratica quelle "Element" sono quasi sempre più comode perché ignorano gli spazi bianchi tra i tag.

## 4. Leggere e modificare contenuto

### `textContent`, `innerText`, `innerHTML`

```js
const p = document.querySelector('p');

p.textContent = 'Nuovo testo';     // solo testo, sicuro, veloce
p.innerText = 'Nuovo testo';       // tiene conto di CSS/visibilità, più lento
p.innerHTML = '<b>Grassetto</b>';  // interpreta HTML (attenzione alla sicurezza!)
```

- **`textContent`**: restituisce tutto il testo, anche quello nascosto. È la scelta predefinita.
- **`innerText`**: rispetta ciò che l'utente vede (ignora elementi `display: none`) e forza un reflow.
- **`innerHTML`**: utile per inserire markup, ma **mai** con input dell'utente non sanitizzato (vedi sezione Sicurezza).

### Altri metodi utili

```js
el.outerHTML;                          // HTML dell'elemento incluso il tag stesso
el.insertAdjacentHTML('beforeend', '<li>Nuovo</li>');  // inserisce HTML senza ricreare i figli
el.replaceChildren();                  // svuota l'elemento
el.replaceChildren(nodoA, nodoB);      // sostituisce tutti i figli
```

## 5. Attributi, classi, stili e dataset

### Attributi

```js
const img = document.querySelector('img');

img.getAttribute('src');
img.setAttribute('alt', 'Descrizione');
img.hasAttribute('hidden');
img.removeAttribute('title');
img.toggleAttribute('hidden');   // aggiunge/toglie un attributo booleano
```

Molti attributi sono anche **proprietà** dell'oggetto: `img.src`, `a.href`, `input.value`, `input.checked`, `el.id`, `el.className`. Attenzione: attributo e proprietà possono differire. Esempio: `input.getAttribute('value')` è il valore iniziale scritto nell'HTML, mentre `input.value` è il valore corrente.

### Classi con `classList`

```js
el.classList.add('attivo', 'evidenziato');
el.classList.remove('nascosto');
el.classList.toggle('aperto');          // aggiunge o toglie
el.classList.toggle('aperto', true);    // forza lo stato
el.classList.contains('attivo');        // true/false
el.classList.replace('vecchia', 'nuova');
```

### Stili inline

```js
el.style.color = 'tomato';
el.style.backgroundColor = '#222';   // camelCase, non background-color
el.style.setProperty('--colore-principale', '#0a84ff'); // variabili CSS
el.style.removeProperty('color');

// Valori calcolati (inclusi quelli da CSS esterni)
const stile = getComputedStyle(el);
console.log(stile.fontSize);
```

**Consiglio:** preferisci cambiare le **classi** e lasciare gli stili al CSS. Usa `style` solo per valori dinamici (posizioni, dimensioni calcolate, variabili CSS).

### Attributi `data-*` con `dataset`

```html
<button data-id='42' data-azione-corrente='salva'>Salva</button>
```

```js
const btn = document.querySelector('button');
btn.dataset.id;               // '42' (sempre stringa)
btn.dataset.azioneCorrente;   // 'salva' (kebab-case → camelCase)
btn.dataset.stato = 'attivo'; // crea data-stato='attivo'
delete btn.dataset.stato;
```

### Dimensioni e posizione

```js
el.offsetWidth; el.offsetHeight;      // dimensioni con padding e bordo
el.clientWidth; el.clientHeight;      // senza bordo e scrollbar
el.scrollTop;   el.scrollHeight;      // scroll
el.getBoundingClientRect();           // posizione rispetto al viewport
el.scrollIntoView({ behavior: 'smooth' });
```

## 6. Creare, inserire, spostare e rimuovere nodi

### Creare

```js
const li = document.createElement('li');
li.textContent = 'Nuova voce';
li.classList.add('voce');

const testo = document.createTextNode('Solo testo');
const copia = li.cloneNode(true);   // true = clone profondo (con i figli)
```

### Inserire

```js
const ul = document.querySelector('ul');

ul.append(li, 'testo semplice');     // in fondo (accetta nodi e stringhe)
ul.prepend(li);                      // all'inizio
ul.before(altro);                    // prima dell'elemento stesso
ul.after(altro);                     // dopo l'elemento stesso
ul.insertBefore(li, ul.children[1]); // metodo classico
```

Con `insertAdjacentElement` e `insertAdjacentHTML` scegli la posizione:

- `'beforebegin'`: prima dell'elemento
- `'afterbegin'`: dentro, all'inizio
- `'beforeend'`: dentro, in fondo
- `'afterend'`: dopo l'elemento

### Sostituire

```js
vecchio.replaceWith(nuovo);
```

### Rimuovere

```js
el.remove();                 // moderno
parent.removeChild(el);      // classico
```

Se un nodo già presente nel DOM viene inserito altrove, **viene spostato**, non duplicato.

## 7. Gestione degli eventi

### `addEventListener`

```js
const btn = document.querySelector('#invia');

function onClick(event) {
  console.log('Cliccato!', event.target);
}

btn.addEventListener('click', onClick);
btn.removeEventListener('click', onClick);   // serve la stessa funzione

// Opzioni
btn.addEventListener('click', onClick, { once: true });     // si esegue una volta sola
btn.addEventListener('scroll', onScroll, { passive: true }); // migliora lo scroll
```

Evita `onclick="..."` nell'HTML e le proprietà `el.onclick = ...`: con `addEventListener` puoi registrare più handler per lo stesso evento.

### L'oggetto evento

```js
el.addEventListener('click', (e) => {
  e.target;          // elemento su cui è avvenuto l'evento
  e.currentTarget;   // elemento a cui è attaccato il listener
  e.type;            // 'click'
  e.preventDefault();    // blocca il comportamento predefinito (es. invio form, link)
  e.stopPropagation();   // ferma la propagazione
});
```

### Propagazione: capturing e bubbling

Un evento attraversa l'albero in tre fasi: **capturing** (dalla radice verso il bersaglio), **target**, **bubbling** (dal bersaglio verso la radice). Di default i listener sono in fase di bubbling; passando `{ capture: true }` li attivi in fase di capturing.

### Event delegation

Invece di aggiungere un listener a ogni elemento di una lista, ne metti **uno solo** sul genitore e sfrutti il bubbling. Funziona anche per gli elementi aggiunti in seguito.

```js
const lista = document.querySelector('#lista');

lista.addEventListener('click', (e) => {
  const voce = e.target.closest('li');
  if (!voce || !lista.contains(voce)) return;
  voce.classList.toggle('completata');
});
```

### Eventi più comuni

- **Mouse**: `click`, `dblclick`, `mousedown`, `mouseup`, `mouseenter`, `mouseleave`, `mousemove`, `contextmenu`
- **Tastiera**: `keydown`, `keyup` (usa `e.key`, ad esempio `'Enter'` o `'Escape'`)
- **Form**: `submit`, `input`, `change`, `focus`, `blur`, `reset`
- **Touch/Pointer**: `pointerdown`, `pointermove`, `pointerup`, `touchstart`
- **Finestra/documento**: `load`, `DOMContentLoaded`, `resize`, `scroll`, `visibilitychange`
- **Drag & drop**: `dragstart`, `dragover`, `drop`

### Eventi personalizzati

```js
const evento = new CustomEvent('carrello:aggiornato', {
  detail: { totale: 42 },
  bubbles: true
});

document.addEventListener('carrello:aggiornato', (e) => {
  console.log(e.detail.totale);
});

document.querySelector('#carrello').dispatchEvent(evento);
```

### Debounce e throttle

Per eventi frequenti (`input`, `scroll`, `resize`) limita le esecuzioni:

```js
function debounce(fn, ms = 300) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}

input.addEventListener('input', debounce((e) => {
  console.log('Cerca:', e.target.value);
}, 400));
```

## 8. Lavorare con i form

```html
<form id='contatto'>
  <input name='nome' required>
  <input name='email' type='email' required>
  <button>Invia</button>
</form>
```

```js
const form = document.querySelector('#contatto');

form.addEventListener('submit', (e) => {
  e.preventDefault();

  if (!form.checkValidity()) {
    form.reportValidity();
    return;
  }

  const dati = new FormData(form);
  const oggetto = Object.fromEntries(dati);   // { nome: '...', email: '...' }
  console.log(oggetto);
});
```

Altre proprietà utili: `input.value`, `checkbox.checked`, `select.value`, `select.selectedOptions`, `input.files` (per i file), `form.elements`, `form.reset()`, `input.setCustomValidity('messaggio')`.

## 9. Performance: come non rallentare la pagina

Ogni modifica al DOM può innescare **reflow** (ricalcolo del layout) e **repaint** (ridisegno). Le regole d'oro:

1. **Raggruppa le modifiche.** Costruisci i nodi fuori dal DOM e inseriscili una volta sola.
2. **Non alternare letture e scritture di layout** (ad esempio `offsetHeight` dopo ogni modifica di stile): causa reflow forzati.
3. **Usa le classi** invece di tanti `style.xxx` separati.
4. **Delega gli eventi** invece di migliaia di listener.
5. **Anima con CSS** (`transform`, `opacity`) o con `requestAnimationFrame`, non con `setInterval`.

### DocumentFragment

```js
const frammento = document.createDocumentFragment();

for (let i = 1; i <= 1000; i++) {
  const li = document.createElement('li');
  li.textContent = 'Voce ' + i;
  frammento.append(li);
}

document.querySelector('ul').append(frammento);   // un solo inserimento
```

### `requestAnimationFrame`

```js
function anima() {
  el.style.transform = 'translateX(' + posizione + 'px)';
  posizione += 2;
  if (posizione < 300) requestAnimationFrame(anima);
}
requestAnimationFrame(anima);
```

## 10. Observer API

Per reagire ai cambiamenti senza polling:

### MutationObserver: osserva modifiche al DOM

```js
const osservatore = new MutationObserver((mutazioni) => {
  mutazioni.forEach((m) => console.log(m.type, m.addedNodes, m.removedNodes));
});

osservatore.observe(document.querySelector('#contenitore'), {
  childList: true,    // aggiunta/rimozione di figli
  attributes: true,   // cambi di attributi
  subtree: true       // anche i discendenti
});

// osservatore.disconnect();
```

### IntersectionObserver: elementi che entrano nel viewport

Ideale per lazy loading e animazioni allo scroll.

```js
const io = new IntersectionObserver((voci) => {
  voci.forEach((voce) => {
    if (voce.isIntersecting) {
      voce.target.classList.add('visibile');
      io.unobserve(voce.target);
    }
  });
}, { threshold: 0.2 });

document.querySelectorAll('.anima').forEach((el) => io.observe(el));
```

### ResizeObserver: cambi di dimensione di un elemento

```js
const ro = new ResizeObserver((voci) => {
  for (const voce of voci) console.log(voce.contentRect.width);
});
ro.observe(document.querySelector('.box'));
```

## 11. Template e cenni sui Web Components

L'elemento `<template>` contiene HTML inerte che puoi clonare:

```html
<template id='tpl-card'>
  <article class='card'>
    <h3></h3>
    <p></p>
  </article>
</template>
```

```js
const tpl = document.querySelector('#tpl-card');

function creaCard(titolo, testo) {
  const clone = tpl.content.cloneNode(true);
  clone.querySelector('h3').textContent = titolo;
  clone.querySelector('p').textContent = testo;
  return clone;
}

document.body.append(creaCard('Titolo', 'Descrizione'));
```

I **Web Components** (Custom Elements + Shadow DOM) permettono di creare tag personalizzati con markup e stili incapsulati:

```js
class SaluteBox extends HTMLElement {
  connectedCallback() {
    const shadow = this.attachShadow({ mode: 'open' });
    shadow.innerHTML = '<p>Ciao, ' + (this.getAttribute('nome') ?? 'mondo') + '!</p>';
  }
}
customElements.define('salute-box', SaluteBox);
```

Uso: `<salute-box nome='Marco'></salute-box>`. Nota: in questo esempio il nome viene da un attributo; se proviene da input non fidato, usa `textContent` come spiegato sotto.

## 12. Sicurezza: evitare XSS

L'errore più grave è inserire dati dell'utente con `innerHTML`:

```js
// PERICOLOSO: se commento contiene <img src=x onerror=...> viene eseguito
div.innerHTML = commento;

// SICURO: il testo non viene mai interpretato come HTML
div.textContent = commento;
```

Regole pratiche:

- Per i dati dell'utente usa sempre `textContent` o `createElement` + `append`.
- Se devi proprio inserire HTML proveniente da fonti esterne, sanifica con una libreria dedicata (ad esempio DOMPurify) o con l'API `Sanitizer` dove supportata.
- Non costruire URL o attributi `href` con valori non validati (blocca gli schemi `javascript:`).
- Una **Content Security Policy** (CSP) ben configurata è una difesa aggiuntiva molto efficace.

## 13. Esempio pratico: To-do list

HTML:

```html
<form id='form-todo'>
  <input id='nuovo' placeholder='Cosa devi fare?' required>
  <button>Aggiungi</button>
</form>
<ul id='lista'></ul>
```

JavaScript:

```js
const form = document.querySelector('#form-todo');
const input = document.querySelector('#nuovo');
const lista = document.querySelector('#lista');

function creaVoce(testo) {
  const li = document.createElement('li');

  const span = document.createElement('span');
  span.textContent = testo;

  const elimina = document.createElement('button');
  elimina.textContent = 'Elimina';
  elimina.dataset.azione = 'elimina';

  li.append(span, ' ', elimina);
  return li;
}

form.addEventListener('submit', (e) => {
  e.preventDefault();
  const testo = input.value.trim();
  if (!testo) return;
  lista.append(creaVoce(testo));
  form.reset();
  input.focus();
});

// Event delegation: un solo listener per tutta la lista
lista.addEventListener('click', (e) => {
  const li = e.target.closest('li');
  if (!li) return;

  if (e.target.dataset.azione === 'elimina') {
    li.remove();
  } else {
    li.classList.toggle('completata');
  }
});
```

CSS minimo:

```css
.completata span { text-decoration: line-through; opacity: 0.6; }
```

**Esercizio:** aggiungi il salvataggio con `localStorage` (`JSON.stringify` / `JSON.parse`) e il ripristino della lista al caricamento della pagina.

## 14. Errori comuni

- **Script eseguito prima che il DOM esista**: ottieni `null`. Soluzione: `defer` o `DOMContentLoaded`.
- **Usare `getElementsBy...` e modificare durante un ciclo**: la collezione live cambia sotto i piedi. Usa `querySelectorAll` o `Array.from`.
- **Dimenticare `preventDefault()`** nel submit di un form: la pagina si ricarica.
- **Rimuovere un listener con una funzione diversa**: le funzioni anonime non si possono rimuovere. Salva un riferimento alla funzione.
- **Memory leak**: listener e riferimenti a nodi rimossi che restano in memoria. Rimuovi i listener o usa `AbortController`:

```js
const controller = new AbortController();

window.addEventListener('resize', onResize, { signal: controller.signal });
window.addEventListener('scroll', onScroll, { signal: controller.signal });

controller.abort();   // rimuove entrambi i listener in un colpo solo
```

- **Confondere `this` nelle callback**: nelle arrow function `this` non è l'elemento; usa `e.currentTarget`.
- **Usare `innerHTML +=` in un ciclo**: ricrea tutto il contenuto a ogni giro, perdendo anche i listener dei figli.

## 15. Cheat sheet

| Obiettivo | Codice |
|---|---|
| Selezionare uno | `document.querySelector('.x')` |
| Selezionare tutti | `document.querySelectorAll('.x')` |
| Creare | `document.createElement('div')` |
| Testo | `el.textContent = '...'` |
| Aggiungere in fondo | `parent.append(el)` |
| Aggiungere all'inizio | `parent.prepend(el)` |
| Rimuovere | `el.remove()` |
| Sostituire | `el.replaceWith(nuovo)` |
| Clonare | `el.cloneNode(true)` |
| Classi | `el.classList.add / remove / toggle` |
| Attributi | `getAttribute / setAttribute / removeAttribute` |
| Dati custom | `el.dataset.nome` |
| Evento | `el.addEventListener('click', fn)` |
| Delegazione | `e.target.closest('selettore')` |
| Form | `new FormData(form)` |
| Svuotare | `el.replaceChildren()` |

## 16. Percorso di studio e risorse

Ordine consigliato per consolidare le competenze:

1. Selezione, navigazione e modifica di contenuti e classi.
2. Eventi e delegazione, con piccoli progetti (to-do list, tab, accordion, modale).
3. Form e validazione.
4. Performance e Observer API (lazy loading, scroll animations).
5. Template e Web Components.
6. Sicurezza e accessibilità (attributi `aria-*`, gestione del focus).

Risorse di approfondimento affidabili:

- **MDN Web Docs** (sezione "Document Object Model"): la documentazione di riferimento, anche in italiano.
- **javascript.info** (parte "Document" e "Events"): spiegazioni dettagliate con esercizi.
- **web.dev**: articoli su performance e buone pratiche.
- **Can I use**: per verificare il supporto dei browser a ogni API.

Idee di progetti per esercitarti: accordion e tab accessibili, lightbox per galleria immagini, filtro di ricerca live su una lista, carosello, validazione form in tempo reale, drag & drop per riordinare elementi, tema chiaro/scuro con salvataggio della preferenza.
