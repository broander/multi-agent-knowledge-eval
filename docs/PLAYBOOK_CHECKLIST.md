# Operational Playbook: AI Knowledge Synthesis & Persuasive Generation

An executable checklist for building accurate AI synthesis and high-trust deliverables, grounded in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) and [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md).

> **Scope & Honesty Note:** This playbook combines three sources without blurring them: patterns directly exercised in our 12-question, 48-essay history testbed (`gemini-4-neon` [xhigh] authoring × `claude-fable-5-2` blind judging, no human panel or repeat-run `pass^k`), external research/production findings cited in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md), and practical operational rules of thumb (noted plainly where unvalidated).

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

* [ ] **Lock bounds, variable depth, and stop-loss caps:** Fix length and artifact limits upfront, and let topic pluralism set branch depth `k_i` (`k = 2–4` worked in our corpus). Pre-commit a budget ceiling `B_max` (for reference, our run spent `USD 0.88`/certified essay on blind judging alone) and a retry cap (`R_max = 2–3` is a practical rule of thumb we did not enforce pre-run); at `R_max`, archive or escalate to a human.
* [ ] **Define decision rules, binary bans, falsification triggers, and privacy boundaries:** Before running any external judge, list forbidden claims, evidence that would flip the recommendation, and vendor privacy clearance. If cross-vendor clearance is denied, fall back to a separate model/prompt within the approved vendor plus human fact-checking.
* [ ] **Select one primary grounding mode per source class** *(real briefs often combine private documents with public knowledge)*:

| Corpus Geometry | Grounding Mode | Guardrail | Basis |
| :--- | :--- | :--- | :--- |
| **1. Bounded (<200k tokens)** | Direct Long Context | Skip chunkers and vector DBs; verify key figures deterministically. | External practice |
| **2. Private / dynamic / huge** | Search + Isolated Compression *(STORM / Co-STORM / Anthropic)* | Filter SEO content farms; multi-agent search runs ~15× chat tokens—cap recursion/tokens and isolate state against context clutter. | External research |
| **3. Static huge archive** | GraphRAG | High indexing cost; smooths outlier detail. | External research |
| **4. Broad public knowledge** | Parametric-First + Post-Hoc Oracle | Target live lookup at dates, names, maps, and citations. | Tested here |

---

## Stage 2: Minimal Workflow, Pilot & Manual Coding

* [ ] **Ship the simplest deterministic workflow first:** Skip agent hierarchies and automated judges until a single prompt works reliably; on multi-perspective corpora, draft baselines first (as we did here).
* [ ] **Run a pilot and read raw outputs yourself:** Read `15–30` corpus outputs (`30–100` at high volume, per external eval practice) or all `12` baselines as we did here; on a single brief, inspect `3–5` prototypes line-by-line (skip corpus clustering). Never delegate initial error discovery to LLM summaries.
* [ ] **Code defects into `4–8` localized failure modes:** Evaluators inevitably refine criteria while reading real outputs (*criteria drift*). Open/axial-code pilot outputs—or list recurring prototype defects on a single brief—and gate observed failures rather than generic "coherence."
* [ ] **Prune narrow lenses at the outline stage:** Unscreened expansion variants in our run scored highest same-family (`93.85`) yet worst blind cross-family (`83.23`), sending **10/13 (`76.9%`)** to [archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md).

---

## Stage 3: Narrow Automated Floor Gates

*Definitions:* **Stage A** is a blind standalone judge; **Stage B** is an optional side-by-side diversity audit for multi-variant corpora only.

*Anti-Goodhart note:* In our run, `exam_craft_and_pacing` was already lowest pre-revision (`17.1` across the 10 active canaries) and finished lowest (`17.43`; `17.50` unedited `n = 14` vs. `17.38` rewritten `n = 21`—a `0.12` gap), while `10/35` certified scripts sat on the `90` bar (`10/9/9/7` distribution). While that is consistent with—not proof of—threshold-chasing, external eval practice favors gating on `fact_gate` and hard defect floors while reporting craft diagnostically.

