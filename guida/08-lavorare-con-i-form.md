# 8. Lavorare con i form

<sub>[Indice](README.md) · [← 7. Gestione degli eventi](07-gestione-degli-eventi.md) · [9. Performance: come non rallentare la pagina →](09-performance-come-non-rallentare-la-pagina.md)</sub>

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

---

<sub>[Indice](README.md) · [← 7. Gestione degli eventi](07-gestione-degli-eventi.md) · [9. Performance: come non rallentare la pagina →](09-performance-come-non-rallentare-la-pagina.md)</sub>
