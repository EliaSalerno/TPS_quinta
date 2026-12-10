# 14. Errori comuni

<sub>[Indice](README.md) · [← 13. Esempio pratico: To-do list](13-esempio-pratico-to-do-list.md) · [15. Cheat sheet →](15-cheat-sheet.md)</sub>

- **Script eseguito prima che il DOM esista**: ottieni `null`. Soluzione: `defer` o `DOMContentLoaded`.
- **Usare `getElementsBy...` e modificare durante un ciclo**: la collezione live cambia sotto i piedi. Usa `querySelectorAll` o `Array.from`.
- **Dimenticare `preventDefault()`** nel submit di un form: la pagina si ricarica.
- **Rimuovere un listener con una funzione diversa**: le funzioni anonime non si possono rimuovere. Salva un riferimento alla funzione.
- **Memory leak**: listener e riferimenti a nodi rimossi che restano in memoria. Rimuovi i listener o usa `AbortController`:

```js
const controller = new AbortController();

window.addEventListener('resize', onResize, { signal: controller.signal });
window.addEventListener('scroll', onScroll, { signal: controller.signal });

controller.abort();   // rimuove entrambi i listener in un colpo solo
```

- **Confondere `this` nelle callback**: nelle arrow function `this` non è l'elemento; usa `e.currentTarget`.
- **Usare `innerHTML +=` in un ciclo**: ricrea tutto il contenuto a ogni giro, perdendo anche i listener dei figli.

---

<sub>[Indice](README.md) · [← 13. Esempio pratico: To-do list](13-esempio-pratico-to-do-list.md) · [15. Cheat sheet →](15-cheat-sheet.md)</sub>
