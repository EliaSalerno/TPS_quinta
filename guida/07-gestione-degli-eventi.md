# 7. Gestione degli eventi

<sub>[Indice](README.md) · [← 6. Creare, inserire, spostare e rimuovere nodi](06-creare-inserire-spostare-e-rimuovere-nodi.md) · [8. Lavorare con i form →](08-lavorare-con-i-form.md)</sub>

## `addEventListener`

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

## L'oggetto evento

```js
el.addEventListener('click', (e) => {
  e.target;          // elemento su cui è avvenuto l'evento
  e.currentTarget;   // elemento a cui è attaccato il listener
  e.type;            // 'click'
  e.preventDefault();    // blocca il comportamento predefinito (es. invio form, link)
  e.stopPropagation();   // ferma la propagazione
});
```

## Propagazione: capturing e bubbling

Un evento attraversa l'albero in tre fasi: **capturing** (dalla radice verso il bersaglio), **target**, **bubbling** (dal bersaglio verso la radice). Di default i listener sono in fase di bubbling; passando `{ capture: true }` li attivi in fase di capturing.

## Event delegation

Invece di aggiungere un listener a ogni elemento di una lista, ne metti **uno solo** sul genitore e sfrutti il bubbling. Funziona anche per gli elementi aggiunti in seguito.

```js
const lista = document.querySelector('#lista');

lista.addEventListener('click', (e) => {
  const voce = e.target.closest('li');
  if (!voce || !lista.contains(voce)) return;
  voce.classList.toggle('completata');
});
```

## Eventi più comuni

- **Mouse**: `click`, `dblclick`, `mousedown`, `mouseup`, `mouseenter`, `mouseleave`, `mousemove`, `contextmenu`
- **Tastiera**: `keydown`, `keyup` (usa `e.key`, ad esempio `'Enter'` o `'Escape'`)
- **Form**: `submit`, `input`, `change`, `focus`, `blur`, `reset`
- **Touch/Pointer**: `pointerdown`, `pointermove`, `pointerup`, `touchstart`
- **Finestra/documento**: `load`, `DOMContentLoaded`, `resize`, `scroll`, `visibilitychange`
- **Drag & drop**: `dragstart`, `dragover`, `drop`

## Eventi personalizzati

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

## Debounce e throttle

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

---

<sub>[Indice](README.md) · [← 6. Creare, inserire, spostare e rimuovere nodi](06-creare-inserire-spostare-e-rimuovere-nodi.md) · [8. Lavorare con i form →](08-lavorare-con-i-form.md)</sub>