* [ ] **Gate 1—Run `USD 0` deterministic linters first:** Check length bounds, maps/tables, relative links, arithmetic, JSON schemas, and blank lines before `---` dividers before spending judge tokens (we ran word-count and schema checks, and unified pre-flight linting after catching `4` late `---` issues). Optionally add lightweight stylometric checks for clichés or repetition.
* [ ] **Gate 2—Calibrate an isolated cross-family Stage A judge via canaries *before* editing:**
  * *Isolate & shard:* Run stateless `/tmp` judging with zero repo access, strip metadata and prior scores, shard cross-question (`≤1` script/prompt/call, exercised here), and enforce vendor privacy boundaries.
  * *Corpus probe:* Score known-good and known-flawed canaries before touching drafts (`12/48 = 25%`, `USD 2.35`, `17` searches here; `~10–15%` is a sensible rule of thumb on larger corpora).
  * *Single-brief micro-canary (rule of thumb):* Seed `2–3` known errors into a copy of the brief (negative controls) alongside `1` human-approved prior memo (positive control).
  * *What our canary probe caught:* Same-family grading passed `48/48` vs. blind V1 `11/48` (`r = −0.305`; V1 ceiling `91`). In the 12-essay canary probe, `5/12` scored `90–93`, `5/12` scored `84–89` (`q1-a` 89, `q5-c` 89, `q7-b` 88, `q3-b` 87, `q10-c` 84), and both known-flawed controls fell (`q2-d` `83 → 74` `SUBSTANTIVE_ERROR`, `q9-d` `80 → 77`). The full V2 pre-fix sweep (`42` scripts, `USD 9.03`, `67` searches) lifted baselines `4/12 → 10/12` while initial variants stayed flat (`5/23 → 4/23`); see [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md).
* [ ] **Gate 3 (Stage A)—Enforce oracle `fact_gate`, neutral `unconfirmed_by_search`, and decoupled framing:**
  * Auto-fail `SUBSTANTIVE_ERROR` and log inconclusive lookups neutrally (`unconfirmed_by_search`, exercised here). On private briefs, check `fact_gate` against the **private source pack**, not public web search.
  * Decouple factual grounding from persuasive framing—persuasion pressure systematically lowers factual accuracy (Hackenburg et al., *Science*, 2025; untested here). Audit atomic claims, counter-evidence, and epistemic certainty separately, and forbid framing passes from introducing unverified claims.
* [ ] **Gate 4 (Stage B)—Run side-by-side diversity auditing *only* on multi-variant corpora:** Skip on baselines and single briefs. In our run, Stage B caught baseline convergence (`q5-c`, `q7-b`), an irreconcilable Stage A/B trade-off (`q9-c`), a Stage A map-inversion miss (`q3-c`), and `4` `---` traps. *Limitation:* our Stage B ran on the authoring family (`gemini-4-neon`), not an independent vendor.
* [ ] **Keep judges isolated (no unconstrained Multi-Agent Debate):** External research shows peer debate collapses under sycophancy; keep verification passes independent rather than letting agents debate each other to consensus.
* [ ] **Enforce defect-only rewrites, stop-loss caps, and clean archiving:** Pass verified defects only and cap retries at `R_max = 2–3` (a hindsight rule of thumb—our run archived `13` probes across four waves: `6` post-V1, `2` negative canaries, `2` after Round 1, and `3` [`q1-c`, `q9-c`, `q10-b`] after `6` V2 evaluations each). Preserve retired drafts verbatim rather than deleting them.

> **What this run produced:** **Result:** `35/35` active survivors certified (`91.37` mean; `26 CLEAN`, `9 MINOR_NUANCE`, `0 SUBSTANTIVE_ERROR`)—selection-conditioned after archiving `13` probes and rewriting `21` survivors against the certifying judge. **Spend scope:** `USD 30.93` (`USD 0.88`/certified essay; `224` searches = `20` V1 + `204` V2) covers blind Claude judging only—including `USD 1.28` for Claude `stage_b_recheck` inside V2's `USD 24.52`, excluding Gemini Stage B auditing, authoring, rewrites, and human time. **Limits:** Single `1×1` model pair, no human historian ground truth, and no repeat-run `pass^k`.

