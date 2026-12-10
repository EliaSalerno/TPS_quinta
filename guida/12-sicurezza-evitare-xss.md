# 12. Sicurezza: evitare XSS

<sub>[Indice](README.md) · [← 11. Template e cenni sui Web Components](11-template-e-cenni-sui-web-components.md) · [13. Esempio pratico: To-do list →](13-esempio-pratico-to-do-list.md)</sub>

L'errore più grave è inserire dati dell'utente con `innerHTML`:

```js
// PERICOLOSO: se commento contiene <img src=x onerror=...> viene eseguito
div.innerHTML = commento;

// SICURO: il testo non viene mai interpretato come HTML
div.textContent = commento;
```

Regole pratiche:

- Per i dati dell'utente usa sempre `textContent` o `createElement` + `append`.
- Se devi proprio inserire HTML proveniente da fonti esterne, sanifica con una libreria dedicata (ad esempio DOMPurify) o con l'API `Sanitizer` dove supportata.
- Non costruire URL o attributi `href` con valori non validati (blocca gli schemi `javascript:`).
- Una **Content Security Policy** (CSP) ben configurata è una difesa aggiuntiva molto efficace.

---

<sub>[Indice](README.md) · [← 11. Template e cenni sui Web Components](11-template-e-cenni-sui-web-components.md) · [13. Esempio pratico: To-do list →](13-esempio-pratico-to-do-list.md)</sub>
