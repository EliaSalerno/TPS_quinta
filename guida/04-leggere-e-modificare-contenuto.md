# 4. Leggere e modificare contenuto

<sub>[Indice](README.md) · [← 3. Navigare nel DOM](03-navigare-nel-dom.md) · [5. Attributi, classi, stili e dataset →](05-attributi-classi-stili-e-dataset.md)</sub>

## `textContent`, `innerText`, `innerHTML`

```js
const p = document.querySelector('p');

p.textContent = 'Nuovo testo';     // solo testo, sicuro, veloce
p.innerText = 'Nuovo testo';       // tiene conto di CSS/visibilità, più lento
p.innerHTML = '<b>Grassetto</b>';  // interpreta HTML (attenzione alla sicurezza!)
```

- **`textContent`**: restituisce tutto il testo, anche quello nascosto. È la scelta predefinita.
- **`innerText`**: rispetta ciò che l'utente vede (ignora elementi `display: none`) e forza un reflow.
- **`innerHTML`**: utile per inserire markup, ma **mai** con input dell'utente non sanitizzato (vedi sezione Sicurezza).

## Altri metodi utili

```js
el.outerHTML;                          // HTML dell'elemento incluso il tag stesso
el.insertAdjacentHTML('beforeend', '<li>Nuovo</li>');  // inserisce HTML senza ricreare i figli
el.replaceChildren();                  // svuota l'elemento
el.replaceChildren(nodoA, nodoB);      // sostituisce tutti i figli
```

---

<sub>[Indice](README.md) · [← 3. Navigare nel DOM](03-navigare-nel-dom.md) · [5. Attributi, classi, stili e dataset →](05-attributi-classi-stili-e-dataset.md)</sub>
