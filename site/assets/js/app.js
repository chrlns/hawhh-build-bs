/* Betriebssysteme-Lernplattform — Verhalten ohne externe Abhaengigkeiten.
   Progressive Enhancement: die Seite ist ohne dieses Skript vollstaendig
   lesbar; JS ergaerzt Fortschrittsanzeige und Quiz-Bewertung.
   Fortschrittsdaten bleiben ausschliesslich im localStorage des Geraets. */

(function () {
  "use strict";

  var MODULE_ID = document.body.getAttribute("data-module") || "site";
  /* Explizite Erledigt-Markierung (Dozenten-Auftrag 2026-12-15): ein
     versehentlicher Seitenbesuch haakt nichts ab; markiert wird nur per
     Button am Seitenende. Array von Lektions-Slugs. */
  var DONE_KEY = MODULE_ID + ".progress.done.v1";
  var OLD_PROGRESS_KEY = MODULE_ID + ".progress.v1";
  var QUIZ_KEY_PREFIX = MODULE_ID + ".quiz.v1.";
  var THEME_KEY = MODULE_ID + ".theme.v1";
  var CURRENT_LESSON = document.body.getAttribute("data-lesson");

  function loadJson(key, fallback) {
    try {
      var raw = window.localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }

  function saveJson(key, value) {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
      /* Speicher voll oder deaktiviert: Fortschritt geht verloren, die Seite
         bleibt aber funktionsfaehig. */
    }
  }

  /* Fortschritt: explizit abgehakte Lektionen --------------------------- */

  function loadDone() {
    var d = loadJson(DONE_KEY, []);
    return Array.isArray(d) ? d : [];
  }

  function totalLessons() {
    var links = document.querySelectorAll(".sidebar-nav li[data-lesson]");
    return links.length;
  }

  function updateProgress() {
    var done = loadDone();
    var total = totalLessons();
    var known = {};
    var doneCount = 0;

    document.querySelectorAll(".sidebar-nav li[data-lesson], " +
      ".chapter-overview li[data-lesson]").forEach(function (li) {
      var id = li.getAttribute("data-lesson");
      if (done.indexOf(id) !== -1) {
        li.classList.add("done");
        if (li.closest(".sidebar-nav")) {
          known[id] = true;
          doneCount++;
        }
      }
    });

    var label = document.querySelector("[data-progress]");
    if (label && total > 0) {
      label.textContent = doneCount + " von " + total + " Lektionen erledigt";
      label.hidden = false;
    }
  }

  function initDoneToggle() {
    var box = document.querySelector("[data-done-toggle]");
    if (!box || !CURRENT_LESSON) return;
    var btn = box.querySelector("[data-done]");
    var label = box.querySelector("[data-done-label]");

    function renderBtn() {
      var isDone = loadDone().indexOf(CURRENT_LESSON) !== -1;
      btn.setAttribute("aria-pressed", isDone ? "true" : "false");
      if (label) {
        label.textContent = isDone
          ? "Erledigt — anklicken zum Zurücksetzen"
          : "Als erledigt markieren";
      }
    }

    btn.addEventListener("click", function () {
      var done = loadDone();
      var idx = done.indexOf(CURRENT_LESSON);
      if (idx === -1) done.push(CURRENT_LESSON);
      else done.splice(idx, 1);
      saveJson(DONE_KEY, done);
      renderBtn();
      updateProgress();
    });

    box.hidden = false; /* erst mit JS bedienbar -> dann einblenden */
    renderBtn();
  }

  /* Quiz ---------------------------------------------------------------- */

  function quizStateKey(quizSrc) {
    return QUIZ_KEY_PREFIX + quizSrc;
  }

  function initQuiz(section) {
    var dataEl = section.querySelector('script[type="application/json"]');
    if (!dataEl) return;
    var data;
    try {
      data = JSON.parse(dataEl.textContent);
    } catch (e) {
      return;
    }
    var items = data.items || [];
    var quizSrc = section.getAttribute("data-quiz") || "inline";
    var state = loadJson(quizStateKey(quizSrc), {});

    section.querySelectorAll(".quiz-item").forEach(function (fieldset) {
      var idx = parseInt(fieldset.getAttribute("data-item"), 10);
      var item = items[idx];
      if (!item) return;
      var button = fieldset.querySelector(".quiz-check");
      var feedback = fieldset.querySelector(".quiz-feedback");
      var explanation = fieldset.querySelector(".quiz-explanation");
      var attempts = 0;

      if (button) button.disabled = false;

      function restoreSolved() {
        if (state[idx]) {
          fieldset.classList.add("solved");
          if (feedback) {
            feedback.textContent = "Bereits gelöst.";
            feedback.className = "quiz-feedback ok";
          }
          if (explanation) explanation.hidden = false;
        }
      }
      restoreSolved();

      if (!button) return;
      button.addEventListener("click", function () {
        var result = grade(fieldset, item);
        if (result === null) {
          if (feedback) {
            feedback.textContent = "Bitte eine Antwort wählen.";
            feedback.className = "quiz-feedback error";
          }
          return;
        }
        attempts++;
        if (result) {
          state[idx] = true;
          saveJson(quizStateKey(quizSrc), state);
          fieldset.classList.add("solved");
          if (feedback) {
            feedback.textContent = "Richtig!";
            feedback.className = "quiz-feedback ok";
          }
          if (explanation) explanation.hidden = false;
        } else {
          if (feedback) {
            feedback.textContent = attempts >= 2
              ? "Leider falsch — die Erklärung steht unten."
              : "Leider falsch. Nochmal versuchen.";
            feedback.className = "quiz-feedback error";
          }
          /* Erklaerung erst nach einem zweiten Fehlversuch zeigen (§7). */
          if (explanation && attempts >= 2) explanation.hidden = false;
        }
      });
    });
  }

  function grade(fieldset, item) {
    var type = item.type || "single-choice";
    if (type === "single-choice") {
      var checked = fieldset.querySelector('input[type="radio"]:checked');
      if (!checked) return null;
      return parseInt(checked.value, 10) === item.correct;
    }
    if (type === "multiple-choice") {
      var boxes = fieldset.querySelectorAll('input[type="checkbox"]:checked');
      var selected = Array.prototype.map.call(boxes, function (b) {
        return parseInt(b.value, 10);
      }).sort();
      if (selected.length === 0) return null;
      var expected = [].concat(item.correct).sort();
      return selected.join(",") === expected.join(",");
    }
    /* text-input */
    var input = fieldset.querySelector(".quiz-text");
    if (!input || !input.value.trim()) return null;
    var given = input.value.trim().toLowerCase();
    if (typeof item.pattern === "string") {
      try {
        return new RegExp(item.pattern, "i").test(input.value.trim());
      } catch (e) {
        return null;
      }
    }
    if (typeof item.answer === "string") {
      return given === item.answer.trim().toLowerCase();
    }
    return null;
  }

  /* Farbschema: Auto / Dunkel / Hell -------------------------------------
     Explizite Wahl per Umschalter (oben rechts); Standard ist Auto, d.h.
     die System-Präferenz via prefers-color-scheme. Ohne JS bleibt der
     Schalter verborgen und allein die System-Präferenz wirkt. Die Wahl
     wird frueh per Head-Snippet angewendet (kein Aufblitzen); hier wird
     nur der Zustand gespiegelt und gespeichert. */

  function initTheme() {
    var switches = document.querySelectorAll("[data-theme-switch]");
    if (!switches.length) return;

    var btns = [];
    switches.forEach(function (sw) {
      sw.querySelectorAll("[data-theme-set]").forEach(function (b) {
        btns.push(b);
      });
    });

    function getMode() {
      var raw = null;
      try {
        raw = window.localStorage.getItem(THEME_KEY);
      } catch (e) { /* Speicher deaktiviert: Auto */ }
      return (raw === "dark" || raw === "light") ? raw : "auto";
    }

    function render(mode) {
      btns.forEach(function (b) {
        b.setAttribute("aria-pressed",
          b.getAttribute("data-theme-set") === mode ? "true" : "false");
      });
      switches.forEach(function (sw) {
        sw.setAttribute("data-theme-mode", mode);
      });
    }

    function apply(mode) {
      var root = document.documentElement;
      if (mode === "auto") root.removeAttribute("data-theme");
      else root.setAttribute("data-theme", mode);
      try {
        window.localStorage.setItem(THEME_KEY, mode);
      } catch (e) { /* nicht speicherbar: gilt nur für diesen Seitenbesuch */ }
      render(mode);
    }

    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        apply(this.getAttribute("data-theme-set"));
      });
    });

    render(getMode());
  }

  /* Start --------------------------------------------------------------- */

  function init() {
    /* Altes automatisches Besuchs-Schema aus dem Erstbuild entfernen
       (andersartige Semantik; Dozenten-Auftrag 2026-12-15). */
    try { window.localStorage.removeItem(OLD_PROGRESS_KEY); } catch (e) {}
    updateProgress();
    initDoneToggle();
    document.querySelectorAll(".quiz").forEach(initQuiz);
    initTheme();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();