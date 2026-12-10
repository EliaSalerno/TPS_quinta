# 11. Template e cenni sui Web Components

<sub>[Indice](README.md) · [← 10. Observer API](10-observer-api.md) · [12. Sicurezza: evitare XSS →](12-sicurezza-evitare-xss.md)</sub>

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

---

<sub>[Indice](README.md) · [← 10. Observer API](10-observer-api.md) · [12. Sicurezza: evitare XSS →](12-sicurezza-evitare-xss.md)</sub>
