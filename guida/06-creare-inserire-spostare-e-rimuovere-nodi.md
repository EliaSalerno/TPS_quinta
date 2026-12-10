# 6. Creare, inserire, spostare e rimuovere nodi

<sub>[Indice](README.md) · [← 5. Attributi, classi, stili e dataset](05-attributi-classi-stili-e-dataset.md) · [7. Gestione degli eventi →](07-gestione-degli-eventi.md)</sub>

## Creare

```js
const li = document.createElement('li');
li.textContent = 'Nuova voce';
li.classList.add('voce');

const testo = document.createTextNode('Solo testo');
const copia = li.cloneNode(true);   // true = clone profondo (con i figli)
```

## Inserire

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

## Sostituire

```js
vecchio.replaceWith(nuovo);
```

## Rimuovere

```js
el.remove();                 // moderno
parent.removeChild(el);      // classico
```

Se un nodo già presente nel DOM viene inserito altrove, **viene spostato**, non duplicato.

---

<sub>[Indice](README.md) · [← 5. Attributi, classi, stili e dataset](05-attributi-classi-stili-e-dataset.md) · [7. Gestione degli eventi →](07-gestione-degli-eventi.md)</sub>
