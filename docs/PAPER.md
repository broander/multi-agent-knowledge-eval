# Cross-Model Rubric Calibration, Dual-Gate Auditing, and a Six-Gate Content-CI Architecture

**Applied AI Research Technical Report** · **Testbed:** *British Civil Service Open Competitive Examination — General Modern History (1.), Period III (A.D. 1521–1715)*
**Artifacts:** [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md) · [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md) · [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md) · [results.json](../benchmark/results.json) · [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json)

---

## Abstract

We audited a 48-essay, 12-question history exam corpus passed at 100% (48/48 ≥90; mean 92.58, range 90–96) by same-family agents (`gemini-4-neon-xhigh`). Isolated blind cross-family re-scoring (`claude-fable-5-2`, search via `claude-haiku-5-5`) yielded a negative pooled correlation (`r = −0.305`, 95% CI `[−0.542, −0.023]` ignoring prompt/cohort nesting, driven largely by a Phase 4 cohort shift), 1/12 (8.3%) top-essay agreement, and 11/48 (22.9%) passing. Critique reading separated factual/scope flaws from a 91/100 ceiling attributed to scale collision, sibling contrast, and holistic compression. Applying four V2 harness changes jointly (no ablation)—cross-question sharding (`≤1` script/prompt/call), a code-summed `5 × 20` rubric, a tool-verified `fact_gate`, and an `unconfirmed_by_search` buffer—passed a 12-essay canary validation (unlocking 93 while two negative controls fell to 74 and 77) and lifted 10/12 baselines unedited across the full 42-essay pre-fix sweep. Pairing blind Stage A with sibling-aware Stage B (run on `gemini-4-neon-xhigh`) and archiving 13 probes yielded 35/35 selection-conditioned survivors clearing both stages (mean 91.37, range 90–93, 0 judge-reported substantive errors; USD 30.93 blind-judging spend, 224 searches, USD 0.88/certified essay). We generalize this into a Six-Gate Content-CI Architecture bounded by [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md).

---

## 1. Introduction & Research Questions

Multi-perspective reference corpora—policy briefs, architecture records, legal memos, and study guides—combine interpretive pluralism with hard factual ground truth (dates, treaties, maps, citations). Agentic pipelines face four failure modes: intra-family blind spots, cross-family harness miscalibration, the Convergence Trap (blind rewrites pulling variants toward baselines), and unbounded revision loops under length caps.

* **RQ1:** How strongly do same-family marks diverge from isolated, search-grounded blind cross-family scores?
* **RQ2:** Can rubric redesign and canary calibration clear ceiling artifacts without inflating weak scripts?
* **RQ3:** How can triage, stop-loss caps, and dual-gate checks unify into Content-CI without over-engineering simple workflows?

---

## 2. Related Literature

Three streams directly govern what we built or contrasted:

