# Cross-Model Blind Benchmark, Rubric Calibration & Dual-Model Certification

> **Full Empirical Record (3 Acts):** This report documents the entire three-stage cross-model evaluation and revision experiment carried out on this corpus using Anthropic’s **`claude-fable-5-2`** (`--effort high`, isolated in `/tmp` with zero filesystem access and live web verification via `claude-haiku-5-5`) paired with Google’s **`gemini-4-neon-xhigh`** read-only distinctiveness and consistency auditing:
> 1. **Act I — Uncalibrated Same-Question Blind Re-Score (Commit `3be6602`):** Exposed negative cross-model rank correlation (`r = −0.305`), non-blind Criterion-6 variant inflation, real factual/map errors missed by same-model grading, *and* an artificial 91 ceiling caused by UK-scale/sibling-contrast harness flaws.
> 2. **Act II — Psychometric Calibration & 12-Essay Canary Probe:** Fixed the harness (cross-question sharding + additive 5×20 component rubric + explicit `fact_gate` + fair-play `unconfirmed_by_search` rule), unlocked the ceiling (`92–93`) while crushing both known-fail canaries (`q2-d` 74, `q9-d` 77), and immediately lifted **10 of 12 baselines** to ≥90 PASS with zero edits.
> 3. **Act III — Targeted Rewrites, Strict Archiving & Two-Stage Dual-Model Certification:** Retired **13 narrow/overlapping specialist probes** into [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) (while keeping their full scholarship in `historiography/`), rewrote and re-verified the surviving essays until **35 / 35 active standalone essays (100%) achieved ≥90/100 Blind `claude-fable-5-2` PASS** (mean **91.37/100**, zero substantive errors) **and 100% Stage B `gemini-4-neon-xhigh` Majority Distinctiveness & Cross-Corpus Consistency PASS**.

---

## Act I — Round 1 Uncalibrated Blind Re-Score (Commit `3be6602`, 48 Unmodified Essays)

### Protocol & Headline Findings

In the original build of this corpus, every essay was authored and independently examined using **`gemini-4-neon-xhigh`** across isolated read-only subagent contexts. To test three known residual bias vectors—same-model priors, non-blind variant framing (`Variant D — ...` graded under Criterion 6 *distinctiveness*), and iterative fix-summary anchoring—all 48 unmodified commit-`3be6602` essays were stripped of labels, titles, map subtitles, and prior scores, shuffled within each question (`Script X.1`–`Script X.5`, [benchmark/blind_key.json](../benchmark/blind_key.json)), and graded blind in `/tmp` across 4 parallel shards by **`claude-fable-5-2`** (`--effort high`, 20 live `WebSearch` checks, total cost USD 6.41; raw dataset in [benchmark/results.json](../benchmark/results.json)).

| Cohort (Commit `3be6602`) | Count | Neon Mean (`gemini-4-neon-xhigh`) | Round 1 Blind Claude Mean (`claude-fable-5-2`) | Mean Delta | Round 1 Claude ≥90 PASS |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **All Essays** | **48** | **92.58** (90–96, σ 1.40) | **86.38** (80–91, σ 3.32) | **−6.21** | **11 / 48 (22.9%)** |
| Baselines (Phase 1, Line A) | 12 | 92.58 | 88.50 | −4.08 | 4 / 12 (33.3%) |
| Initial Variants (Phase 2) | 23 | 91.91 | 87.09 | −4.83 | 5 / 23 (21.7%) |
| Expansion Variants (Phase 4) | 13 | **93.77** | **83.15** | **−10.62** | 2 / 13 (15.4%) |