---

## Stage 4: Separate AI Red-Teaming From Human Judgment

*(This entire stage draws on external research and operational practice—none of these steps were run in our history testbed.)*

* [ ] **Use skeptical LLM personas as brainstormers only—never pass/fail graders:** Prompt `2–3` incentive-framed roles (a practical heuristic) to surface blind spots and counter-arguments, but never gate shipping on simulated approval (LLMs exhibit social sycophancy).
* [ ] **Prioritize verified information density over microtargeting:** Lead with concrete stakes, verified evidence, the strongest counter-arguments, and explicit falsification triggers.
* [ ] **Judge voice via human editing friction:** Heavy editorial cuts on floor-passing drafts point to a drafting or Goodharting flaw, not a missing LLM style judge.
* [ ] **Validate persuasion on target humans:** Test small batches with `2–5` real stakeholders or live decisions; reserve formal human-replacement tests like PPI or Alt-Test (`≥3` human raters) for statistically justifying automation at scale.

---

## Stage 5: Production CI Regression & Reliability

*Skip rule:* **Exempt one-off briefs from CI regression and `pass^k`**—keep only end-state artifact checks and provenance logs.

* [ ] **Separate Capability Evals from Regression Evals** *(external best practice)*: Keep exploratory tasks apart from solved floor invariants targeting ~100% pass.
* [ ] **Track `pass@k` for drafting and `pass^k` for verification gates** *(external best practice)*: Require multi-trial consistency on high-stakes fact or compliance gates.
* [ ] **Grade end-state artifacts on disk, never agent self-reports** *(tested here)*: Verify rendered Markdown, arithmetic, links, schemas, and maps directly on committed files.
* [ ] **Pin model IDs, log immutable JSON provenance, and convert edits into canaries:** Record `model_id`, rubric version, searches, and cost (tested here); re-run Gate 2 canaries on judge or prompt changes and turn recurring human editorial cuts into new negative canaries (recommended external practice).

---

## Operational Realism Check: Where Two Tracks Diverge

Shared invariants (`USD 0` linters, defect-only patches, diagnostic craft, `R_max = 2–3`, end-state checks, JSON logs) apply to both tracks; the table below lists only where they diverge. *How our run differed:* we gated on composite `≥90` including craft, ran `4` recert rounds (`6` V2 evaluations each on archived `q1-c`, `q9-c`, `q10-b`), and set no pre-committed caps.

| Stage | Recommended for a Repo-Like Corpus | Private-Data Persuasive Brief *(Memo / RFC / Policy)* |
| :--- | :--- | :--- |
| **1. Grounding & Privacy** | **Mode 4:** Parametric-first + web oracle; variable depth `k_i`. | **Mode 1** (`<200k` Long Context) or **Mode 2** (Search + Compression); privacy clearance first. |
| **2. Pilot & Canaries** | `15–30` pilot outputs (or `12` baselines) + `~10–15%` canary probe *(sizing rule of thumb)*. | `3–5` prototypes line-by-line + micro-canary (`2–3` seeded errors + `1` prior memo) *(rule of thumb)*. |
| **3. Stage A/B & Oracle** | Stage A `fact_gate` via web oracle + **Stage B ON** + archive. | Stage A `fact_gate` vs. **private source pack**, decoupled from framing + **Stage B OFF**. |
| **4. Humans & CI** | Domain-expert voice/accuracy review; canary re-runs on rubric edits. | `2–3` red-team personas, editor **editing friction**, `2–5` stakeholders; **one-offs skip CI / `pass^k`**. |

---

*Full citations live in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) and [PAPER.md](PAPER.md).*
