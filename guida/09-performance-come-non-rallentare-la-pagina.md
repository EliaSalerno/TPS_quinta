# 9. Performance: come non rallentare la pagina

<sub>[Indice](README.md) · [← 8. Lavorare con i form](08-lavorare-con-i-form.md) · [10. Observer API →](10-observer-api.md)</sub>

Ogni modifica al DOM può innescare **reflow** (ricalcolo del layout) e **repaint** (ridisegno). Le regole d'oro:

1. **Raggruppa le modifiche.** Costruisci i nodi fuori dal DOM e inseriscili una volta sola.
2. **Non alternare letture e scritture di layout** (ad esempio `offsetHeight` dopo ogni modifica di stile): causa reflow forzati.
3. **Usa le classi** invece di tanti `style.xxx` separati.
4. **Delega gli eventi** invece di migliaia di listener.
5. **Anima con CSS** (`transform`, `opacity`) o con `requestAnimationFrame`, non con `setInterval`.

## DocumentFragment

```js
const frammento = document.createDocumentFragment();

for (let i = 1; i <= 1000; i++) {
  const li = document.createElement('li');
  li.textContent = 'Voce ' + i;
  frammento.append(li);
}

document.querySelector('ul').append(frammento);   // un solo inserimento
```

## `requestAnimationFrame`

```js
function anima() {
  el.style.transform = 'translateX(' + posizione + 'px)';
  posizione += 2;
  if (posizione < 300) requestAnimationFrame(anima);
}
requestAnimationFrame(anima);
```

---

<sub>[Indice](README.md) · [← 8. Lavorare con i form](08-lavorare-con-i-form.md) · [10. Observer API →](10-observer-api.md)</sub>