* **Criteria Drift, Self-Preference Bias & Judge Calibration:** Shankar et al. (ACM UIST 2024) documented criteria drift—evaluators refine criteria while reading outputs—and Shankar & Husain (O'Reilly, 2026) ground evals in open/axial coding. Panickssery, Bowman, & Feng (NeurIPS 2024) quantified self-preference bias (SPB); Pombal, Rei, & Martins (preprint, 2026, `arXiv:2604.06996`) found SPB persists under rubrics and heightens on negative rubrics (making separate-pass isolation a candidate test, not a proven cure). JudgeBench (Tan et al., ICLR 2025, `arXiv:2410.12784`)—an objective-correctness benchmark of 350 GPT-4o and 270 Claude pairs for judge models—showed frontier judges miss subtle errors, motivating canary checks.
* **Factual Verification & Grounding Geometry:** Verification evolved from static checks (FActScore, Min et al., EMNLP 2023) to live search auditing (SAFE / LongFact, Wei et al., NeurIPS 2024). VeriScore (Song, Kim, & Iyyer, Findings of EMNLP 2024) penalized only verifiable claims, paralleling our `unconfirmed_by_search` buffer. Contrasting with our public-knowledge regime, external-corpus synthesis pairs perspective outlines with question-driven retrieval (STORM, Shao et al., NAACL 2024; Co-STORM, Jiang et al., EMNLP 2024), while Anthropic Engineering (June 13, 2025) frames multi-agent research as compression (~15× chat tokens) exposed to SEO bias; unpruned long-context accumulation separately risks clutter and dilution.
* **Minimal Workflows, Archives & Debate Failure Modes:** Anthropic Engineering (*Building Effective Agents*, Dec 2024; *Demystifying Evals for AI Agents*, Jan 2026) favors minimal workflows, artifact-level grading, separating Capability from Regression Evals, and multi-trial tracking (`pass@k` vs. `pass^k`). QDAIF (Bradley et al., ICLR 2024, `arXiv:2310.13032`) adapted MAP-Elites archives to text, loosely informing our active/archive split. Work showing unconstrained Multi-Agent Debate degrades accuracy via sycophancy and disagreement collapse (Yao et al., preprint, 2025, `arXiv:2509.23055`) or stronger models yielding to weaker peers (Wynn, Satija, & Hadfield, ICML 2025 MAS Workshop, `arXiv:2509.05396`) motivates isolated blind judging.

---

## 3. Testbed & Initial Corpus Generation

Our testbed is a photographed British Civil Service Examination paper (*General Modern History (1.), Period III.—A.D. 1521–1715*, shared on X by `@henrydodds`; 12 prompts spanning early modern Europe and Ottoman–Mughal empires, from which candidates answer 6 in a 3-hour sitting). Essays follow 30-minute budgets (~450–680 prose words; Question 3 adds a 1521 Swiss ASCII map—certified Q3 scripts run 440, 445, and 432 words). Read-only `gemini-4-neon-xhigh` subagents authored 48 commit-`3be6602` essays plus 12 historiography guides across Baselines (P1, `n = 12`), Initial Variants (P2, `n = 23`), and Expansion Variants (P4, `n = 13`). Same-family grading (visible labels plus a distinctiveness criterion) passed all 48 at ≥90/100 (SD 1.40; Table 1).

---

## 4. Evaluation Methodology

Blind judging ran on `claude-fable-5-2` (`--effort high`) with live `WebSearch` on `claude-haiku-5-5`:

* **Act I — Uncalibrated Blind Audit (V1):** Using [build_blind_packets.py](../benchmark/build_blind_packets.py) and [run_blind_eval.sh](../benchmark/run_blind_eval.sh), we graded all 48 commit-`3be6602` essays in isolated `/tmp` stateless CLI calls (zero filesystem access), stripping labels/scores/map subtitles and shuffling per prompt across four shards (`Q1–Q3` through `Q10–Q12`, each holding 11–13 scripts with 3–5 siblings per prompt).
* **Act II — Post-V1 Pruning, Calibration & Pre-Fix Re-Scoring (V2):** Act I critiques exposed a 91/100 ceiling attributed to UK 70-point Honours conventions colliding with 90 = Distinction, listwise sibling contrast across 3–5 siblings per prompt, and holistic ceiling aversion. No ablation was run; four changes in [run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh) were applied jointly: (1) cross-question sharding (`≤1` script/prompt/call); (2) a code-summed `5 × 20` rubric (§5.3, decoupled from UK 70-point grading); (3) a hard `fact_gate` (`CLEAN`/`MINOR_NUANCE`/`SUBSTANTIVE_ERROR`, auto-failing substantive errors); and (4) an `unconfirmed_by_search` buffer. Before V2, we archived 8 P4 probes on V1 evidence—6 skipped V2, while 2 (`q2-d`, `q9-d`) served exclusively as negative controls. We ran V2 on a 12-essay canary probe (with both controls), then re-scored the remaining 30 active scripts pre-fix (42 pre-fix evals: 40 active + 2 controls).
* **Act III — Revision, Stage B Audit & Archiving:** Failing active scripts entered 4 main rewrite rounds (`r1`–`r4`), a 4-script Round-2b split re-run (`recert_r2b`), and post-Stage-B re-checks (`stage_b_recheck`, `q9c_final`). Two parallel read-only `gemini-4-neon-xhigh` auditors ran Stage B sibling comparison. Five more probes retired after Round 1 or 6 V2 evals (§5.5)—13 archived total in [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md), citations kept in `historiography/`.

---

## 5. Empirical Results

### 5.1 Intra-Family vs. Cross-Family Divergence (RQ1)

Table 1 tracks all cohorts from commit `3be6602` through Dual-Gate certification ([results.json](../benchmark/results.json), [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json)):

| Cohort | Init `n` | Neon | V1 Claude | Delta | V1 ≥90 Pass | Pre-Fix V2 Pass (Active)* | Final `n` | Archived (%) | Final Mean |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baselines (P1)** | 12 | 92.58 | 88.50 | −4.08 | 4/12 (33.3%) | **10/12 (83.3%)** | **12** | 0 (0.0%) | **91.83** |
| **Initial Variants (P2)** | 23 | 91.87 | 87.04 | −4.83 | 5/23 (21.7%) | 4/23 (17.4%) | **20** | 3 (13.0%) | **91.00** |
| **Expansion Variants (P4)** | 13 | **93.85** | **83.23** | **−10.62** | 2/13 (15.4%) | 1/5 (20.0%) | **3** | **10 (76.9%)** | **92.00** |
| **Overall Corpus** | **48** | **92.58** | **86.38** | **−6.21** | **11/48 (22.9%)** | **15/40 (37.5%)** | **35** | **13 (27.1%)** | **91.37** |

*\*40 active candidates scored pre-fix (15/40, 37.5%). Adding the 2 archived negative controls (`q2-d` = 74, `q9-d` = 77) yields 15/42 (35.7%) across all 42 pre-fix V2 evals (1/7 = 14.3% of V2-scored P4 probes); 6 archived P4 probes skipped V2.*

1. **Negative Pooled Correlation Driven by Phase 4 Shift:** Across all 48 scripts (same-family 90–96, range-restricted SD 1.40), pooled correlation was negative (`r = −0.305`, naive 95% CI `[−0.542, −0.023]`, `ρ = −0.338`; 1/12 top-essay agreement). Within-cohort Pearson `r` was Baselines (`n = 12`): `−0.323`; Initial Variants (`n = 23`): `+0.146`; Expansion Variants (`n = 13`): `−0.101`—none distinguishable from zero at `n = 12–23`, showing the negative sign is largely a between-cohort Phase 4 shift rather than uniform inverse ranking within cohorts.
2. **Specialist Gap-Filler Trap:** Under visible distinctiveness scoring, Phase 4 scored highest same-family yet worst blind (Table 1); only `q4-d` (93), `q8-c` (93), and `q11-d` (90) survived.
3. **Judge-Flagged Errors Caught Blind (Unadjudicated):** Blind search flagged seven errors missed same-family: Marignano troops (`q2-d`), Stans 1481 / Savoyard Chablais (`q3-b`), Robert Estienne's flight (`q5-d`), Zulfiqar Khan (`q9-b`), Clavius vs. Lilius (`q11-c`), Borromini/Bernini (`q11-a`), and Paris-basin *fermiers* (`q12-d`).

### 5.2 Canary Probe: Ceiling Unlocked; Two Negative Controls Stayed Below Bar

To test RQ2, we ran V2 on a 12-essay canary probe (1/question; 17 searches, USD 2.35) embedding `q2-d` and `q9-d` as negative controls ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)):

