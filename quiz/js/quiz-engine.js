/*
  Motore quiz unico per la sezione Quiz di TPS / LAB.
  - Carica la batteria domande definita in window.QUESTION_BANK (questionBank).
  - Estrae 10 domande casuali: 2 per ciascuno dei 5 argomenti.
  - Mescola le opzioni e conserva la risposta corretta.
  - Usa localStorage per evitare ripetizioni ravvicinate.
  - Interfaccia allineata al template "dial learning dashboard" (pixel quiz).
*/
(function () {
  "use strict";

  const CONFIG = window.QUIZ_CONFIG || {};
  const BANK = typeof questionBank !== "undefined" && Array.isArray(questionBank) ? questionBank : [];

  const PER_TOPIC = 2;
  const TOTAL_QUESTIONS = 10;
  const KEYS = ["A", "B", "C", "D"];
  const SEEN_KEY = "tpslabQuizSeen:" + (CONFIG.id || "default");

  const TOPIC_LABELS = Object.assign({
    dom: "DOM",
    eventi: "Eventi",
    value: "Value e textContent",
    conversione: "Conversioni",
    debug: "Debug",
    selettori: "Selettori e data-*",
    stato: "Stato della calcolatrice",
    logica: "Logica e operazioni",
    stringhe: "Stringhe e numeri"
  }, CONFIG.topicLabels || {});

  const cardBase = "group text-left flex flex-col justify-between h-full rounded-none bg-dark-surface-container-low border-2 border-dark-outline-variant p-gutter-lg hover:bg-dark-surface-container hover:border-dark-primary-container focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-dark-primary pixel-shadow pixel-btn transition-colors duration-state-change";
  const cardCorrect = "text-left flex flex-col justify-between h-full rounded-none bg-dark-secondary-container border-2 border-dark-primary-container p-gutter-lg pixel-shadow-mint";
  const cardWrong = "text-left flex flex-col justify-between h-full rounded-none bg-dark-surface-container border-2 border-dark-error p-gutter-lg pixel-shadow";
  const cardMuted = "text-left flex flex-col justify-between h-full rounded-none bg-dark-surface-container-low border-2 border-dark-outline-variant p-gutter-lg opacity-50";

  const els = {
    title: document.getElementById("quiz-title"),
    subtitle: document.getElementById("quiz-subtitle"),
    qBadge: document.getElementById("quiz-q-badge"),
    topicTag: document.getElementById("quiz-topic-tag"),
    question: document.getElementById("quiz-question"),
    code: document.getElementById("quiz-code"),
    codeText: document.getElementById("quiz-code-text"),
    progress: document.getElementById("prog-bar"),
    answers: document.getElementById("answers-grid"),
    feedback: document.getElementById("feedback-bar"),
    feedbackStatus: document.getElementById("feedback-status"),
    feedbackExplain: document.getElementById("feedback-explain"),
    next: document.getElementById("btn-next"),
    nextLabel: document.getElementById("btn-next-label"),
    hudScore: document.getElementById("hud-score"),
    hudCorrect: document.getElementById("hud-correct"),
    hudStreak: document.getElementById("hud-streak"),
    hudMap: document.getElementById("hud-map"),
    stage: document.getElementById("quiz-stage"),
    summary: document.getElementById("quiz-summary"),
    summaryBadge: document.getElementById("summary-badge"),
    summaryScore: document.getElementById("summary-score"),
    summaryPercent: document.getElementById("summary-percent"),
    summaryMessage: document.getElementById("summary-message"),
    summaryTopics: document.getElementById("summary-topics"),
    restart: document.getElementById("btn-restart"),
    restartSummary: document.getElementById("btn-restart-summary"),
    errorBox: document.getElementById("quiz-error")
  };

  if (!els.stage || !els.summary || !els.answers) {
    return;
  }

  if (document.title && CONFIG.title) {
    document.title = CONFIG.title + " — TPS / LAB";
  }
  if (els.title && CONFIG.title) els.title.textContent = CONFIG.title;
  if (els.subtitle && CONFIG.subtitle) els.subtitle.textContent = CONFIG.subtitle;

  const state = {
    questions: [],
    current: 0,
    score: 0,
    correctCount: 0,
    streak: 0,
    wrongTopics: {},
    results: [],
    answered: false
  };

  // --- Anti-ripetizione (localStorage, con fallback silenzioso) ---

  function loadSeen() {
    try {
      const raw = localStorage.getItem(SEEN_KEY);
      const data = raw ? JSON.parse(raw) : [];
      return Array.isArray(data) ? data : [];
    } catch (error) {
      return [];
    }
  }

  function saveSeen(ids) {
    try {
      const merged = Array.from(new Set(loadSeen().concat(ids)));
      localStorage.setItem(SEEN_KEY, JSON.stringify(merged));
    } catch (error) {
      // localStorage non disponibile: il quiz funziona comunque.
    }
  }

  function removeSeenOfTopic(topicQuestions) {
    const ids = topicQuestions.map(function (item) { return item.id; });
    try {
      const remaining = loadSeen().filter(function (id) { return ids.indexOf(id) === -1; });
      localStorage.setItem(SEEN_KEY, JSON.stringify(remaining));
    } catch (error) {
      // ignore
    }
  }

  // --- Mescolamento e preparazione ---

  function shuffle(array) {
    const copy = array.slice();
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const tmp = copy[i];
      copy[i] = copy[j];
      copy[j] = tmp;
    }
    return copy;
  }

  function prepare(question) {
    const options = question.options.map(function (text, index) {
      return { text: text, correct: index === question.answer };
    });
    return Object.assign({}, question, { options: shuffle(options) });
  }

  function pickQuestions() {
    const seen = loadSeen();
    const topics = Array.from(new Set(BANK.map(function (item) { return item.topic; })));
    let picked = [];

    topics.forEach(function (topic) {
      const all = BANK.filter(function (item) { return item.topic === topic; });
      let fresh = all.filter(function (item) { return seen.indexOf(item.id) === -1; });

      if (fresh.length < PER_TOPIC) {
        removeSeenOfTopic(all);
        fresh = all;
      }

      picked = picked.concat(shuffle(fresh).slice(0, PER_TOPIC));
    });

    saveSeen(picked.map(function (item) { return item.id; }));
    return shuffle(picked).map(prepare);
  }

  // --- Interfaccia ---

  function pad2(value) {
    return String(value).padStart(2, "0");
  }

  function buildProgress(total) {
    els.progress.innerHTML = "";
    for (let i = 0; i < total; i++) {
      const segment = document.createElement("span");
      segment.id = "prog-" + i;
      segment.className = "h-2.5 flex-1 bg-dark-surface-container border border-dark-outline-variant";
      els.progress.appendChild(segment);
    }
  }

  function buildMap(total) {
    els.hudMap.innerHTML = "";
    for (let i = 0; i < total; i++) {
      const cell = document.createElement("div");
      cell.id = "map-" + i;
      cell.className = "h-9 flex items-center justify-center border-2 font-mono text-mono-sm border-dark-outline-variant bg-dark-surface-container text-dark-on-surface-variant";
      cell.textContent = pad2(i + 1);
      els.hudMap.appendChild(cell);
    }
  }

  function updateHud() {
    const total = state.questions.length;
    els.hudScore.textContent = String(state.score).padStart(3, "0");
    els.hudCorrect.textContent = state.correctCount + " / " + total;
    els.hudStreak.textContent = "x" + state.streak;

    for (let i = 0; i < total; i++) {
      const progress = document.getElementById("prog-" + i);
      const mapCell = document.getElementById("map-" + i);

      let progressClass = "h-2.5 flex-1 border border-dark-outline-variant ";
      let mapClass = "h-9 flex items-center justify-center border-2 font-mono text-mono-sm ";

      if (state.results[i] === true) {
        progressClass += "bg-dark-primary-container";
        mapClass += "border-dark-primary-container bg-dark-primary-container text-dark-on-primary-container";
      } else if (state.results[i] === false) {
        progressClass += "bg-dark-error";
        mapClass += "border-dark-error bg-dark-error text-dark-on-error";
      } else if (i === state.current && !els.summary.classList.contains("hidden")) {
        progressClass += "bg-dark-secondary";
        mapClass += "border-dark-primary-container bg-dark-secondary-container text-dark-on-surface";
      } else if (i === state.current) {
        progressClass += "bg-dark-secondary";
        mapClass += "border-dark-primary-container bg-dark-secondary-container text-dark-on-surface";
      } else {
        progressClass += "bg-dark-surface-container";
        mapClass += "border-dark-outline-variant bg-dark-surface-container text-dark-on-surface-variant";
      }

      if (progress) progress.className = progressClass;
      if (mapCell) mapCell.className = mapClass;
    }
  }

  function renderAnswers(question) {
    els.answers.innerHTML = "";

    question.options.forEach(function (option, index) {
      const button = document.createElement("button");
      button.type = "button";
      button.setAttribute("data-component-id", "card-interactive-2");
      button.setAttribute("data-component-type", "card");
      button.setAttribute("data-component-variant", "interactive");
      button.className = cardBase;

      const head = document.createElement("div");
      head.className = "flex items-center justify-between gap-gutter-sm mb-gutter-md";

      const key = document.createElement("span");
      key.className = "inline-flex items-center justify-center px-gutter-sm py-gutter-xs bg-dark-surface-container border border-dark-outline-variant font-mono text-mono-md text-dark-primary-container";
      key.textContent = "[" + KEYS[index] + "]";

      const optionLabel = document.createElement("span");
      optionLabel.className = "font-mono text-mono-sm text-dark-on-surface-variant uppercase";
      optionLabel.textContent = "OPZIONE " + KEYS[index];

      const text = document.createElement("p");
      text.className = "font-body text-body-md text-dark-on-surface text-pretty";
      text.textContent = option.text;

      head.appendChild(key);
      head.appendChild(optionLabel);
      button.appendChild(head);
      button.appendChild(text);

      button.addEventListener("click", function () {
        selectAnswer(index);
      });
      els.answers.appendChild(button);
    });
  }

  function renderQuestion() {
    const question = state.questions[state.current];
    state.answered = false;

    els.qBadge.textContent = "DOMANDA " + pad2(state.current + 1) + " / " + pad2(state.questions.length);
    els.topicTag.textContent = TOPIC_LABELS[question.topic] || String(question.topic).toUpperCase();
    els.question.textContent = question.q;

    if (question.code && String(question.code).trim() !== "") {
      els.code.hidden = false;
      els.code.classList.remove("hidden");
      els.codeText.textContent = question.code;
    } else {
      els.code.hidden = true;
      els.code.classList.add("hidden");
      els.codeText.textContent = "";
    }

    els.feedback.classList.add("hidden");
    els.next.disabled = true;
    els.nextLabel.textContent = state.current === state.questions.length - 1
      ? "Vedi risultato finale"
      : "Prossima domanda";

    renderAnswers(question);
    updateHud();
  }

  function selectAnswer(selectedIndex) {
    if (state.answered) {
      return;
    }
    state.answered = true;

    const question = state.questions[state.current];
    const buttons = Array.from(els.answers.querySelectorAll("button"));
    const isCorrect = question.options[selectedIndex].correct === true;

    state.results[state.current] = isCorrect;

    if (isCorrect) {
      state.score += 10;
      state.correctCount += 1;
      state.streak += 1;
      els.feedbackStatus.textContent = "RISPOSTA CORRETTA · +10 PTS";
      els.feedbackStatus.className = "font-mono text-mono-md text-dark-primary-container uppercase";
    } else {
      state.streak = 0;
      state.wrongTopics[question.topic] = (state.wrongTopics[question.topic] || 0) + 1;
      els.feedbackStatus.textContent = "RISPOSTA ERRATA · CORRETTA: [" + KEYS[question.options.findIndex(function (option) { return option.correct; })] + "]";
      els.feedbackStatus.className = "font-mono text-mono-md text-dark-error uppercase";
    }

    buttons.forEach(function (button, index) {
      button.disabled = true;
      if (question.options[index].correct) {
        button.className = cardCorrect;
      } else if (index === selectedIndex) {
        button.className = cardWrong;
      } else {
        button.className = cardMuted;
      }
    });

    els.feedbackExplain.textContent = question.explanation;
    els.feedback.classList.remove("hidden");
    els.next.disabled = false;
    els.next.focus();
    updateHud();
  }

  function showSummary() {
    const total = state.questions.length;
    const percent = total > 0 ? Math.round((state.correctCount / total) * 100) : 0;

    els.stage.classList.add("hidden");
    els.summary.classList.remove("hidden");
    els.feedback.classList.add("hidden");

    els.summaryBadge.textContent = "QUIZ COMPLETATO";
    els.summaryScore.textContent = state.score + " / " + total * 10;
    els.summaryPercent.textContent = percent + "%";

    if (percent >= 90) {
      els.summaryMessage.textContent = "Ottimo: hai chiaro gli argomenti dell'attività. Puoi passare agli esercizi di sfida.";
    } else if (percent >= 60) {
      els.summaryMessage.textContent = "Buono: rileggi le card degli argomenti sbagliati e riprova il quiz.";
    } else {
      els.summaryMessage.textContent = "Da rivedere: rileggi la teoria e rifai l'attività guidata, poi riprova il quiz.";
    }

    els.summaryTopics.innerHTML = "";

    const wrongEntries = Object.keys(state.wrongTopics)
      .filter(function (topic) { return state.wrongTopics[topic] > 0; })
      .sort(function (a, b) { return state.wrongTopics[b] - state.wrongTopics[a]; });

    if (wrongEntries.length === 0) {
      const perfect = document.createElement("p");
      perfect.className = "font-body text-body-sm text-dark-on-surface";
      perfect.textContent = "Nessun errore: tutti gli argomenti sono andati bene.";
      els.summaryTopics.appendChild(perfect);
    } else {
      const title = document.createElement("span");
      title.className = "font-mono text-mono-sm text-dark-on-surface-variant uppercase";
      title.textContent = "ARGOMENTI DA RIPASSARE";
      els.summaryTopics.appendChild(title);

      const list = document.createElement("ul");
      list.className = "flex flex-col gap-gutter-sm";

      wrongEntries.forEach(function (topic) {
        const item = document.createElement("li");
        item.className = "flex flex-wrap items-center justify-between gap-gutter-sm";

        const label = document.createElement("span");
        label.className = "font-body text-body-sm text-dark-on-surface";
        const count = state.wrongTopics[topic];
        label.textContent = (TOPIC_LABELS[topic] || topic) + ": " + count + (count === 1 ? " errore" : " errori");

        item.appendChild(label);

        const review = CONFIG.review && CONFIG.review[topic];
        if (review) {
          const link = document.createElement("a");
          link.href = review.href;
          link.className = "inline-flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded-none border border-dark-outline-variant bg-dark-surface-container-low font-mono text-mono-sm text-dark-primary-container uppercase hover:border-dark-primary-container";
          link.textContent = review.label || "Rileggi";
          item.appendChild(link);
        }

        list.appendChild(item);
      });

      els.summaryTopics.appendChild(list);
    }

    updateHud();
  }

  function nextQuestion() {
    if (state.current < state.questions.length - 1) {
      state.current += 1;
      renderQuestion();
    } else {
      showSummary();
    }
  }

  function startQuiz() {
    if (BANK.length < TOTAL_QUESTIONS) {
      els.errorBox.hidden = false;
      els.errorBox.textContent = "Impossibile avviare il quiz: la batteria domande non è caricata o contiene meno di " + TOTAL_QUESTIONS + " domande.";
      return;
    }

    state.questions = pickQuestions();

    if (state.questions.length < TOTAL_QUESTIONS) {
      els.errorBox.hidden = false;
      els.errorBox.textContent = "Impossibile avviare il quiz: non ci sono abbastanza domande per tutti gli argomenti.";
      return;
    }

    state.current = 0;
    state.score = 0;
    state.correctCount = 0;
    state.streak = 0;
    state.wrongTopics = {};
    state.results = new Array(state.questions.length).fill(null);
    state.answered = false;

    els.errorBox.hidden = true;
    els.summary.classList.add("hidden");
    els.stage.classList.remove("hidden");

    buildProgress(state.questions.length);
    buildMap(state.questions.length);
    renderQuestion();
  }

  els.next.addEventListener("click", nextQuestion);
  els.restart.addEventListener("click", startQuiz);
  if (els.restartSummary) {
    els.restartSummary.addEventListener("click", startQuiz);
  }

  startQuiz();
})();
