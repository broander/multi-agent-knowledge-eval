# Executive Summary

## What We Built

Starting from a real 12-question British Civil Service history exam covering early modern Europe (1521–1715), we used AI agents to build a complete study companion: a set of main answers, multiple distinct alternative viewpoints for each question, source-checked topic guides, and a reading list starting with approachable books for general readers.

---

## The Surprising Discovery

Our first AI model (`gemini-4-neon-xhigh`) wrote 48 essays and checked its own work through separate sub-agents, giving every single essay a top grade (90 or above).

When we tested those exact same 48 essays **blindly** with a completely different AI model (`claude-fable-5-2`) using live web search to verify facts, **only 11 of 48 passed**. Worse, the two models didn't just disagree on strictness—they often disagreed on *which* essays were best. The outside model caught real factual and map mistakes that the first model had overlooked, and it penalized overly narrow "specialist" essays that made clever points without actually answering the whole question.

---

## Three Practical Lessons That Fixed It

1. **Test your grader before rewriting your work.** Part of the low pass rate came from our grading setup, not the essays: asking the outside model to grade all answers to the same question side-by-side made it compare them against each other and cap top scores around 91. We redesigned the grading sheet into five clear 20-point categories, separated answers so no two essays for the same question were graded together, and tested the new rules on a small sample of strong and known-weak essays first. The new grader still gave low scores to the weak essays—and immediately passed **10 of 12 main answers** with zero rewrites.
2. **Check quality and originality separately.** Once we began revising essays to please the blind outside grader, a second problem appeared: alternative viewpoints started pulling in the same standard material until they sounded too much like the main answers. Adding a second review pass that compared all answers for a question side-by-side caught those look-alikes, along with a subtle map mistake that the blind grader had missed.
3. **Know when to archive instead of forcing a rewrite.** Some interesting specialist angles simply cannot carry a full 30-minute exam answer on their own without becoming thin or repetitive. Rather than burning time and money trying to force them, we moved **13** narrow drafts cleanly into an archive while keeping their ideas and references inside the topic guides.

---

## Final Results

* **35 active essays** ([12 main answers](../corpus/general_modern_history_period_iii_answers.md) + [23 distinct alternative viewpoints](../corpus/general_modern_history_period_iii_variants.md)) passed every blind quality check (averaging **91.4/100**), passed originality checks, and had **zero confirmed factual errors**.
* **13 narrow drafts** are preserved transparently in an [archive](../corpus/archive/archived_specialist_variants.md), alongside [12 verified topic guides](../corpus/historiography/index.md) and a [curated reading guide](../corpus/READING_GUIDE.md).
* **Total outside verification cost:** **USD 30.93** across **224 live web fact-checks**—about **USD 0.88 per finished essay**.
* *(Honest caveat: Everything was written and checked by two AI model families under human direction; no panel of human historians has graded the final essays yet.)*

---

## Why This Matters Beyond History

The real takeaway isn't about 16th-century Europe—it's a reusable playbook for getting trustworthy, high-craft work out of AI in **any field with judgment calls and real facts** (law, public policy, business strategy, economics, or software design):

* **Don't let an AI model be its own only judge**—use an outside model with live fact-checking.
* **Calibrate your grading rules on a small test batch first** so you don't waste effort fixing a broken yardstick.
* **Keep quality checks and originality checks separate** so competing perspectives stay genuinely different.
* **Set clear stop-rules** so weak or narrow ideas get archived early instead of draining budget.

---

## Where to Go Deeper

* **Full Technical Paper:** [PAPER.md](PAPER.md)
* **Reusable Architecture Blueprint (for Other Fields):** [ARCHITECTURE.md](ARCHITECTURE.md)
* **Practical Process Outline & Checklist (for New Projects):** [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md)
* **Literature Gaps, Scaling Up & Persuasive Synthesis Roadmap:** [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md)
* **Complete Benchmark Numbers & 48-Essay Trajectories:** [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)
* **Step-by-Step Replication Runbook:** [REPLICATION_BRIEF.md](REPLICATION_BRIEF.md)
* **Repository Overview:** [README.md](../README.md)
