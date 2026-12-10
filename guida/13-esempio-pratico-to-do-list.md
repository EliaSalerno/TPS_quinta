# 13. Esempio pratico: To-do list

<sub>[Indice](README.md) · [← 12. Sicurezza: evitare XSS](12-sicurezza-evitare-xss.md) · [14. Errori comuni →](14-errori-comuni.md)</sub>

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

---

<sub>[Indice](README.md) · [← 12. Sicurezza: evitare XSS](12-sicurezza-evitare-xss.md) · [14. Errori comuni →](14-errori-comuni.md)</sub>
