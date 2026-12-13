# Operational Playbook: AI Knowledge Synthesis & Persuasive Generation

Executable checklist for accurate AI synthesis and high-trust deliverables, grounded in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) and [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md).

**Epistemic Tags:** **`[REPO]`** Practiced here (12-question, 48-essay history testbed; `1×1` pair `gemini-4-neon` [xhigh] × `claude-fable-5-2`; no human ground truth or `pass^k`). **`[EXT]`** External research/production finding (cited in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) or inline); untested here. **`[HEURISTIC]`** Author operational rule of thumb; unvalidated.

---

## Process Map

```text
Stage 1: Scope, Constraints & Grounding Mode
 -> Stage 2: Minimal Workflow, Pilot & Manual Coding
 -> Stage 3: Narrow Automated Floor Gates
 -> Stage 4: Separate AI Red-Teaming From Human Judgment
 -> Stage 5: Production CI Regression & Reliability
```

---

## Stage 1: Scope, Constraints & Grounding Mode

* [ ] **Lock bounds, variable depth, and stop-loss caps.** `[REPO]` *(Caps `[HEURISTIC]`)*: Fix length/artifact limits; let pluralism set branch depth `k_i` (`k=2–4` here). Pre-commit `B_max` (anchor: this run spent `USD 0.88`/certified essay on judging alone) and `R_max = 2–3` `[HEURISTIC]`; at `R_max`, archive or escalate to a human.
* [ ] **Define decision, binary bans, falsification triggers, and privacy boundary.** `[HEURISTIC]`: List forbidden claims, reversal triggers, and vendor privacy clearance *before* cross-vendor judging (if cross-vendor clearance is denied, fall back to a separate model/prompt within the approved vendor plus human fact checking).
* [ ] **Select one primary grounding mode per source class (real briefs often mix private docs with public knowledge):**

| Corpus Geometry | Grounding Mode | Guardrail | Tag |
| :--- | :--- | :--- | :--- |
| **1. Bounded (<200k tokens)** | Direct Long Context | No chunkers/vector DBs; verify key figures deterministically. | `[EXT]` |
| **2. Private/dynamic/huge** | Search + Isolated Compression *(STORM/Co-STORM/Anthropic)* | Filter SEO content farms; multi-agent search runs ~15× chat tokens—cap recursion/tokens and isolate state against context clutter. | `[EXT]` |
| **3. Static huge archive** | GraphRAG | High indexing cost; smooths outlier detail. | `[EXT]` |
| **4. Broad public knowledge** *(here)* | Parametric-First + Post-Hoc Oracle | Target live lookup at dates, names, maps, and citations. | `[REPO]` |

---

## Stage 2: Minimal Workflow, Pilot & Manual Coding

* [ ] **Ship the simplest deterministic workflow first.** `[EXT]` *(Baselines first `[REPO]`)*: Skip agent hierarchies/judges until one prompt works; draft baselines first on corpora.
* [ ] **Run a pilot and read raw outputs yourself.** `[EXT]` *(Single-brief `[HEURISTIC]`)*: Read `15–30` corpus outputs (`30–100` at high volume) `[EXT]` or all `12` baselines `[REPO]`; on a single brief, inspect `3–5` prototypes line-by-line `[HEURISTIC]` (skip corpus clustering). Never delegate to LLM summaries `[EXT]`.
* [ ] **Code defects into `4–8` localized failure modes.** `[EXT]` *(Count `[HEURISTIC]`)*: Criteria drift emerges while reading outputs `[EXT]`: axial-code pilots (or list prototype defects `[HEURISTIC]`) and gate observed failures, not generic "coherence."
* [ ] **Prune narrow lenses at the outline stage.** `[EXT]` *(Archive rate `[REPO]`)*: Unscreened expansion variants scored highest same-family (`93.85`) yet worst blind cross-family (`83.23`), sending **10/13 (`76.9%`)** to [archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md).

---

## Stage 3: Narrow Automated Floor Gates

*Definitions:* **Stage A** (blind standalone judge); **Stage B** (optional side-by-side diversity audit, multi-variant corpora only).

