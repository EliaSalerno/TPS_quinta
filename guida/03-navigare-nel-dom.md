# 3. Navigare nel DOM

<sub>[Indice](README.md) · [← 2. Selezionare elementi](02-selezionare-elementi.md) · [4. Leggere e modificare contenuto →](04-leggere-e-modificare-contenuto.md)</sub>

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

---

<sub>[Indice](README.md) · [← 2. Selezionare elementi](02-selezionare-elementi.md) · [4. Leggere e modificare contenuto →](04-leggere-e-modificare-contenuto.md)</sub>
