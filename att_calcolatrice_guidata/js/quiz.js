/*
  Quiz casuale: 10 domande bilanciate (2 per ognuno dei 5 topic) dalla batteria questions.js.
  Regole: shuffle Fisher-Yates, opzioni mescolate conservando la risposta corretta,
  anti-ripetizione in localStorage, inserimento testi nel DOM con textContent/createElement.
*/
(function () {
  "use strict";

  const PER_TOPIC = 2;
  const TOTAL_QUESTIONS = 10;
  const SEEN_KEY = "quizSeenIdsCalc2";

  // Topic -> card da ripassare
  const TOPIC_CARD = {
    selettori: "teoria-dom",
    stato: "passo3",
    logica: "teoria-logica",
    stringhe: "passo2",
    debug: "collaudo"
  };

  const TOPIC_LABEL = {
    selettori: "Selettori e data-*",
    stato: "Stato della calcolatrice",
    logica: "Logica e operazioni",
    stringhe: "Stringhe e numeri",
    debug: "Debug"
  };

  const stage = document.getElementById("quiz-stage");
  const summary = document.getElementById("quiz-summary");
  const loading = document.getElementById("quiz-loading");
  const errorBox = document.getElementById("quiz-error");

  if (!stage || !summary || !loading || !errorBox) {
    return;
  }

  const questionCounter = document.getElementById("question-counter");
  const scoreCounter = document.getElementById("score-counter");
  const quizProgressBar = document.getElementById("quiz-progress-bar");
  const questionText = document.getElementById("question-text");
  const questionCode = document.getElementById("question-code");
  const optionsList = document.getElementById("options-list");
  const feedbackBox = document.getElementById("feedback-box");
  const feedbackIcon = document.getElementById("feedback-icon");
  const feedbackTitle = document.getElementById("feedback-title");
  const feedbackText = document.getElementById("feedback-text");
  const nextBtn = document.getElementById("next-btn");
  const newQuizBtn = document.getElementById("new-quiz-btn");
  const summaryScore = document.getElementById("summary-score");
  const summaryPercent = document.getElementById("summary-percent");
  const summaryMessage = document.getElementById("summary-message");
  const summaryTopics = document.getElementById("summary-topics");

  const state = {
    questions: [],
    current: 0,
    score: 0,
    wrongTopics: {}
  };

  let answered = false;

  // --- Anti-ripetizione (localStorage, con fallback silenzioso) ---

  function loadSeen() {
    try {
      const raw = localStorage.getItem(SEEN_KEY);
      const data = raw ? JSON.parse(raw) : [];
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  function saveSeenRaw(ids) {
    try {
      localStorage.setItem(SEEN_KEY, JSON.stringify(ids));
    } catch (e) {
      // localStorage non disponibile: il quiz funziona comunque, senza anti-ripetizione
    }
  }

  function saveSeen(ids) {
    const seen = loadSeen();
    const merged = Array.from(new Set(seen.concat(ids)));
    saveSeenRaw(merged);
  }

  function removeSeenOfTopic(topicQuestions) {
    const ids = topicQuestions.map(function (q) { return q.id; });
    const remaining = loadSeen().filter(function (id) { return ids.indexOf(id) === -1; });
    saveSeenRaw(remaining);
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
    const options = question.options.map(function (text, i) {
      return { text: text, correct: i === question.answer };
    });
    const prepared = Object.assign({}, question);
    prepared.options = shuffle(options);
    return prepared;
  }

  function pickQuestions(perTopic) {
    const seen = loadSeen();
    const topics = Array.from(new Set(questionBank.map(function (q) { return q.topic; })));
    let picked = [];

    topics.forEach(function (topic) {
      const all = questionBank.filter(function (q) { return q.topic === topic; });
      let fresh = all.filter(function (q) { return seen.indexOf(q.id) === -1; });

      if (fresh.length < perTopic) {
        removeSeenOfTopic(all);
        fresh = all;
      }

      picked = picked.concat(shuffle(fresh).slice(0, perTopic));
    });

    saveSeen(picked.map(function (q) { return q.id; }));
    return shuffle(picked).map(prepare);
  }

  // --- Interfaccia ---

  function showError(message) {
    loading.hidden = true;
    stage.hidden = true;
    summary.hidden = true;
    errorBox.hidden = false;
    errorBox.textContent = message;
  }

  function bankIsValid() {
    return typeof questionBank !== "undefined"
      && Array.isArray(questionBank)
      && questionBank.length >= TOTAL_QUESTIONS;
  }

  function startQuiz() {
    if (!bankIsValid()) {
      showError("Impossibile avviare il quiz: questions.js non è caricato o contiene meno di " + TOTAL_QUESTIONS + " domande.");
      return;
    }

    state.questions = pickQuestions(PER_TOPIC);

    if (state.questions.length < TOTAL_QUESTIONS) {
      showError("Impossibile avviare il quiz: non ci sono abbastanza domande per i 5 argomenti.");
      return;
    }

    state.current = 0;
    state.score = 0;
    state.wrongTopics = {};

    loading.hidden = true;
    errorBox.hidden = true;
    summary.hidden = true;
    stage.hidden = false;

    renderQuestion();
  }

  function renderQuestion() {
    answered = false;
    const question = state.questions[state.current];

    questionCounter.textContent = "Domanda " + (state.current + 1) + " di " + state.questions.length;
    scoreCounter.textContent = "Punteggio: " + state.score;
    quizProgressBar.style.width = Math.round(((state.current + 1) / state.questions.length) * 100) + "%";

    questionText.textContent = question.q;

    if (question.code && question.code.trim() !== "") {
      questionCode.hidden = false;
      questionCode.querySelector("code").textContent = question.code;
    } else {
      questionCode.hidden = true;
      questionCode.querySelector("code").textContent = "";
    }

    feedbackBox.hidden = true;
    feedbackBox.classList.remove("is-success", "is-error");

    nextBtn.disabled = true;
    nextBtn.textContent = state.current === state.questions.length - 1 ? "Vedi risultato" : "Avanti";

    optionsList.textContent = "";

    question.options.forEach(function (option, index) {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "option-btn";

      const label = document.createElement("span");
      label.className = "option-text";
      label.textContent = option.text;

      button.appendChild(label);
      button.addEventListener("click", function () {
        handleAnswer(index);
      });

      optionsList.appendChild(button);
    });
  }

  function addMark(button, text) {
    const mark = document.createElement("span");
    mark.className = "option-mark";
    mark.textContent = text;
    button.appendChild(mark);
  }

  function handleAnswer(selectedIndex) {
    if (answered) {
      return;
    }
    answered = true;

    const question = state.questions[state.current];
    const buttons = Array.from(optionsList.querySelectorAll(".option-btn"));
    const isCorrect = question.options[selectedIndex].correct === true;

    buttons.forEach(function (button, index) {
      button.disabled = true;
      button.classList.add("is-disabled");

      if (question.options[index].correct) {
        button.classList.remove("is-disabled");
        button.classList.add("is-correct");
        addMark(button, "Corretto");
      } else if (index === selectedIndex) {
        button.classList.remove("is-disabled");
        button.classList.add("is-wrong");
        addMark(button, "Non esatto");
      }
    });

    if (isCorrect) {
      state.score += 1;
    } else {
      state.wrongTopics[question.topic] = (state.wrongTopics[question.topic] || 0) + 1;
    }

    scoreCounter.textContent = "Punteggio: " + state.score;

    feedbackBox.hidden = false;
    feedbackBox.classList.toggle("is-success", isCorrect);
    feedbackBox.classList.toggle("is-error", !isCorrect);
    feedbackIcon.textContent = isCorrect ? "✓" : "✕";
    feedbackTitle.textContent = isCorrect ? "Corretto" : "Non esatto";
    feedbackText.textContent = question.explanation;

    nextBtn.disabled = false;
    nextBtn.focus();
  }

  function showSummary() {
    stage.hidden = true;
    summary.hidden = false;

    const total = state.questions.length;
    const percent = total > 0 ? Math.round((state.score / total) * 100) : 0;

    summaryScore.textContent = state.score + " / " + total;
    summaryPercent.textContent = percent + "%";

    if (state.score >= 9) {
      summaryMessage.textContent = "Ottimo: hai capito stato, selettori e logica della calcolatrice. Puoi passare agli esercizi di sfida.";
    } else if (state.score >= 6) {
      summaryMessage.textContent = "Buono: rileggi le card dei topic sbagliati e riprova il quiz.";
    } else {
      summaryMessage.textContent = "Da rivedere: riparti dalla teoria e dai passi guidati, poi riprova il quiz.";
    }

    summaryTopics.textContent = "";

    const wrongEntries = Object.keys(state.wrongTopics)
      .filter(function (topic) { return state.wrongTopics[topic] > 0; })
      .sort(function (a, b) { return state.wrongTopics[b] - state.wrongTopics[a]; });

    if (wrongEntries.length === 0) {
      const perfect = document.createElement("p");
      perfect.textContent = "Nessun errore: tutti i topic sono andati bene.";
      summaryTopics.appendChild(perfect);
      return;
    }

    const title = document.createElement("h4");
    title.textContent = "Topic da ripassare";
    summaryTopics.appendChild(title);

    const list = document.createElement("ul");
    list.className = "topic-list";

    wrongEntries.forEach(function (topic) {
      const count = state.wrongTopics[topic];
      const item = document.createElement("li");

      const label = document.createElement("span");
      label.textContent = (TOPIC_LABEL[topic] || topic) + ": " + count + (count === 1 ? " errore" : " errori") + " · ";

      const link = document.createElement("button");
      link.type = "button";
      link.className = "link-btn";
      link.dataset.target = TOPIC_CARD[topic] || "teoria";
      link.textContent = "Rileggi la card";

      item.appendChild(label);
      item.appendChild(link);
      list.appendChild(item);
    });

    summaryTopics.appendChild(list);
  }

  nextBtn.addEventListener("click", function () {
    if (state.current < state.questions.length - 1) {
      state.current += 1;
      renderQuestion();
    } else {
      showSummary();
    }
  });

  newQuizBtn.addEventListener("click", startQuiz);

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", startQuiz);
  } else {
    startQuiz();
  }
})();