*Goodhart note:* In our run, `exam_craft_and_pacing` finished lowest (`17.43`; `17.50` unedited `n=14` vs. `17.38` rewritten `n=21`—a negligible `0.12` gap) and `10/35` certified scripts sat on the `90` bar (`10/9/9/7` distribution): consistent with, not proof of, threshold-chasing `[REPO]`. Recommend gating on `fact_gate` and hard defect floors while reporting craft diagnostically `[EXT]`.

* [ ] **Gate 1—Run `USD 0` deterministic linters first.** `[REPO]` *(Unified pre-flight `[HEURISTIC]`; stylometrics `[EXT]`)*: Check length, maps/tables, links, arithmetic, JSON schemas, and blank lines before `---` (Setext `<h2>` traps); optionally flag clichés/overlap.
* [ ] **Gate 2—Calibrate an isolated cross-family Stage A judge via canaries *before* editing.** `[REPO]`
  * *Isolate & shard:* Stateless `/tmp` run (zero repo access), strip metadata/scores, shard cross-question (`≤1`/prompt/call) `[REPO]`, enforce vendor privacy `[EXT]`.
  * *Corpus probe:* Score positive/negative canaries first (`12/48` = `25%`, `USD 2.35`, `17` searches `[REPO]`; `~10–15%` on larger corpora `[HEURISTIC]`).
  * *Single-brief micro-canary:* Seed `2–3` known errors into a copy of the brief (negative controls) + `1` human-approved prior memo (positive control) `[HEURISTIC]`.
  * *Evidence `[REPO]`:* Same-family passed `48/48` vs. blind V1 `11/48` (`r = −0.305`; V1 ceiling `91`). In the 12-essay canary probe, `5/12` scored `90–93`, `5/12` scored `84–89` (`q1-a` 89, `q5-c` 89, `q7-b` 88, `q3-b` 87, `q10-c` 84), and both known-flawed negatives fell (`q2-d` `83 → 74` `SUBSTANTIVE_ERROR`, `q9-d` `80 → 77`). Full V2 pre-fix (`42` scripts, `USD 9.03`, `67` searches) lifted baselines `4/12 → 10/12` while initial variants stayed flat (`5/23 → 4/23`); see [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md).
* [ ] **Gate 3 (Stage A)—Enforce oracle `fact_gate`, neutral `unconfirmed_by_search`, and decoupled framing.** `[REPO]` *(Private oracle `[HEURISTIC]`; decoupling `[EXT]`)*
  * Auto-fail `SUBSTANTIVE_ERROR`; log inconclusive lookups neutrally `[REPO]`. On private briefs, verify `fact_gate` against the **private source pack**, not public web `[HEURISTIC]`.
  * Decouple factual grounding from persuasive framing—persuasion pressure lowers factual accuracy (Hackenburg et al., *Science*, 2025) `[EXT]`. Audit atomic facts, counter-evidence, and epistemic certainty separately; forbid framing passes from adding unverified claims.
* [ ] **Gate 4 (Stage B)—Run side-by-side diversity auditing *only* on multi-variant corpora.** `[REPO]`: Skip on baselines/single briefs. Caught cloning (`q5-c`, `q7-b`), a trade-off (`q9-c`), a map inversion (`q3-c`), and `4` `---` traps. *Limitation:* ran on authoring family `gemini-4-neon`, not an independent vendor.
* [ ] **Keep judges isolated (no unconstrained Multi-Agent Debate).** `[EXT]`: Peer debate collapses under sycophancy; keep verification passes independent.
* [ ] **Enforce defect-only rewrites, stop-loss caps, and clean archiving.** `[HEURISTIC]` *(Archiving `[REPO]`)*: Pass verified defects only and cap at `R_max = 2–3` `[HEURISTIC]` (our run archived `13` probes across four waves: `6` post-V1, `2` negative canaries, `2` after Round 1, and `3`—`q1-c`, `q9-c`, `q10-b`—after `6` V2 evaluations each `[REPO]`).

