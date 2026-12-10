# 1. Cos'è il DOM

<sub>[Indice](README.md) · [2. Selezionare elementi →](02-selezionare-elementi.md)</sub>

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

---

<sub>[Indice](README.md) · [2. Selezionare elementi →](02-selezionare-elementi.md)</sub>
