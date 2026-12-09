/*
  Navigazione tra le card, indice cliccabile, pulsanti Indietro/Avanti,
  copia del codice e gestione dei link interni (#id).
  Nessuna card mostrata all'ingresso: si apre solo quando l'utente seleziona una sezione.
*/
(function () {
  "use strict";

  const cards = Array.from(document.querySelectorAll(".cards .card"));
  const chips = Array.from(document.querySelectorAll(".index-chip"));
  const prevBtn = document.getElementById("prev-card");
  const nextBtn = document.getElementById("next-card");
  const progressCaption = document.getElementById("card-progress-caption");
  const progressBar = document.getElementById("card-progress-bar");
  const cardControls = document.querySelector(".card-controls");

  if (cards.length === 0) {
    return;
  }

  let currentIndex = -1;

  function indexFromId(id) {
    return cards.findIndex(function (card) { return card.id === id; });
  }

  function showNone(options) {
    currentIndex = -1;
    const opts = options || {};

    cards.forEach(function (card) {
      card.hidden = true;
    });

    chips.forEach(function (chip) {
      chip.classList.remove("is-active");
      chip.setAttribute("aria-current", "false");
    });

    if (progressCaption) {
      progressCaption.textContent = "Scegli una sezione";
    }
    if (progressBar) {
      progressBar.style.width = "0%";
    }
    if (prevBtn) { prevBtn.disabled = true; }
    if (nextBtn) { nextBtn.disabled = true; }
    if (cardControls) { cardControls.hidden = true; }

    if (opts.updateHash) {
      try {
        history.replaceState(null, "", location.pathname + location.search);
      } catch (e) {
        // ignore
      }
    }
  }

  function showCard(index, options) {
    if (index < 0 || index >= cards.length) {
      return;
    }

    currentIndex = index;
    const opts = options || {};

    cards.forEach(function (card, n) {
      card.hidden = n !== index;
    });

    chips.forEach(function (chip) {
      const active = chip.dataset.target === cards[index].id;
      chip.classList.toggle("is-active", active);
      chip.setAttribute("aria-current", active ? "true" : "false");
    });

    if (progressCaption) {
      progressCaption.textContent = "Card " + (index + 1) + " di " + cards.length;
    }
    if (progressBar) {
      progressBar.style.width = Math.round(((index + 1) / cards.length) * 100) + "%";
    }

    if (prevBtn) { prevBtn.disabled = index === 0; }
    if (nextBtn) { nextBtn.disabled = index === cards.length - 1; }
    if (cardControls) { cardControls.hidden = false; }

    if (opts.updateHash) {
      try {
        history.replaceState(null, "", "#" + cards[index].id);
      } catch (e) {
        location.hash = cards[index].id;
      }
    }

    if (opts.focus) {
      cards[index].focus({ preventScroll: true });
      cards[index].scrollIntoView({ block: "start", behavior: "smooth" });
    }
  }

  function showById(id, options) {
    const index = indexFromId(id);
    if (index !== -1) {
      showCard(index, options);
    }
  }

  window.CardNav = {
    show: function (id) {
      showById(id, { focus: true, updateHash: true });
    }
  };

  // Chip dell'indice, link di testata, footer e pulsanti con data-target
  document.addEventListener("click", function (event) {
    const target = event.target.closest("[data-target]");
    if (!target) {
      return;
    }
    const id = target.dataset.target;
    if (indexFromId(id) === -1) {
      return;
    }
    event.preventDefault();
    showById(id, { focus: true, updateHash: true });
  });

  if (prevBtn) {
    prevBtn.addEventListener("click", function () {
      if (currentIndex > 0) {
        showCard(currentIndex - 1, { focus: true, updateHash: true });
      }
    });
  }

  if (nextBtn) {
    nextBtn.addEventListener("click", function () {
      if (currentIndex >= 0 && currentIndex < cards.length - 1) {
        showCard(currentIndex + 1, { focus: true, updateHash: true });
      }
    });
  }

  // Copia del codice
  document.addEventListener("click", function (event) {
    const button = event.target.closest(".copy-btn");
    if (!button) {
      return;
    }
    const block = button.closest(".code-block");
    const code = block ? block.querySelector("code") : null;
    if (!code) {
      return;
    }
    copyText(code.textContent, button);
  });

  function copyText(text, button) {
    const original = "Copia";

    function done(ok) {
      button.textContent = ok ? "Copiato!" : "Errore copia";
      button.classList.toggle("is-done", ok);
      window.setTimeout(function () {
        button.textContent = original;
        button.classList.remove("is-done");
      }, 1500);
    }

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        done(true);
      }).catch(function () {
        fallbackCopy(text, done);
      });
    } else {
      fallbackCopy(text, done);
    }
  }

  function fallbackCopy(text, done) {
    try {
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.setAttribute("readonly", "");
      textarea.style.position = "fixed";
      textarea.style.top = "-1000px";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      const ok = document.execCommand("copy");
      document.body.removeChild(textarea);
      done(ok);
    } catch (e) {
      done(false);
    }
  }

  // Cambio hash (link diretti, avanti/indietro del browser)
  window.addEventListener("hashchange", function () {
    const id = location.hash ? location.hash.slice(1) : "";
    if (id) {
      showById(id, { focus: false, updateHash: false });
    } else {
      showNone({ updateHash: false });
    }
  });

  // Stato iniziale: da hash (#id) oppure nessuna card visibile
  const initialId = location.hash ? location.hash.slice(1) : "";
  if (initialId && indexFromId(initialId) !== -1) {
    showCard(indexFromId(initialId), {});
  } else {
    showNone({});
  }
})();
