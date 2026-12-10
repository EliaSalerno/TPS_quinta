# 5. Attributi, classi, stili e dataset

<sub>[Indice](README.md) · [← 4. Leggere e modificare contenuto](04-leggere-e-modificare-contenuto.md) · [6. Creare, inserire, spostare e rimuovere nodi →](06-creare-inserire-spostare-e-rimuovere-nodi.md)</sub>

## Attributi

```js
const img = document.querySelector('img');

img.getAttribute('src');
img.setAttribute('alt', 'Descrizione');
img.hasAttribute('hidden');
img.removeAttribute('title');
img.toggleAttribute('hidden');   // aggiunge/toglie un attributo booleano
```

Molti attributi sono anche **proprietà** dell'oggetto: `img.src`, `a.href`, `input.value`, `input.checked`, `el.id`, `el.className`. Attenzione: attributo e proprietà possono differire. Esempio: `input.getAttribute('value')` è il valore iniziale scritto nell'HTML, mentre `input.value` è il valore corrente.

## Classi con `classList`

```js
el.classList.add('attivo', 'evidenziato');
el.classList.remove('nascosto');
el.classList.toggle('aperto');          // aggiunge o toglie
el.classList.toggle('aperto', true);    // forza lo stato
el.classList.contains('attivo');        // true/false
el.classList.replace('vecchia', 'nuova');
```

## Stili inline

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

## Attributi `data-*` con `dataset`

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

## Dimensioni e posizione

```js
el.offsetWidth; el.offsetHeight;      // dimensioni con padding e bordo
el.clientWidth; el.clientHeight;      // senza bordo e scrollbar
el.scrollTop;   el.scrollHeight;      // scroll
el.getBoundingClientRect();           // posizione rispetto al viewport
el.scrollIntoView({ behavior: 'smooth' });
```

---

<sub>[Indice](README.md) · [← 4. Leggere e modificare contenuto](04-leggere-e-modificare-contenuto.md) · [6. Creare, inserire, spostare e rimuovere nodi →](06-creare-inserire-spostare-e-rimuovere-nodi.md)</sub>