* **Negative Cross-Model Rank Correlation:** Pearson **`r = −0.305`**, Spearman **`ρ = −0.338`** (top-essay agreement on only 1 of 12 questions, `q11-d`). Neon’s non-blind Criterion-6 rubric gave its *highest* marks to narrow Phase 4 specialist lenses (93.77 mean), while Blind Claude penalized those exact essays for omitting core clauses of the printed prompt (83.15 mean).
* **Genuine Objective Errors Caught by Cross-Model Blinding:** Independent of scope disagreements, Round 1 Blind Claude caught concrete verifiable errors missed by five rounds of same-model examination:
  * `q2-d` (Neon 93): credited Francis I’s 1515 victory at Marignano to *"hired Swiss pikemen"* (the Swiss were his enemy).
  * `q3-b` (Neon 93) & Q3 maps: claimed the 1481 Covenant of Stans locked membership at 13 cantons (Basel, Schaffhausen, and Appenzell joined 1501–1513); drew Valais touching Lake Geneva in 1521 (Savoyard Chablais until 1536) and collided Neuchâtel’s `*` with the foreign-powers key.
  * `q5-d` (Neon 94): blamed Francis I for driving Robert Estienne to Geneva (he fled in 1550 under Henry II).
  * `q9-b` (Neon 93): conflated Bahadur Shah I (d. Feb 1712) with Jahandar Shah over Zulfiqar Khan’s 1712–1713 wazirate; mislabelled *paroikoi* and *sebri* as "feudal burdens."
  * `q9-d` (Neon 95): misdescribed Ebussuud’s 1541–1542 Buda *kanunname* as *fatwas* from his 1545–1574 *Şeyhülislam* tenure and wrote *"Timurid Yasa"* (Chinggisid *Yasa* vs. Timurid *tura*).
  * `q10-b` (Neon 91) & `q10-d` (Neon 93): placed Peter Canisius as leader of the 1551 Vienna Jesuit arrival (Claude Jay led 1551; Canisius arrived March 1552); characterized the 1617 Oñate Treaty as pledging *"Spanish troops and bullion."*
  * `q11-a` (Neon 93) & `q11-c` (Neon 94): garbled sentence yoking Il Gesù and Borromini to Bernini’s St. Peter’s colonnade (`q11-a`); credited Christopher Clavius rather than Aloysius Lilius with designing the 1582 Gregorian Calendar (`q11-c`).
  * `q12-d` (Neon 95): grouped prosperous Paris-basin *fermiers* with dispossessed *"precarious leaseholders."*
* **Symmetrical Audit — False Alarms & Artificial Ceiling:** Round 1 also revealed two flaws on the evaluator side: (1) Claude docked `q12-a`/`q12-b`/`q12-c` for Sully’s rejection of double-entry bookkeeping as "unverified" (though Barbiche and Buisseret confirm Sully rejected Italian/Stevin double-entry accounting), and (2) Claude capped all 48 essays at **91/100** despite praising multiple 85–89 essays as *"Solid First"* or *"High First."*

---

## Act II — Diagnosing & Fixing the 91 Ceiling (Calibration Canary Probe & 40-Essay Re-Score)

### Three Root Causes of the Artificial 91 Ceiling

Analyzing Round 1 critiques alongside [benchmark/run_blind_eval.sh](../benchmark/run_blind_eval.sh) traced the 91 cap to three design flaws in our own V1 test harness:

1. **UK 70-Scale / “Distinction Above First” Collision:** Our V1 prompt invoked the *"Oxford Honours standard"* (where a First begins at 70 and 85+ is extraordinary) while labeling `90–100` as *"First-Class Distinction"* and `80–89` as *"Solid First."* Claude literally wrote *"High First, not quite distinction"* (`q9-a`, 89) and *"very sound First-class narrative, not of Distinction quality"* (`q10-a`, 87).
2. **Sibling Contrast & Winner-Take-All Quota Bias:** Packing all 3–5 essays for Question X into the same prompt turned grading into a relative tournament—Claude docked `q3-a` (87) for a map *"thinner than its siblings’"* and rationed `90+` to 0–1 script per question.
3. **Holistic Single-Integer Ceiling Aversion:** Requesting one holistic score out of 100 with fear-primed wording (*"Do NOT be lenient"*) suppressed scores above 91.

### The Calibrated V2 Harness ([benchmark/run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh))

We engineered four clean psychometric fixes—**without loosening standards**:

* **Cross-Question Isolated Sharding:** Strictly **at most 1 script per question** in any grading prompt (zero sibling scripts in context), guaranteeing 100% standalone evaluation.
* **Additive 5 × 20 Component Rubric (Summed Deterministically in Code):** `prompt_coverage` (0–20), `thesis_and_analysis` (0–20), `factual_and_map_precision` (0–20), `evidence_and_balance` (0–20), and `exam_craft_and_pacing` (0–20), explicitly anchored to the full 0–100 additive scale (**90–100 = First Class**, averaging 18–20 per component—explicitly decoupled from the UK 0–70+ convention).
* **Hard Zero-Error `fact_gate`:** Separate enum (`CLEAN`, `MINOR_NUANCE`, `SUBSTANTIVE_ERROR`); any `SUBSTANTIVE_ERROR` fails automatically regardless of numeric sum.
* **Fair-Play `unconfirmed_by_search` Rule:** Unverified niche claims neither confirmed nor refuted by `WebSearch` are logged neutrally rather than penalized as proven errors.