| Essay | Role | Neon | V1 | V2 (Δ) | Subscores (`C/T/F/E/P`) | Gate & Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `q12-a` | Near-miss (unconfirmed Sully claim) | 92 | 88 | **93** (+5) | `19/18/19/19/18` | `CLEAN` **PASS** |
| `q8-a` | Near-miss baseline | 94 | 88 | **92** (+4) | `19/18/19/18/18` | `CLEAN` **PASS** |
| `q4-b` | Prior PASS | 92 | 91 | **92** (+1) | `18/19/19/18/18` | `CLEAN` **PASS** |
| `q6-b` | Near-miss variant | 91 | 88 | **90** (+2) | `18/19/19/18/16` | `CLEAN` **PASS** |
| `q11-d` | Prior PASS (#1 both) | 96 | 90 | **90** (+0) | `18/19/19/18/16` | `CLEAN` **PASS** |
| `q1-a` | Prior PASS baseline | 93 | 91 | 89 (−2) | `18/18/18/17/18` | `MINOR_NUANCE` FAIL |
| `q5-c` | Mid-80s variant | 90 | 85 | 89 (+4) | `17/18/19/17/18` | `CLEAN` FAIL |
| `q7-b` | Near-miss variant | 92 | 89 | 88 (−1) | `18/18/18/17/17` | `MINOR_NUANCE` FAIL |
| `q3-b` | Stans 1481 / map slips | 93 | 88 | 87 (−1) | `18/18/18/17/16` | `MINOR_NUANCE` FAIL |
| `q10-c` | Narrow *Erblande* | 92 | 89 | 84 (−5) | `16/18/17/17/16` | `MINOR_NUANCE` FAIL |
| **`q9-d`** | **Control #2 (off-prompt)** | 95 | 80 | **77** (−3) | `13/17/17/15/15` | `MINOR_NUANCE` **FAIL** |
| **`q2-d`** | **Control #1 (Marignano)** | 93 | 83 | **74** (−9) | `13/16/15/14/16` | `SUBSTANTIVE_ERROR` **FAIL** |

Three anchors cleared 91 (`q12-a` 93, `q8-a` 92, `q4-b` 92; the unverified Sully claim shifted to `unconfirmed_by_search`), while both controls fell below V1 (`q2-d` 74, `q9-d` 77). Paired with Table 1's full pre-fix sweep—lifting 10/12 baselines unedited while keeping narrow variants low—this result is **consistent with ceiling removal; leniency is not excluded**: both controls were selected from the same judge's lowest V1 scores (80 and 83), and `n = 2` controls in one trial without a blinded human panel cannot separate ceiling relief from leniency toward broad baselines.

### 5.3 Selection-Conditioned Certified Corpus & Craft Bottleneck

All 35 active survivors (selection-conditioned survivorship) cleared Stage A (10/35 at 90; 26 `CLEAN`, 9 `MINOR_NUANCE`, 0 `SUBSTANTIVE_ERROR`, judge-reported) and Stage B (23/23 variants PASS—discounted because it ran on the uncalibrated authoring family `gemini-4-neon-xhigh`), with no frozen `pass^k` sweep.

| Component (0–20) | Mean (`n = 35`) | Min–Max | Note |
| :--- | :---: | :---: | :--- |
| `factual_and_map_precision` | **18.71** | 17–19 | Highest post-search |
| `prompt_coverage` | **18.69** | 18–19 | All ≥18/20 standalone |
| `thesis_and_analysis` | **18.51** | 17–19 | Consistent framing |
| `evidence_and_balance` | **18.03** | 17–19 | Balanced counter-evidence |
| `exam_craft_and_pacing` | **17.43** | 16–19 | Lowest before & after |

Craft was already the lowest component before revision—averaging 17.1 across the 10 active essays in the §5.2 canary table versus 17.6–18.5 for the other four—and finished at 17.50/20 unedited (`n = 14`) vs. 17.38/20 rewritten (`n = 21`). That 0.12-point gap does not show revision degraded craft; rather, prose craft stayed the tightest ceiling throughout. Retiring fixed quotas yielded adaptive branch depth `k_i`: 3 prompts at `k = 2` (Q1, Q9, Q10), 7 at `k = 3`, and 2 at `k = 4` (Q4, Q11).

### 5.4 Stage B Catches: Convergence Trap & Stage A False Negative

Read-only auditing (`gemini-4-neon-xhigh`) surfaced three convergence defects plus one standalone Stage A miss:

* **Map inversion (`q3-c`) — Stage A false negative:** `(Leventina subjs.)` sat north of `~Alpine Crest~` and `Valais` south despite `q3-c` passing Stage A (`recert_r2`) at 91 `CLEAN`. This within-script spatial error was caught by an independent second reader rather than sibling comparison; redrawing re-certified it blind at 91 `CLEAN`.
* **Baseline convergence (`q5-c`, `q7-b`):** Rebalancing pulled both near baselines; distinct institutional evidence re-certified them blind at 92 and 91.
* **Stage A/B boundary (`q9-c`):** Scored 91 blind only when echoing `q9-a` and 88–89 when distinct; retired to `archive/`.

Stage B also caught 4 missing blank lines before `---` dividers and 3 index/heading mismatches—mechanical hygiene belonging in Gate 1 linting (§6), not Stage B.

### 5.5 Compute, Search & Blind-Judging Cost Economics

| Phase | Evals | Searches | Blind-Judging API Cost* |
| :--- | :---: | :---: | :---: |
| Act I: Round 1 Uncalibrated (48 essays) | 48 | 20 | USD 6.41 |
| Act II: Canary Probe (12 essays) | 12 | 17 | USD 2.35 |
| Act II: Pre-Fix Re-Score (remaining 30) | 30 | 50 | USD 6.68 |
| Act III: Rounds 1–4 + `recert_r2b` + Stage B Rechecks | 58 | 137 | USD 15.49 |
| **Total** | **148** | **224** | **USD 30.93** |

*\*`claude-fable-5-2` + `claude-haiku-5-5` blind-judging spend only; excludes Gemini authoring, rewrites, Stage B, and human time.*

Among the 35 survivors, 15/35 (42.9%) passed V2 on Pass 1 (14 zero-rewrite + `q11-a`, which cleared at 92 `MINOR_NUANCE` and took 1 polish to 92 `CLEAN`); 20/35 (57.1%) needed 1–5 retries (10 passed on eval 2, 3 on eval 3, 5 on eval 4, 1 on eval 5 [`q10-c`: `pre-fix` + `r1`–`r4`], 1 on eval 6 [`q9-b`: `pre-fix` + `r1`–`r4` + `recert_r2b`], plus `stage_b_recheck`).

**Archive timeline & stop-loss trade-off:** Without a pre-committed `R_max`, retiring 13 probes unfolded unevenly: 6 P4 probes archived post-V1 with 0 V2 evals (`q5-d`, `q6-d`, `q7-d`, `q7-e`, `q10-d`, `q12-d`), 2 run once as V2 negative controls (`q2-d`, `q9-d`), 2 retired after Round 1 (`q1-d`, `q8-d`, 2 evals each), and 3 retired after 6 V2 evals each (`q1-c`, `q9-c`, `q10-b`)—24 V2 passes total (~USD 6 of USD 24.52 V2 spend; USD 0.245/V2 pass; USD 0.21/eval overall; USD 0.88/certified essay). Counterfactually, capping at `R_max = 2–3` rewrites would have saved only 6–9 judge evals (~USD 1.50–2.25) on the three 6-eval archived probes while risking 2–7 of the 35 certified survivors (`q9-b` passed on eval 6, `q10-c` on eval 5, and 5 more on eval 4). Stop-loss caps therefore represent a cost/recall trade-off—mainly protecting unmeasured rewrite and human review time rather than judge API spend alone.

---

## 6. Six-Gate Content-CI Architecture (RQ3)

To transfer these lessons beyond one exam, we treat the prompt list as a task portfolio, format rules as hard constraints, variant depth (`k_i`) as adaptive, and verification as a staged Content-CI pipeline ([ARCHITECTURE.md](ARCHITECTURE.md)):

| Gate / Checkpoint | Status | Role | Mechanism |
| :--- | :--- | :--- | :--- |
| **Gate 0 — Triage** | Retrospective / Proposed | Screen upfront | Vet standalone viability; route narrow lenses to meta-notes. |
| **Gate 1 — Linter (USD 0)** | Partially Exercised | Structural & hygiene | Check budgets, schemas, links, and Markdown hygiene (blank lines before `---`, title sync—moved from Stage B). |
| **Gate 2 — Calibration** | Exercised (Canaries) / Proposed (Pilot) | Unit-test judge | Open/axial-code pilots before rubric freeze; run Canary Suite (anchors + negative controls). |
| **Gate 3 (Stage A) — Blind Oracle** | Exercised (Composite) / Proposed (Floor) | Standalone & facts | Cross-question sharded (`≤1`/prompt/call) cross-family judge + oracle. *As run:* composite `≥90` + `fact_gate`; *recommended:* hard floor of `fact_gate != SUBSTANTIVE_ERROR` and `prompt_coverage ≥ 18/20` (failing off-prompt control `q9-d` at `13/20` despite `MINOR_NUANCE`), craft diagnostic; on private corpora, retrieved source chunks replace web search. |
| **Gate 4 (Stage B) — Diversity** | Partially Exercised | Anti-convergence | Read-only sibling audit (multi-variant only). *(Ran on authoring family `gemini-4-neon-xhigh`; cross-family or canary-calibrated Stage B is required for certification.)* |
| **Gate 5 — Stop-Loss** | Retrospective / Proposed | Budget control | Enforce `R_max = 2–3`, `B_max`: `PROMOTE` / `REVISE` / `ARCHIVE` / `ESCALATE`. |
| **Human Friction / Escalation** | Proposed | Voice & ambiguity | Track human editing friction on voice; adjudicate escalations (Grounding Principles 3 & 5). |

**Minimal-workflow realism:** A 6-gate, 148-eval pipeline stands in tension with minimal workflows (Grounding Principle 6). Single briefs should collapse to Gate 1 + single-pass Gate 3 + human review (skipping Gate 4), reserving Canary suites and Stage B for multi-variant or recurring corpora. Standalone Gate 3 enables incremental diff re-certification (Gates 1 and 3 on changed files; Gate 4 on siblings) via the 5-Stage Playbook ([PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md)).

---

## 7. Practical Conclusions

### 7.1 Supported by This Experiment

1. **Inspect raw critiques before freezing rubrics:** Act I reading surfaced scale collision, sibling contrast, and ceiling compression (Shankar et al., ACM UIST 2024; Shankar & Husain, 2026).
2. **Audit blind cross-family and canary-test first:** Sharding (`≤1`/prompt/call), decomposed scoring, `fact_gate`, `unconfirmed_by_search`, and the canary probe lifted 10/12 baselines unedited across the pre-fix sweep while keeping controls below bar.
3. **Separate sibling checks from standalone grading:** Sibling-aware Stage B caught baseline convergence (`q5-c`, `q7-b`, `q9-c`), while an independent second reading surfaced `q3-c`'s map inversion (§5.4).

### 7.2 Motivated Cautions & External Practice (Untested Here)

1. **Gate on concrete defect floors; report craft diagnostically *(caution motivated by—not tested in—this experiment)*:** `exam_craft_and_pacing` stayed lowest before and after revision (17.1 across the 10 active canaries; 17.43/20 final) with 10/35 survivors at 90; test concrete defect-floor gating (`fact_gate != SUBSTANTIVE_ERROR` + `prompt_coverage ≥ 18/20`) while grounding voice in human editing friction.
2. **Evaluate stop-loss caps (`R_max = 2–3`) as a cost/recall trade-off *(hindsight proposal, untested here)*:** Without an upfront cap, three archived probes spent 6 V2 evals each (§5.5), but a hard cap trades modest judge-API savings (~USD 1.50–2.25) and larger rewrite/human-time savings against cutting late-passing survivors (`q9-b`, `q10-c`).
3. **Route grounding by corpus geometry:** Direct Long Context (`<200k` tokens packs); question-driven search + isolated compression (STORM / Co-STORM; Anthropic Engineering, June 13, 2025) with source filters and recursion caps for private/dynamic/large data; parametric-first + post-hoc oracle checks (tested here) for public knowledge.
4. **Keep topologies minimal and measure stability:** Grade artifacts, avoid unconstrained debate, separate Capability from Regression Evals, and track `pass@k` / `pass^k` (Anthropic Engineering, Dec 2024, Jan 2026).
5. **Decouple facts from persuasion; keep humans as voice oracle:** Verify claims/counter-evidence independently of framing, limit synthetic personas to brainstorming, and ground persuasion in human review ([GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md)).

---

## 8. Limitations & Future Directions

### 8.1 Experimental Limitations

* **No Harness Ablation:** All four V2 changes ran jointly; individual causal effects cannot be isolated.
* **Unmeasured `fact_gate` Recall & Unadjudicated Flags:** `q3-c`'s map inversion (§5.4) was a Stage A `fact_gate` false negative. At ~2 searches/pass (`204/100`), spot-checking is non-exhaustive, recall unmeasured, and flags lacked human adjudication.
* **V1-Only Archiving & Breadth Bias:** Six P4 probes (§5.5) were archived on V1 alone; V2 may favor broad baselines over thesis-driven variants.
* **Clustering & Range Restriction:** The pooled 95% CI `[−0.542, −0.023]` treats 48 scripts nested across 12 prompts and 3 cohorts as independent and barely excludes zero; Neon scores were range-restricted (SD 1.40), and within-cohort correlations (`n = 12–23`) are indistinguishable from zero.
* **Confounded Comparison, Survivorship & Authoring-Family Stage B:** Same-family Neon and blind V1 Claude differed in visible labels, distinctiveness scoring, live search, and listwise context—with no same-family blind arm—so family affinity cannot be isolated from harness effects. The 35/35 pass rate is selection-conditioned (10/35 at 90, no `pass^k` sweep), and Stage B's 23/23 came from the uncalibrated authoring family; cross-family or canary-calibrated Stage B is required before calling the corpus certified.
* **No Human Panel, Partial Cost & Single Regime:** No blinded historians scored essays; costs cover blind judging only (§5.5); only public-knowledge drafting was tested under one shared rubric.

### 8.2 Scaling Verification Beyond `N = 12` *(Unvalidated Extension)*

Scaling to recurring multi-domain suites (500–5,000+ prompts) requires `pass^k` sweeps, a blinded human gold panel (`≥3` historians, `n = 50`) for human-replacement tests and confidence intervals, and cost-tiered verification ahead of stratified `M × M` matrices. Prioritized experiments, cost assumptions, kill criteria, and a 4-Tier Funnel appear in [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md).

### 8.3 Extending to Persuasive Synthesis *(Unvalidated Extension)*

Persuasive briefs face a persuasion–accuracy trade-off: across ~77,000 participants, 707 issues, and 19 LLMs, Hackenburg et al. (*Science*, Dec 4, 2025; `arXiv:2507.13919`) found post-training (up to 51%) and prompting (up to 27%)—driven by dense arguments—outweighed scale or microtargeting while eroding accuracy. Decouple factual/counter-evidence checks from framing, limit synthetic personas to brainstorming, and keep humans as final arbiters ([GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md); [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md)).

---

## 9. Repository Artifacts

* **Design:** [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md), [ARCHITECTURE.md](ARCHITECTURE.md), [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md), [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md).
* **Data:** [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md), [results.json](../benchmark/results.json), [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json).
* **Harnesses:** [build_blind_packets.py](../benchmark/build_blind_packets.py), [run_blind_eval.sh](../benchmark/run_blind_eval.sh), [run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh), [REPLICATION_BRIEF.md](REPLICATION_BRIEF.md).
* **Corpus:** [answers](../corpus/general_modern_history_period_iii_answers.md), [variants](../corpus/general_modern_history_period_iii_variants.md), [archive](../corpus/archive/archived_specialist_variants.md), [historiography](../corpus/historiography/index.md).

---

## 10. References

*(Peer-reviewed venues and engineering posts noted; unreviewed manuscripts labeled `Preprint`.)*

* Anthropic Engineering (Dec 2024; June 13, 2025; Jan 2026). *Building Effective Agents*; *How we built our multi-agent research system*; *Demystifying Evals for AI Agents*.
* Bradley, H., et al. (2024). *Quality-Diversity through AI Feedback* (QDAIF). **ICLR 2024**, [arXiv:2310.13032](https://arxiv.org/abs/2310.13032).
* Hackenburg, K., et al. (2025). *The levers of political persuasion with conversational AI*. **Science**, 390(6777) (Dec 4, 2025); [arXiv:2507.13919](https://arxiv.org/abs/2507.13919).
* Jiang, Y., et al. (2024). *Into the Unknown Unknowns* (Co-STORM). **EMNLP 2024**.
* Min, S., et al. (2023). *FActScore*. **EMNLP 2023**.
* Panickssery, A., Bowman, S. R., & Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. **NeurIPS 2024**.
* Pombal, J., Rei, R., & Martins, A. F. T. (2026). *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*. Preprint, [arXiv:2604.06996](https://arxiv.org/abs/2604.06996).
* Shankar, S., & Husain, H. (2026). *Evals for AI Engineers* (O'Reilly).
* Shankar, S., et al. (2024). *Who Validates the Validators?* **ACM UIST 2024**.
* Shao, Y., et al. (2024). *Assisting in Writing Wikipedia-like Articles From Scratch* (STORM). **NAACL 2024**.
* Song, Y., Kim, Y., & Iyyer, M. (2024). *VeriScore*. **Findings of EMNLP 2024**.
* Tan, S., et al. (2025). *JudgeBench*. **ICLR 2025**, [arXiv:2410.12784](https://arxiv.org/abs/2410.12784).
* Wei, J., et al. (2024). *Long-form factuality in large language models* (SAFE / LongFact). **NeurIPS 2024**.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. **ICML 2025 MAS Workshop**, [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. Preprint, [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
