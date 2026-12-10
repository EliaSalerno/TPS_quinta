# 10. Observer API

<sub>[Indice](README.md) · [← 9. Performance: come non rallentare la pagina](09-performance-come-non-rallentare-la-pagina.md) · [11. Template e cenni sui Web Components →](11-template-e-cenni-sui-web-components.md)</sub>

Per reagire ai cambiamenti senza polling:

## MutationObserver: osserva modifiche al DOM

```js
const osservatore = new MutationObserver((mutazioni) => {
  mutazioni.forEach((m) => console.log(m.type, m.addedNodes, m.removedNodes));
});

osservatore.observe(document.querySelector('#contenitore'), {
  childList: true,    // aggiunta/rimozione di figli
  attributes: true,   // cambi di attributi
  subtree: true       // anche i discendenti
});

// osservatore.disconnect();
```

## IntersectionObserver: elementi che entrano nel viewport

Ideale per lazy loading e animazioni allo scroll.

```js
const io = new IntersectionObserver((voci) => {
  voci.forEach((voce) => {
    if (voce.isIntersecting) {
      voce.target.classList.add('visibile');
      io.unobserve(voce.target);
    }
  });
}, { threshold: 0.2 });

document.querySelectorAll('.anima').forEach((el) => io.observe(el));
```

## ResizeObserver: cambi di dimensione di un elemento

```js
const ro = new ResizeObserver((voci) => {
  for (const voce of voci) console.log(voce.contentRect.width);
});
ro.observe(document.querySelector('.box'));
```

---

<sub>[Indice](README.md) · [← 9. Performance: come non rallentare la pagina](09-performance-come-non-rallentare-la-pagina.md) · [11. Template e cenni sui Web Components →](11-template-e-cenni-sui-web-components.md)</sub>