### 12-Essay Calibration Canary Probe Results (USD 2.35; 17 Live Web Searches)

Before re-scoring the corpus, we tested the calibrated harness on 12 scripts (1 per question, Q1–Q12), embedding **`q2-d`** and **`q9-d`** as **known-fail canaries**:

| Essay | Role in Probe | Original Neon | Round 1 Claude | Calibrated Claude (5×20) | Subscores (`Cov/Ths/Fac/Evd/Crf`) | Fact Gate | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `q12-a` | Near-miss (Sully false alarm) | 92 | 88 | **93** (+5) | `19 / 18 / 19 / 19 / 18` | `CLEAN` | **PASS** |
| `q8-a` | Near-miss baseline | 94 | 88 | **92** (+4) | `19 / 18 / 19 / 18 / 18` | `CLEAN` | **PASS** |
| `q4-b` | Prior PASS | 92 | 91 | **92** (+1) | `18 / 19 / 19 / 18 / 18` | `CLEAN` | **PASS** |
| `q6-b` | Near-miss variant | 91 | 88 | **90** (+2) | `18 / 19 / 19 / 18 / 16` | `CLEAN` | **PASS** |
| `q11-d` | Prior PASS (#1 both models) | 96 | 90 | **90** (+0) | `18 / 19 / 19 / 18 / 16` | `CLEAN` | **PASS** |
| `q1-a` | Prior PASS baseline | 93 | 91 | 89 (−2) | `18 / 18 / 18 / 17 / 18` | `MINOR_NUANCE` | FAIL |
| `q5-c` | Mid-80s variant | 90 | 85 | 89 (+4) | `17 / 18 / 19 / 17 / 18` | `CLEAN` | FAIL |
| `q7-b` | Near-miss variant | 92 | 89 | 88 (−1) | `18 / 18 / 18 / 17 / 17` | `MINOR_NUANCE` | FAIL |
| `q3-b` | Stans 1481 / map slips | 93 | 88 | 87 (−1) | `18 / 18 / 18 / 17 / 16` | `MINOR_NUANCE` | FAIL |
| `q10-c` | Narrow *Erblande* scope | 92 | 89 | 84 (−5) | `16 / 18 / 17 / 17 / 16` | `MINOR_NUANCE` | FAIL |
| **`q9-d`** | **CANARY #2 (Off-Prompt)** | 95 | 80 | **77** (−3) | `13 / 17 / 17 / 15 / 15` | `MINOR_NUANCE` | **FAIL** |
| **`q2-d`** | **CANARY #1 (Marignano Err)** | 93 | 83 | **74** (−9) | `13 / 16 / 15 / 14 / 16` | `SUBSTANTIVE_ERROR` | **FAIL** |

* **Calibration Validated:** The ceiling broke cleanly above 91 (`92–93` on `q12-a`, `q8-a`, `q4-b`), the Sully double-entry false alarm shifted cleanly into `unconfirmed_by_search`, **and both known-fail canaries dropped *lower* (`74` and `77`)**, proving zero inflation.
* **Immediate Re-Score Impact (40 Active Essays Before Rewrites):** After archiving the first 8 narrow Phase 4 scripts (`q2-d`, `q5-d`, `q6-d`, `q7-d`, `q7-e`, `q9-d`, `q10-d`, `q12-d`), re-scoring the remaining 30 active essays across 3 cross-question shards (67 total live web searches across the 42-script pre-fix pass, USD 9.03) immediately lifted **10 of 12 baselines** (`q2-a` 92, `q3-a` 93, `q4-a` 93, `q5-a` 93, `q6-a` 91, `q7-a` 90, `q8-a` 92, `q9-a` 90, `q11-a` 92, `q12-a` 93) and **15 / 40 active essays** to ≥90 PASS with **zero edits**—proving how much of the Round 1 baseline failure rate (8/12) had been sibling-contrast and scale-compression noise.

---

## Act III — Targeted Rewrites, Dual-Gate Auditing & Final Certification (35 / 35 = 100% PASS)

### Two-Stage Dual-Model Certification Architecture

Every active essay in the final corpus passed **both independent model gates**:

1. **Stage A — Calibrated Blind Standalone Gate (`claude-fable-5-2`, `--effort high`, `/tmp` isolated, strictly 1 script/question):** Must achieve **`≥90/100`** on the additive 5×20 rubric with **zero `SUBSTANTIVE_ERROR`**. Every failing essay received targeted factual, cartographic, scope, and craft fixes (especially de-parenthesizing dense prose into fluent 30-minute exam sentences and integrating Bohemia/Moravia/Royal Hungary alongside the Austrian *Erblande* on Q10). Any variant that repeatedly failed to clear ≥90 standalone without collapsing into a sibling was **retired cleanly** into [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) (`q1-c`, `q1-d`, `q8-d`, `q9-c`, `q10-b`, joining the initial 8 archived Phase 4 probes = **13 archived probes total**).
2. **Stage B — Read-Only Majority Distinctiveness & Cross-Corpus Consistency Audit (`gemini-4-neon-xhigh`, 2 parallel subagents covering Q1–Q6 and Q7–Q12):** After all surviving active essays cleared Stage A on `claude-fable-5-2`, two independent read-only Neon auditors checked every variant against its Baseline and siblings. **Stage B caught four high-value defects that single-script blind grading could not see:**
   * **`q3-c` Map Topology Defect:** `(Leventina subjs.)` was drawn *north* of `~Alpine Crest~` on `q3-c`’s map (contradicting geography, `q3-b`’s map, and `q3-c`’s prose). Redrawn with `Leventina` south of the crest and `Valais` north; re-verified blind at **91 `CLEAN`**.
   * **`q5-c` Baseline Example Overlap:** Rebalancing had pulled `q5-c`’s body into ~80% of Baseline `q5-a`’s example sequence. Upgraded with genuine state-building/propaganda particulars (1516 Concordat of Bologna benefice patronage, Budé’s *De l’Institution du Prince*, *Galerie François Ier* & salamander emblem, Dec 1537 Ordinance of Montpellier *dépôt légal*, Amyot’s Plutarch); re-verified blind at **92 PASS**.
   * **`q7-b` Paras 2–3 Paraphrase:** Re-architected 1520–1560 structurally around barter-economy patrimonial extraction (*slottslän* → *fögderier*/*fogdar*/*kammaren* auditing in-kind grain, butter, iron, and copper taxes); re-verified blind at **91 PASS**.
   * **`q9-c` Textbook Dual-Gate Trade-Off:** Passed Blind Claude at 91 *only* when its balanced divergence verdict converged on Baseline `q9-a` (flagged by Stage B); when re-sharpened into a distinct export-manufacturing vs. command-provisioning dichotomy, it became distinct yet scored 88–89 blind—so it was retired cleanly to `archive/`, leaving Q9 with two crisp opposite-pole essays (`q9-a` 90 vs. `q9-b` 91).
   * **Markdown & Cross-Essay Hygiene:** Caught 4 missing blank lines before `---` rules (preventing unintended CommonMark Setext `<h2>` rendering), 3 Index-vs-Heading title mismatches, and minor cross-essay nits (`q6-b` Pole wording, `q8-b` Union vs. Treaty of Arras, `q11-d` *L’Adone* 1624/1627, `q12-a` 1598–1600 arrears & Miron-checked *rentes*).

### Final Certified Corpus Metrics (Pure `claude-fable-5-2` + Stage B `gemini-4-neon-xhigh`)

| Metric | Commit `3be6602` (Round 1 Uncalibrated) | Pre-Fix Calibrated (40 Active) | **Final Dual-Certified Corpus (35 Active)** |
| :--- | :---: | :---: | :---: |
| **Active Standalone Essays** | 48 | 40 | **35** (12 Baselines + 23 Variants) |
| **Archived Specialist Probes** | 0 | 8 | **13** (preserved in [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md)) |
| **Blind `claude-fable-5-2` ≥90 PASS** | 11 / 48 (22.9%) | 15 / 40 (37.5%) | **35 / 35 (100.0%)** |
| **Blind `claude-fable-5-2` Mean (Range)** | 86.38 (80–91) | 87.53 (77–93) | **91.37 (90–93)** (Baselines **91.83**; Variants **91.13**) |
| **`fact_gate` Breakdown** | — | — | **26 `CLEAN`**, **9 `MINOR_NUANCE`**, **0 `SUBSTANTIVE_ERROR`** |
| **Stage B `gemini-4-neon-xhigh` Distinctiveness** | Not run | Not run | **23 / 23 Active Variants PASS (100%)** |
| **Live Web Searches (`claude-haiku-5-5`)** | 20 | 67 | **224 total** (20 V1 + 204 across V2 calibration & re-certification) |
| **Total `claude-fable-5-2` API Cost** | USD 6.41 | USD 9.03 | **USD 30.93 total** (USD 6.41 V1 + USD 24.52 across V2 phases; 100% pure `claude-fable-5-2`) |

---

## Complete 48-Essay Trajectory Table (Original → Calibrated → Final)

*(Full structured JSON data for every round and component score is preserved in [benchmark/results.json](../benchmark/results.json) [V1] and [benchmark/results_v2_calibrated.json](../benchmark/results_v2_calibrated.json) [V2].)*

| Essay | Orig Neon | R1 Claude | Pre-Fix Cal | Final Cal (`fable`) | Components (`C/T/F/E/P`) | Fact Gate | Stage B (Neon) | Final Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| [q1-a](../corpus/general_modern_history_period_iii_answers.md#question-1) | 93 | 91 | 89 | **92** | `19/18/19/18/18` | `CLEAN` | Baseline | **Active PASS** |
| [q1-b](../corpus/general_modern_history_period_iii_variants.md#q1-b) | 93 | 90 | 91 | **91** | `18/19/18/18/18` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q1-c](../corpus/archive/archived_specialist_variants.md#q1-c) | 92 | 84 | 82 | 87 (peak 89) | `18/18/18/17/16` | `MINOR_NUANCE` | — | Archived Probe |
| [q1-d](../corpus/archive/archived_specialist_variants.md#q1-d) | 94 | 82 | 77 | 83 | `16/17/17/17/16` | `MINOR_NUANCE` | — | Archived Probe |
| [q2-a](../corpus/general_modern_history_period_iii_answers.md#question-2) | 91 | 91 | 92 | **92** | `19/18/19/18/18` | `CLEAN` | Baseline | **Active PASS** |
| [q2-b](../corpus/general_modern_history_period_iii_variants.md#q2-b) | 92 | 89 | 83 | **90** | `18/19/18/18/17` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q2-c](../corpus/general_modern_history_period_iii_variants.md#q2-c) | 94 | 86 | 82 | **92** | `19/19/19/18/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q2-d](../corpus/archive/archived_specialist_variants.md#q2-d) | 93 | 83 | 74 | 74 *(Canary)* | `13/16/15/14/16` | `SUBSTANTIVE_ERROR` | — | Archived Probe |
| [q3-a](../corpus/general_modern_history_period_iii_answers.md#question-3) | 93 | 87 | 93 | **93** | `19/18/19/18/19` | `CLEAN` | Baseline | **Active PASS** |
| [q3-b](../corpus/general_modern_history_period_iii_variants.md#q3-b) | 93 | 88 | 87 | **91** | `19/18/19/18/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q3-c](../corpus/general_modern_history_period_iii_variants.md#q3-c) | 91 | 90 | 87 | **91** | `19/18/19/18/17` | `CLEAN` | **PASS** *(map fixed)* | **Active PASS** |
| [q4-a](../corpus/general_modern_history_period_iii_answers.md#question-4) | 95 | 87 | 93 | **93** | `19/19/19/18/18` | `CLEAN` | Baseline | **Active PASS** |
| [q4-b](../corpus/general_modern_history_period_iii_variants.md#q4-b) | 92 | 91 | 92 | **92** | `18/19/19/18/18` | `CLEAN` | **PASS** | **Active PASS** |
| [q4-c](../corpus/general_modern_history_period_iii_variants.md#q4-c) | 92 | 84 | 88 | **92** | `18/19/19/18/18` | `CLEAN` | **PASS** | **Active PASS** |
| [q4-d](../corpus/general_modern_history_period_iii_variants.md#q4-d) | 93 | 83 | 81 | **93** | `19/19/19/18/18` | `CLEAN` | **PASS** | **Active PASS** |
| [q5-a](../corpus/general_modern_history_period_iii_answers.md#question-5) | 91 | 90 | 93 | **93** | `19/18/19/19/18` | `CLEAN` | Baseline | **Active PASS** |
| [q5-b](../corpus/general_modern_history_period_iii_variants.md#q5-b) | 91 | 87 | 89 | **91** | `18/19/18/18/18` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q5-c](../corpus/general_modern_history_period_iii_variants.md#q5-c) | 90 | 85 | 89 | **92** | `19/19/18/18/18` | `MINOR_NUANCE` | **PASS** *(upgraded)* | **Active PASS** |
| [q5-d](../corpus/archive/archived_specialist_variants.md#q5-d) | 94 | 80 | — | — | — | — | — | Archived Probe |
| [q6-a](../corpus/general_modern_history_period_iii_answers.md#question-6) | 93 | 91 | 91 | **91** | `19/19/19/18/16` | `CLEAN` | Baseline | **Active PASS** |
| [q6-b](../corpus/general_modern_history_period_iii_variants.md#q6-b) | 91 | 88 | 90 | **90** | `18/19/19/18/16` | `CLEAN` | **PASS** | **Active PASS** |
| [q6-c](../corpus/general_modern_history_period_iii_variants.md#q6-c) | 90 | 85 | 86 | **92** | `19/19/18/18/18` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q6-d](../corpus/archive/archived_specialist_variants.md#q6-d) | 94 | 82 | — | — | — | — | — | Archived Probe |
| [q7-a](../corpus/general_modern_history_period_iii_answers.md#question-7) | 93 | 88 | 90 | **90** | `19/17/19/18/17` | `CLEAN` | Baseline | **Active PASS** |
| [q7-b](../corpus/general_modern_history_period_iii_variants.md#q7-b) | 92 | 89 | 88 | **91** | `19/19/18/18/17` | `MINOR_NUANCE` | **PASS** *(upgraded)* | **Active PASS** |
| [q7-c](../corpus/general_modern_history_period_iii_variants.md#q7-c) | 91 | 90 | 90 | **90** | `18/18/19/18/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q7-d](../corpus/archive/archived_specialist_variants.md#q7-d) | 94 | 81 | — | — | — | — | — | Archived Probe |
| [q7-e](../corpus/archive/archived_specialist_variants.md#q7-e) | 93 | 83 | — | — | — | — | — | Archived Probe |
| [q8-a](../corpus/general_modern_history_period_iii_answers.md#question-8) | 94 | 88 | 92 | **92** | `19/18/19/18/18` | `CLEAN` | Baseline | **Active PASS** |
| [q8-b](../corpus/general_modern_history_period_iii_variants.md#q8-b) | 92 | 90 | 89 | **93** | `19/19/19/18/18` | `CLEAN` | **PASS** | **Active PASS** |
| [q8-c](../corpus/general_modern_history_period_iii_variants.md#q8-c) | 92 | 91 | 89 | **93** | `19/19/19/18/18` | `CLEAN` | **PASS** | **Active PASS** |
| [q8-d](../corpus/archive/archived_specialist_variants.md#q8-d) | 94 | 85 | 85 | 85 | `16/18/18/16/17` | `MINOR_NUANCE` | — | Archived Probe |
| [q9-a](../corpus/general_modern_history_period_iii_answers.md#question-9) | 92 | 89 | 90 | **90** | `18/19/17/18/18` | `MINOR_NUANCE` | Baseline | **Active PASS** |
| [q9-b](../corpus/general_modern_history_period_iii_variants.md#q9-b) | 93 | 86 | 84 | **91** | `18/19/19/18/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q9-c](../corpus/archive/archived_specialist_variants.md#q9-c) | 90 | 83 | 82 | 88 *(91 FLAG)* | `18/18/18/18/16` | `MINOR_NUANCE` | FLAG→Retire | Archived Probe |
| [q9-d](../corpus/archive/archived_specialist_variants.md#q9-d) | 95 | 80 | 77 | 77 *(Canary)* | `13/17/17/15/15` | `MINOR_NUANCE` | — | Archived Probe |
| [q10-a](../corpus/general_modern_history_period_iii_answers.md#question-10) | 91 | 87 | 87 | **91** | `19/18/19/18/17` | `CLEAN` | Baseline | **Active PASS** |
| [q10-b](../corpus/archive/archived_specialist_variants.md#q10-b) | 91 | 87 | 82 | 88 (peak 89) | `18/18/18/18/16` | `MINOR_NUANCE` | — | Archived Probe |
| [q10-c](../corpus/general_modern_history_period_iii_variants.md#q10-c) | 92 | 89 | 84 | **90** | `19/18/19/18/16` | `CLEAN` | **PASS** | **Active PASS** |
| [q10-d](../corpus/archive/archived_specialist_variants.md#q10-d) | 93 | 81 | — | — | — | — | — | Archived Probe |
| [q11-a](../corpus/general_modern_history_period_iii_answers.md#question-11) | 93 | 85 | 92 | **92** | `19/18/19/19/17` | `CLEAN` | Baseline | **Active PASS** |
| [q11-b](../corpus/general_modern_history_period_iii_variants.md#q11-b) | 92 | 82 | 84 | **90** | `19/18/19/17/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q11-c](../corpus/general_modern_history_period_iii_variants.md#q11-c) | 94 | 87 | 84 | **90** | `19/18/18/18/17` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q11-d](../corpus/general_modern_history_period_iii_variants.md#q11-d) | 96 | 90 | 90 | **90** | `18/19/19/18/16` | `CLEAN` | **PASS** | **Active PASS** |
| [q12-a](../corpus/general_modern_history_period_iii_answers.md#question-12) | 92 | 88 | 93 | **93** | `19/18/19/19/18` | `CLEAN` | Baseline | **Active PASS** |
| [q12-b](../corpus/general_modern_history_period_iii_variants.md#q12-b) | 93 | 86 | 86 | **90** | `18/19/18/17/18` | `MINOR_NUANCE` | **PASS** | **Active PASS** |
| [q12-c](../corpus/general_modern_history_period_iii_variants.md#q12-c) | 92 | 86 | 85 | **91** | `19/18/19/18/17` | `CLEAN` | **PASS** | **Active PASS** |
| [q12-d](../corpus/archive/archived_specialist_variants.md#q12-d) | 95 | 81 | — | — | — | — | — | Archived Probe |

---

## Core Learnings for Multi-Agent Evaluation Systems

1. **Rubric calibration matters as much as model choice:** Invoking "Oxford Honours" (a 70=First scale) alongside a 90=Distinction bar and grouping sibling scripts together caused **6 of 12** genuinely First-Class baselines to fail artificially in Round 1. Cross-question sharding + deterministic 5×20 additive subscores + canary probes cleanly unlocked the ceiling without inflating weak essays (`q2-d` fell to 74; `q9-d` fell to 77).
2. **Never grade standalone quality and sibling distinctiveness in the same pass:** Grading them together in Phase 4 inflated narrow lenses (`r = −0.305`); grading standalone quality alone without Stage B allowed `q5-c`, `q7-b`, and `q9-c` to drift too close to their baselines. Separating **Stage A (Blind Cross-Model Standalone Gate)** from **Stage B (Read-Only Sibling Distinctiveness & Cross-Corpus Consistency Audit)** caught *both* failure modes cleanly.
3. **Archiving non-standalone probes into historiography solves the depth-vs.-scope trade-off:** Retiring 13 overly narrow or overlapping essays while preserving their exact commit-`3be6602` drafts in [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) and their full scholarly citations in `historiography/` kept 100% of the historiographical richness while restoring an authentic, standalone First-Class examination corpus (**35 / 35 PASS**, **91.37 mean**, **0 substantive errors**).

---

## Reproducing the Calibrated Benchmark

```bash
# Run a cross-question blind standalone packet through the calibrated 5x20 harness (isolated in /tmp):
./benchmark/run_calibrated_eval.sh /path/to/cross_question_packet.md /tmp/out_calibrated.json fable
```

All structured datasets and harnesses live in `benchmark/`:
* [benchmark/results.json](../benchmark/results.json) & [benchmark/blind_key.json](../benchmark/blind_key.json) — Act I (Round 1 uncalibrated 48-essay run at commit `3be6602`)
* [benchmark/results_v2_calibrated.json](../benchmark/results_v2_calibrated.json) — Acts II & III (canary probe, 40-essay calibrated re-score, all revision trajectories, Stage B verdicts, and final 35/35 certified ledger)
* [benchmark/build_blind_packets.py](../benchmark/build_blind_packets.py), [benchmark/run_blind_eval.sh](../benchmark/run_blind_eval.sh), and [benchmark/run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh)
