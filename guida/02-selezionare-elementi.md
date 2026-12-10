# 2. Selezionare elementi

<sub>[Indice](README.md) · [← 1. Cos'è il DOM](01-cose-il-dom.md) · [3. Navigare nel DOM →](03-navigare-nel-dom.md)</sub>

## Metodi moderni (consigliati)

```js
// Primo elemento che corrisponde al selettore CSS (oppure null)
const titolo = document.querySelector('#titolo');

// Tutti gli elementi che corrispondono (NodeList statica)
const paragrafi = document.querySelectorAll('p.testo');

// Si può cercare anche dentro un elemento
const link = document.querySelector('nav').querySelectorAll('a');
```

## Metodi classici

```js
document.getElementById('titolo');          // un elemento
document.getElementsByClassName('testo');   // HTMLCollection live
document.getElementsByTagName('p');         // HTMLCollection live
document.getElementsByName('email');        // per attributo name
```

## NodeList vs HTMLCollection

| | NodeList (`querySelectorAll`) | HTMLCollection (`getElementsBy...`) |
|---|---|---|
| Aggiornamento | statica (snapshot) | **live** (si aggiorna da sola) |
| `forEach` | sì | no |
| Conversione in array | `Array.from(x)` oppure `[...x]` | `Array.from(x)` oppure `[...x]` |

## Controllare se un elemento corrisponde

```js
el.matches('.attivo');        // true/false
el.closest('.card');          // antenato più vicino che corrisponde (o null)
el.contains(altroElemento);   // true se altroElemento è discendente
```

**Buona pratica:** controlla sempre che il risultato non sia `null` prima di usarlo, oppure usa l'optional chaining: `document.querySelector('#x')?.classList.add('ok')`.

---

<sub>[Indice](README.md) · [← 1. Cos'è il DOM](01-cose-il-dom.md) · [3. Navigare nel DOM →](03-navigare-nel-dom.md)</sub>
