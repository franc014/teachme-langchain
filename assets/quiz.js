/* ============================================================
   Reusable quiz widget for LangChain lessons.

   Each quiz is a .quiz div containing a JSON block:

     <div class="quiz">
       <script type="application/json">
       {
         "q": "Question text?",
         "options": ["A","B","C","D"],
         "answer": 1,
         "explain": "Why B is right."
       }
       </script>
     </div>

   We read the JSON from a <script type="application/json"> block (NOT an
   HTML attribute) so the content is treated as raw text — apostrophes,
   quotes, "<", and "&" can all appear safely. The browser never parses it
   as markup. Each option is rendered as-is, so keep all options the same
   length to avoid giving hints.
   ============================================================ */
(function () {
  function build(elm) {
    var script = elm.querySelector('script[type="application/json"]');
    if (!script) {
      elm.textContent = "Quiz error: missing JSON block";
      return;
    }

    var data;
    try {
      data = JSON.parse(script.textContent);
    } catch (e) {
      elm.textContent = "Quiz error: invalid JSON (" + e.message + ")";
      return;
    }

    var q = document.createElement("div");
    q.className = "quiz-q";
    q.textContent = data.q;

    var opts = document.createElement("div");
    opts.className = "quiz-opts";

    var fb = document.createElement("div");
    fb.className = "quiz-feedback";
    fb.style.display = "none";

    data.options.forEach(function (label, i) {
      var b = document.createElement("button");
      b.className = "quiz-opt";
      b.type = "button";
      b.textContent = label;
      b.addEventListener("click", function () {
        if (opts.classList.contains("locked")) return;
        opts.classList.add("locked");
        var correct = i === data.answer;
        b.classList.add(correct ? "correct" : "wrong");
        if (!correct && data.options[data.answer] !== undefined) {
          var ans = opts.children[data.answer];
          if (ans) ans.classList.add("correct");
        }
        fb.style.display = "block";
        fb.textContent =
          (correct ? "✓ Correct. " : "✗ Not quite. ") + (data.explain || "");
        fb.className = "quiz-feedback" + (correct ? " ok" : "");
      });
      opts.appendChild(b);
    });

    elm.appendChild(q);
    elm.appendChild(opts);
    elm.appendChild(fb);
  }

  function init() {
    document.querySelectorAll(".quiz").forEach(build);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