> **What this run produced (`[REPO]`):** **Result:** `35/35` certified (`91.37` mean; `26 CLEAN`, `9 MINOR_NUANCE`, `0 SUBSTANTIVE_ERROR`)—selection-conditioned after archiving `13` probes and rewriting `21` survivors against the certifying judge. **Spend scope:** `USD 30.93` (`USD 0.88`/certified essay; `224` searches = `20` V1 + `204` V2) covers blind Claude judging only—including `USD 1.28` for Claude `stage_b_recheck` inside V2's `USD 24.52`, excluding Gemini Stage B auditing, drafting, rewrites, and human time. **Limits:** Single `1×1` pair, no human historian ground truth, no repeat-run `pass^k`.

---

## Stage 4: Separate AI Red-Teaming From Human Judgment

* [ ] **Use skeptical LLM personas as brainstormers only—never pass/fail graders.** `[EXT]` *(Count `[HEURISTIC]`)*: Prompt `2–3` incentive-framed roles `[HEURISTIC]` for missed objections; never gate shipping on simulated approval (social sycophancy `[EXT]`).
* [ ] **Prioritize verified information density over microtargeting.** `[EXT]`: Lead with stakes, concrete verified evidence, strongest counter-arguments, and falsification triggers.
* [ ] **Judge voice via human editing friction.** `[EXT]`: Heavy editorial cuts on floor-passing drafts signal drafting or Goodharting flaws, not a missing LLM style judge.
* [ ] **Validate persuasion on target humans.** `[EXT]` *(Batch `[HEURISTIC]`)*: Test small batches with `2–5` stakeholders `[HEURISTIC]` or real decisions; reserve PPI / Alt-Test (`≥3` human raters) for statistically justifying automated replacement at scale `[EXT]`.

---

## Stage 5: Production CI Regression & Reliability

*Skip rule `[HEURISTIC]`:* **Exempt one-off briefs from CI regression and `pass^k`**—keep only end-state artifact checks and provenance logs.

* [ ] **Separate Capability Evals from Regression Evals.** `[EXT]`: Keep exploratory tasks apart from solved floor invariants targeting ~100% pass.
* [ ] **Track `pass@k` for drafting and `pass^k` for verification gates.** `[EXT]`: Require multi-trial consistency on high-stakes fact/compliance gates.
* [ ] **Grade end-state artifacts on disk, never agent self-reports.** `[REPO]`: Check rendered Markdown, arithmetic, links, schemas, and maps on committed files.
* [ ] **Pin model IDs, log immutable JSON provenance, and convert edits into canaries.** `[REPO]` *(Feedback `[EXT]`)*: Record `model_id`, rubric version, searches, and cost; re-run Gate 2 canaries on judge/prompt changes and turn recurring human cuts into negative canaries.

---

## Operational Realism Check: Where Two Tracks Diverge

Shared invariants (`USD 0` linters, defect-only patches, diagnostic craft, `R_max = 2–3`, end-state checks, JSON logs) apply to both tracks; rows show only divergences. *Repo departure:* we gated on composite `≥90` including craft, ran `4` recert rounds (`6` V2 evaluations each on archived `q1-c`, `q9-c`, `q10-b`), and set no pre-committed caps.

| Stage | Recommended for a Repo-Like Corpus | Private-Data Persuasive Brief *(Memo/RFC/Policy)* |
| :--- | :--- | :--- |
| **1. Grounding & Privacy** | **Mode 4:** Parametric-first + web oracle; variable depth `k_i`. | **Mode 1** (`<200k` Long Context) or **Mode 2** (Search + Compression); privacy clearance first. |
| **2. Pilot & Canaries** | `15–30` pilot outputs (or `12` baselines) + `~10–15%` canary probe `[HEURISTIC]`. | `3–5` prototypes line-by-line + micro-canary (`2–3` seeded errors + `1` prior memo) `[HEURISTIC]`. |
| **3. Stage A/B & Oracle** | Stage A `fact_gate` via web oracle + **Stage B ON** + archive. | Stage A `fact_gate` vs. **private source pack**, decoupled from framing + **Stage B OFF**. |
| **4. Humans & CI** | Domain-expert voice/accuracy review; canary re-runs on rubric edits. | `2–3` personas `[HEURISTIC]`, editor **editing friction**, `2–5` stakeholders `[HEURISTIC]`; **one-offs skip CI/`pass^k`**. |

---

*Full citations live in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) and [PAPER.md](PAPER.md).*
