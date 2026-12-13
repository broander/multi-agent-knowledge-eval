# Executive Summary

Using a 12-question historical British Civil Service exam paper (1521–1715), we built an AI study companion under human direction: main answers, viewpoints, topic guides, and a reading guide.

---

## The Surprise

A Google model wrote 48 essays (12 main answers, 36 viewpoints) and graded itself in separate sessions, passing **48 of 48** at 90+. When an Anthropic model graded them alongside same-question essays—without labels or prior scores, using web searches—**only 11 of 48 passed**. The two models agreed on the best essay for only 1 of 12 questions; the outside model caught factual and map errors and penalized narrow viewpoints.

---

## What Changed

1. **Test rules first.** No essay scored above 91 when same-question essays were graded together. We switched to judging each essay alone on a five-part, 100-point rubric and tested those rules on a 12-essay sample including two known-flawed essays; both still failed (74 and 77). On re-grading, **10 of 12 main answers passed before any edits**, while only **5 of 28 viewpoints** did (20 essays needed rewrites).
2. **Use two checks:** a **standalone quality-and-fact check** on each essay alone, followed by a **side-by-side originality check**. Revising for the outside grader nudged viewpoints toward main-answer phrasing; the side-by-side originality check caught that overlap and a missed map error.
3. **Cap rewrites and archive.** Six narrow viewpoints were archived straight after the first outside review; seven more were retired after failing re-review, including the two known-flawed essays. Their sources stay in the topic guides.

---

## Final Results & Caveat

* **Count:** **35 essays** (12 main answers, 23 viewpoints) passed the standalone quality-and-fact check—all 23 viewpoints cleared the side-by-side originality check—and **13 viewpoints** were archived.
* **Scores & facts:** Final essays averaged **91.4/100**, with **no substantive factual errors** (**9 of 35** carry minor nuance notes).
* **Read:** [main answers](../corpus/general_modern_history_period_iii_answers.md), [viewpoints](../corpus/general_modern_history_period_iii_variants.md), [archive](../corpus/archive/archived_specialist_variants.md), [topic guides](../corpus/historiography/index.md), [reading guide](../corpus/READING_GUIDE.md).
* **Cost of outside checking (drafting, rewrites, and human time excluded):** **USD 30.93** across **148 outside reviews** using **224 web searches**—about **USD 0.88 per finished essay**.
* **Caveat:** No human historians graded them. Up to four rewrite rounds for the outside grader clustered scores at 90–93—satisfying that grader, not proving perfection.

---

## Lessons

* **Observed here (one project; alternatives not tested side by side):** Draft from the model's own knowledge, then spot-check risky dates, names, and maps by web search; test grading rules on strong and known-flawed essays first; pair standalone quality-and-fact checks with side-by-side originality checks; cap rewrites and archive stalled viewpoints. We rewrote essays against a rubric that included writing flow, and writing flow still finished weakest of the five categories; next time treat style scores as diagnostic warnings, not rewrite targets.
* **Outside research (not tested here):** On private or large document sets, read small sets directly or search and summarize large ones. Separate facts from persuasion: a 2025 human study found evidence beat tailoring (though tailoring helped in a smaller interactive debate study), and higher persuasiveness lowered accuracy. Use simulated skeptical readers to brainstorm objections, not judge persuasion.

---

## Go Deeper

[Playbook](PLAYBOOK_CHECKLIST.md), [Paper](PAPER.md), [Benchmark](CROSS_MODEL_BENCHMARK.md), [README](../README.md).
