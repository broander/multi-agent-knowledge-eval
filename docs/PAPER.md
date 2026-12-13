# Beyond Same-Family LLM-as-a-Judge: Cross-Model Rubric Calibration, Dual-Gate Quality–Diversity Certification, and a Six-Gate Content-CI Architecture

**Applied AI Research Technical Report**
**Testbed:** *British Civil Service Open Competitive Examination — General Modern History (1.), Period III (A.D. 1521–1715)*
**Artifacts & Reproducibility:** [ARCHITECTURE.md](ARCHITECTURE.md) · [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md) · [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md) · [benchmark/results.json](../benchmark/results.json) · [benchmark/results_v2_calibrated.json](../benchmark/results_v2_calibrated.json)

---

## Abstract

Multi-agent LLM pipelines can now generate large, scholarly, multi-perspective knowledge corpora rapidly—yet verifying that every generated artifact is simultaneously **factually accurate**, **standalone top-tier**, and **genuinely distinct** remains an unsolved engineering problem. Using a 12-question historical examination paper as an empirical testbed, we authored and audited an initial 48-essay corpus with same-family agents (`gemini-4-neon-xhigh`), where every script cleared a 90/100 First-Class threshold (mean 92.58). When we re-evaluated the exact same 48 scripts completely blind using a different model family (`claude-fable-5-2`) in a zero-leakage sandbox equipped with live web search, scores correlated **negatively** with same-family marks (`Pearson r = −0.305`, `Spearman ρ = −0.338`), top-essay agreement fell to **1/12 (8.3%)**, and only **11/48 (22.9%)** passed.

Diagnostic analysis separated genuine content flaws from a harness-induced **91/100 scoring ceiling** caused by scale collision, holistic compression, and listwise sibling contrast. Redesigning evaluation around **cross-question sharding (`≤1` script per prompt per call)**, a deterministic **`5 × 20` decomposed additive rubric**, a hard tool-verified **`fact_gate`**, and **stratified canary validation** unlocked genuine top anchors (up to 93) while crushing known-fail canaries (74 and 77), immediately lifting **10/12 baselines** to ≥90 with zero prose edits. Iterative refinement against the blind judge then revealed a second structural failure mode—the **Convergence Trap** (variants drifting into baseline paraphrases to satisfy standalone completeness). Pairing blind standalone grading (**Stage A**) with a sibling-aware read-only distinctiveness and consistency audit (**Stage B**) plus principled stop-loss archiving yielded a **35/35 (100%) dual-certified active corpus** (mean **91.37/100**, **0** substantive errors) alongside **13** cleanly archived specialist probes at a total cross-model cost of **USD 30.93** (224 live web searches; **USD 0.88** per certified essay). Finally, we generalize these findings into a domain-agnostic **Six-Gate Content-CI Architecture** that treats prompt selection, compute budgeting, judge calibration, standalone verification, and portfolio diversity as decoupled QA middleware applicable across academic, legal, policy, and engineering domains.

---

## 1. Introduction & Research Questions

Agentic LLM workflows are increasingly deployed to synthesize rich reference corpora: competing legal analyses, policy briefs, architecture decision records (ADRs), and multi-school academic guides. Unlike single-answer coding or math benchmarks with deterministic unit tests, interpretive domains exhibit **legitimate pluralism** (multiple valid, mutually distinct arguments for the same prompt) coupled with **hard factual ground truth** (dates, holdings, causal mechanisms, diagrams, citations).

In practice, building such corpora surfaces four tightly coupled failure modes:
1. **Self-Preference & Intra-Family Blind Spots:** Same-family subagent judges share authoring priors, tolerate subtle hallucinations, and reward stylistic cleverness over prompt completeness.
2. **Judge Miscalibration & Evaluation Contamination:** Cross-family judges frequently exhibit holistic ceiling compression, implicit scale collisions, and listwise contrast effects when sibling candidates are graded together.
3. **Quality–Diversity Mode Collapse (The Convergence Trap):** Optimizing diverse variants iteratively against a blind standalone judge pulls them toward the consensus baseline, destroying the diversity they were created to supply.
4. **Unbounded Sunk-Cost Compute:** Uniformly forcing every prompt and specialist angle through repeated rewrites wastes tokens on inherently narrow themes while degrading crisp prose into over-stuffed summaries.

This study asks three concrete research questions:
* **RQ1:** How severely do same-family subagent evaluations diverge from isolated, tool-grounded, blind cross-family evaluations on long-form expert writing?
* **RQ2:** Can psychometric rubric redesign and canary calibration remove judge ceiling artifacts *without* inducing leniency on defective or narrow scripts?
* **RQ3:** How can task selection, adaptive compute allocation, and multi-stage scoring passes be unified into a reusable, domain-agnostic quality-check layer?

---

## 2. Related Literature

Our experimental findings and architectural design sit at the intersection of five active research streams from 2023–2026:

### 2.1 LLM-as-a-Judge Biases, Structured Rubrics & Judge Juries
Self-preference bias (SPB)—the tendency of LLM judges to recognize and favor generations from their own model or family—was established quantitatively by Panickssery, Bowman, & Feng (NeurIPS 2024), who showed linear correlation between self-recognition and self-favoritism. Subsequent work by Pombal, Rei, & Martins (*Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*) demonstrated that SPB persists even under rubric-guided scoring unless actively mitigated through cross-family selection, blind anonymization, and isolated negative constraints. To curb single-judge bias and cost, Verga et al. (2024, `arXiv:2404.18796`) introduced **Panel of LLM Evaluators (PoLL)**, showing that juries of smaller models across disjoint families outperform single frontier judges while cutting costs substantially. Meanwhile, **JudgeBench** (Tan et al., 2024, `arXiv:2410.12784`) revealed that top frontier judges still struggle near chance on subtle factual and multi-step reasoning flaws, motivating our canary-calibration gate. On rubric construction itself, **Rubrics as Rewards (RaR)** (Gunjal et al., 2025, `arXiv:2507.17746`) formalized instance-specific checklist rubrics for non-verifiable domains, while **RubricBench** (Zhang et al., 2026, `arXiv:2603.01562`) uncovered a substantial capability gap in models' ability to author objective rubrics autonomously compared with human-guided standards.

### 2.2 Tool-Augmented Long-Form Fact Verification
Long-form factuality evaluation evolved from static atomic-claim checking in **FActScore** (Min et al., EMNLP 2023) to live search-augmented verification in **SAFE / LongFact** (Wei et al., NeurIPS 2024). Two critical refinements directly echo our own harness design: **VeriScore** (Song, Kim, & Iyyer, EMNLP 2024) isolated strictly *verifiable* claims so subjective or nuanced scholarly prose is not unfairly penalized (parallel to our `unconfirmed_by_search` fair-play buffer), while **Claimify** (Metropolitansky & Larson, ACL 2025) addressed claim-boundary extraction errors that corrupt downstream search. To resolve high multi-call latency, **VeriFastScore** (Rajendhran et al., 2025, `arXiv:2505.16973`) distilled decomposition and verification into fast single-pass open-weight models.

### 2.3 Quality–Diversity Optimization & Multi-Agent Debate Failure Modes
Standard single-objective optimization induces **mode collapse** in synthetic text corpora. **Quality-Diversity through AI Feedback (QDAIF)** (Bradley et al., ICLR 2024, `arXiv:2310.12103`) adapted MAP-Elites archives to qualitative text domains, maintaining elite candidates across explicit behavioral niches—a formal precursor to our Stage B distinctiveness audit and Archive Layer. Equally relevant, recent evaluations of **Multi-Agent Debate (MAD)** show that naive peer-to-peer debate frequently *degrades* factual accuracy: Yao et al. (2025, `arXiv:2509.23055`) quantified inter-agent sycophancy and **Disagreement Collapse Rate (DCR)**, while Wynn, Satija, & Hadfield (2025, `arXiv:2509.05396`) demonstrated that stronger models yield to persuasive yet flawed peers. Our architecture explicitly avoids unconstrained peer debate in favor of isolated, non-interacting blind verification followed by read-only cross-corpus auditing.

### 2.4 Statistical Scaling, Human Calibration & Psychometrics
At larger scales, three statistical frameworks bridge the gap between cheap LLM proxies and scarce human annotations: **Prediction-Powered Inference (PPI)** (Angelopoulos et al., *Science*, 2023) combines small gold human samples with large proxy-scored corpora to yield provably valid confidence intervals; **Alt-Test** (Calderon, Reichart, & Dror, ACL) and **AltRA-Test** (Omar et al., 2026) test statistically whether an LLM judge preserves human inter-annotator agreement sufficiently to substitute for human raters (showing LLMs often fail on subjective tasks); and **ATLAS** (Li et al., ICML) uses **Item Response Theory (IRT)** and Fisher-information adaptive testing to cut evaluation items by up to 90% while preserving ranking fidelity.

### 2.5 Style Fidelity, Reader Personas, Persuasion & Epistemic Calibration
Extending evaluation from factual exposition to **persuasive knowledge synthesis** engages an emerging 2025–2026 literature: **WritingBench** (Wu et al., 2025) benchmarks naturalness and domain style fidelity; **KalshiBench** (2025, `arXiv:2512.16030`) documents systematic overconfidence in frontier LLMs' epistemic calibration; **SPIRIT** (2026) and **Beyond Cooperative Simulators** (2026, `arXiv:2605.12894`) show that naive demographic persona prompts yield unrealistically agreeable "yes-man" simulators unless grounded in psychological incentives and realistic friction; **Belief Cascades** (2026, `arXiv:2608.25152`) highlights the importance of multi-turn stance durability across agent networks; and **LLM Persuasion Is in the Eye of the Evaluation** (2026, `arXiv:2610.10232`) reveals weak cross-method agreement (`ρ = 0.25`) across automated persuasion evaluators, underscoring why human calibration remains indispensable for subjective persuasion metrics.

---

## 3. Experimental Testbed & Initial Corpus Generation

We selected a demanding, high-specificity historical benchmark: a late-nineteenth/early-twentieth-century **British Civil Service Open Competitive Examination** paper (*General Modern History (1.), Period III.—A.D. 1521–1715*; 12 prompts spanning Spain, Italy, Switzerland, the German Reformation, Renaissance France, the Papacy, Sweden, the Low Countries, Ottoman–Mughal comparison, Habsburg Austria, Counter-Reformation Italy, and Henry IV's France; originally 6 of 12 answered in 3 hours).

This testbed enforces strict, verifiable constraints:
* **Deliverable Constraint Envelope:** Authentic 30-minute handwritten length (~450–680 prose words; Question 3 requires a legible ASCII rough map of the Swiss Confederation, its allies, and its subject states in 1521 plus ~410–440 prose words).
* **Hard Factual Ground Truth:** Hundreds of verifiable dates, treaties, battles, institutions, geographic adjacencies, and primary/secondary bibliographic authorities.
* **Interpretive Pluralism:** Every prompt supports genuinely orthogonal historiographical schools (e.g., institutional vs. fiscal-military vs. cultural-religious vs. comparative structural explanations).

### Four-Phase Initial Build (`gemini-4-neon-xhigh`)
Using a coordinator and seven read-only subagents on `gemini-4-neon-xhigh` (with live web verification for bibliographic auditing), we produced an initial corpus of **48 essays** across three distinct cohorts, plus 12 per-question historiographical guides and a curated reading roadmap:
* **Phase 1 — Baselines (`n = 12`):** Balanced canonical syntheses covering each prompt in full.
* **Phase 2 — Initial Variants (`n = 23`):** Orthogonal interpretive alternatives written to clear the same First-Class bar.
* **Phase 3 — Historiographical Guides & Citation Audit:** Per-question literature syntheses with verified primary and secondary scholarship.
* **Phase 4 — Expansion Variants (`n = 13`):** Targeted gap-fillers written to cover additional specialist scholarly schools identified during Phase 3.

Under same-family subagent examination, **48/48 essays (100%)** scored ≥90/100 (overall mean **92.58**, SD **1.40**, range **90–96**). Notably, Phase 4 expansion variants earned the *highest* same-family mean of any cohort (**93.85**).

---

## 4. Evaluation Methodology: Isolation, Calibration & Dual-Gate Certification

To test whether the 48/48 pass rate reflected genuine quality or intra-family echo-chamber effects, we executed a three-act cross-model experiment using **100% pure `claude-fable-5-2`** (`--effort high`) for all blind grading, paired with live `WebSearch` tool execution (`claude-haiku-5-5`).

### Act I — Uncalibrated Blind Cross-Model Audit (V1 Harness)
We built a strict zero-leakage harness ([build_blind_packets.py](../benchmark/build_blind_packets.py), [run_blind_eval.sh](../benchmark/run_blind_eval.sh)):
* **Process & Workspace Isolation:** Stateless CLI subprocesses (`--safe-mode`, `--no-session-persistence`, `--strict-mcp-config`, zero filesystem tools) executed inside `/tmp`, completely outside the repository tree.
* **Double-Blind Anonymization:** Stripped all Baseline/Variant headings, interpretive labels, prior scores, and Q3 map subtitles, shuffling candidates within each question into 4 question-range shards (`Q1–Q3`, `Q4–Q6`, `Q7–Q9`, `Q10–Q12`).

### Act II — Psychometric Rubric Calibration & Canary Validation (V2 Harness)
Act I exposed both real content flaws and three structural measurement defects in our V1 prompt/harness: *(a)* **British Honours scale collision** (70 = First Class, compressing strong scripts to 88–91); *(b)* **listwise sibling contrast** from placing all 3–5 variants for a question inside one judge prompt (inducing winner-take-all spread); and *(c)* **holistic ceiling aversion** on a single 0–100 integer.

Our V2 calibrated harness ([run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh)) made four targeted interventions:
1. **Cross-Question Sharding (`≤1` Script per Prompt per Call):** Completely removed sibling scripts from the judge's context window so every script was evaluated strictly standalone.
2. **Deterministic `5 × 20` Additive Rubric:** Replaced holistic grading with five orthogonal 0–20 integer components summed deterministically—`prompt_coverage`, `thesis_and_analysis`, `factual_and_map_precision`, `evidence_and_balance`, and `exam_craft_and_pacing`—with explicit top-band descriptors (`18–20` = solid-to-outstanding First Class).
3. **Hard Verification Gate (`fact_gate`):** Added a categorical enum (`CLEAN` / `MINOR_NUANCE` / `SUBSTANTIVE_ERROR`) backed by `verified_errors`; any `SUBSTANTIVE_ERROR` failed automatically regardless of score.
4. **Fair-Play `unconfirmed_by_search` Buffer:** Logged niche claims that quick web searches neither confirmed nor refuted neutrally without docking precision points unless contradicted by evidence.

**Canary Probe First:** Before touching a single essay or running a full re-score, we validated the V2 harness on a stratified **12-essay canary probe** combining high-scoring anchors, borderline essays, and two known-fail negative controls (`q2-d` with verified factual errors; `q9-d` with narrow off-prompt scope).

### Act III — Dual-Gate Refinement, Stage B Auditing & Clean Archiving
Enforcing the **Standalone Completeness Invariant** (every active essay must stand completely on its own as a First-Class 30-minute answer while preserving a majority distinct thesis), we:
1. Immediately archived 8 narrow Phase 4 probes that could not reasonably support standalone answers.
2. Re-scored the remaining 40 active essays on the calibrated V2 harness, then ran bounded targeted revision loops (Rounds 1–4) addressing concrete verified factual, chronological, map, scope, and parenthetical-density defects.
3. Ran a **Stage B Sibling-Aware Read-Only Distinctiveness & Consistency Audit** (two parallel `gemini-4-neon-xhigh` read-only auditors reviewing all active scripts per question *side by side*) specifically to detect baseline convergence, cross-essay inconsistencies, and diagram or Markdown errors invisible to single-script blind grading.
4. Retired any remaining probe that hit an irreconcilable Stage A vs. Stage B trade-off or rewrite cap cleanly into [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md), preserving all 48 scholarly lines and verified citations inside `historiography/`.

---

## 5. Empirical Results

### 5.1 Severe Intra-Family vs. Cross-Family Divergence (RQ1)

Table 1 reports complete cohort trajectories from commit `3be6602` through final Dual-Gate certification (all values computed directly from [benchmark/results.json](../benchmark/results.json) and [benchmark/results_v2_calibrated.json](../benchmark/results_v2_calibrated.json)):

| Cohort | Initial `n` | Orig. Neon Mean | R1 Blind Claude Mean | Mean Delta (R1 − Neon) | R1 ≥90 Pass | Pre-Fix V2 ≥90 Pass | Final Active `n` | Archived `n` (%) | Final Active Mean |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baselines (Phase 1)** | 12 | 92.58 | 88.50 | −4.08 | 4 / 12 (33.3%) | **10 / 12 (83.3%)** | **12** | 0 (0.0%) | **91.83** |
| **Initial Variants (Phase 2)** | 23 | 91.87 | 87.04 | −4.83 | 5 / 23 (21.7%) | 4 / 23 (17.4%) | **20** | 3 (13.0%) | **91.00** |
| **Expansion Variants (Phase 4)** | 13 | **93.85** | **83.23** | **−10.62** | 2 / 13 (15.4%) | 1 / 7 (14.3%) | **3** | **10 (76.9%)** | **92.00** |
| **Overall Corpus** | **48** | **92.58** | **86.38** | **−6.21** | **11 / 48 (22.9%)** | **15 / 40 (37.5%)** | **35** | **13 (27.1%)** | **91.37** |

Three empirical patterns stand out immediately:
1. **Complete Ranking Inversion:** Across all 48 essays, same-family scores correlated **negatively** with blind cross-family scores (`Pearson r = −0.305`, `Spearman ρ = −0.338`), and both examiners agreed on the top essay in only **1 of 12 questions (8.3%)**.
2. **The Specialist Gap-Filler Trap:** Phase 4 expansion variants were rated *best* by the same-family judge (**93.85**) yet *worst* by the blind judge (**83.23**, a **−10.62** drop). Because Phase 4 prompts explicitly chased missing historiographical sub-schools, they systematically produced narrow monograph essays that failed prompt-breadth requirements when graded standalone—leading to a **76.9%** archive rate (only `q4-d` [93], `q8-c` [93], and `q11-d` [90] survived, though those three proved genuinely elite).
3. **Real Factual & Cartographic Errors Caught:** Blind web-verified auditing caught concrete errors missed across multiple same-family passes, including erroneous battle participants (`q2-d` Marignano), misdrawn Swiss map adjacencies (`q3-b`), anachronistic attributions (`q9-b` Zulfiqar Khan; `q11-a` Borromini/Bernini phrasing; `q11-c` Lilius; `q12-d` *fermiers*), and scope drift.

### 5.2 Canary Calibration Unlocked the Ceiling Without Leniency (RQ2)

The 12-essay canary probe (`17` web searches, **USD 2.35**) cleanly verified both validity criteria before full re-scoring:
* **Ceiling Unlocked on Strong Anchors:** Genuine top-tier scripts broke past the old 91 cap (`q12-a` **93**, `q8-a` **92**, `q4-b` **92**, `q6-b` **90**, `q11-d` **90**).
* **Negative Controls Decisively Suppressed:** Both known-fail canaries scored *lower* than in Round 1—`q2-d` dropped from 83 to **74 (`SUBSTANTIVE_ERROR`)** and `q9-d` dropped from 80 to **77**.
* **High Discriminative Power in Pre-Fix Re-Scoring:** Across the 40 active scripts re-scored pre-fix (`67` total searches, **USD 9.03**), **10/12 baselines (83.3%)** immediately passed ≥90 with zero rewrites, whereas only **4/23 initial variants (17.4%)** and **1/7 unarchived expansion variants (14.3%)** cleared ≥90—proving the calibrated harness lifted genuine breadth without inflating thin or error-prone variants.

### 5.3 Final Certified Corpus & Residual Component Bottlenecks

After bounded revision and archiving, **35 / 35 active essays (100.0%)** cleared both Stage A (blind `claude-fable-5-2` ≥90 PASS, range **90–93**, mean **91.37**, **26 `CLEAN`**, **9 `MINOR_NUANCE`**, **0 `SUBSTANTIVE_ERROR`**) and Stage B (**23/23 active variants PASS**).

Table 2 shows the exact decomposed component means across all 35 certified active scripts:

| Decomposed Component (0–20) | Final Mean (`n = 35`) | Min | Max | Diagnostic Observation |
| :--- | :---: | :---: | :---: | :--- |
| `factual_and_map_precision` | **18.71** | 17 | 19 | Highest-scoring dimension after tool-grounded verification |
| `prompt_coverage` | **18.69** | 18 | 19 | Every single active script cleared ≥18/20 standalone coverage |
| `thesis_and_analysis` | **18.51** | 17 | 19 | Sustained analytical architecture across baselines & variants |
| `evidence_and_balance` | **18.03** | 17 | 19 | Solid counter-evidence integration without one-sided advocacy |
| `exam_craft_and_pacing` | **17.43** | 16 | 19 | **Tightest bottleneck:** LLM "over-stuffing reflex" under word limits |

A subtle behavioral insight emerges directly from Table 2: **`exam_craft_and_pacing` (17.43) remained the lowest-scoring component across the final corpus.** When instructed to remediate thin coverage or missing particulars under a strict ~600-word ceiling, LLM rewriters reflexively pack parenthetical dates, treaties, and lists into cramped sentences—forcing explicit de-parenthesizing and prose-pacing passes.

Equally important, **adaptive portfolio depth (`k_i`) emerged organically** once Dual-Gate standards replaced artificial quotas: 3 questions settled at `k = 2` (Q1, Q9, Q10), 7 questions at `k = 3` (Q2, Q3, Q5, Q6, Q7, Q8, Q12), and 2 high-pluralism questions at `k = 4` (Q4 Luther, Q11 Counter-Reformation Italy).

### 5.4 Stage B Catches: Empirical Proof of the Convergence Trap

The Stage B sibling-aware read-only audit (`gemini-4-neon-xhigh`) exposed four critical failure modes that single-script blind grading structurally cannot detect:
1. **Visual/Spatial Inversion (`q3-c`):** Although `q3-c` cleared Stage A, sibling comparison caught `(Leventina subjs.)` drawn north of `~Alpine Crest~` and `Valais` south—fixed and re-certified blind at **91 `CLEAN`**.
2. **Baseline Convergence (`q5-c`, `q7-b`):** Both variants had passed Stage A after absorbing too many canonical examples from their baselines. Rebuilding `q5-c` around the 1516 Concordat of Bologna, Budé's *De l'Institution du Prince*, the 1537 Ordinance of Montpellier (*dépôt légal*), and Amyot's Plutarch, and `q7-b` around Sweden's barter-economy patrimonial extraction (*slottslän* → *fögderier*/*fogdar*/*kammaren*), restored distinctiveness and re-certified blind at **92** and **91**.
3. **The Irreconcilable Dual-Gate Boundary (`q9-c`):** `q9-c` passed Stage A at 91 *only* when its balanced verdict converged on Baseline `q9-a`; when re-sharpened into a genuinely distinct economic-provisioning dichotomy, it fell to 88–89 blind. Retiring `q9-c` to `archive/` cleanly resolved the Pareto trade-off, leaving Q9 with two crisp opposite-pole essays (`q9-a` 90 vs. `q9-b` 91).
4. **Structural & Rendering Hygiene:** Caught 4 CommonMark Setext heading traps (missing blank lines before `---` rules), 3 index-vs-body title mismatches, and minor cross-essay phrasing inconsistencies.

### 5.5 Compute, Search & Cost Economics

| Phase | Blind Script Evals | Live Web Searches | Pure `claude-fable-5-2` Cost |
| :--- | :---: | :---: | :---: |
| Act I: Round 1 Uncalibrated Benchmark (48 essays) | 48 | 20 | USD 6.41 |
| Act II: Canary Calibration Probe (12 essays) | 12 | 17 | USD 2.35 |
| Act II: Pre-Fix Calibrated Re-Score (remaining 30 essays) | 30 | 50 | USD 6.68 |
| Act III: Revision Re-Certification Rounds 1–4 + Stage B Rechecks | 58 | 137 | USD 15.49 |
| **Total Across Full Experiment** | **148** | **224** | **USD 30.93** |

Across the 35 final certified scripts, **14 (40%)** cleared V2 on Pass 1 (zero rewrites), **11 (31%)** on Pass 2 (1 rewrite), **3 (9%)** on Pass 3, **5 (14%)** on Pass 4, and only **2 (6%)** required 5–6 evaluations (including Stage B re-verification loops). Amortized over the final dual-certified corpus—including every archived probe and diagnostic run—total cross-model verification cost **USD 0.88 per certified essay** (**USD 0.21 per blind script evaluation**).

---

## 6. Generalizing to a Six-Gate Content-CI Architecture (RQ3)

The deeper architectural lesson of this study is that **"the exam" is not merely a humanities use case—it is a generalizable control-plane abstraction** for multi-agent knowledge engineering (specified in full in [ARCHITECTURE.md](ARCHITECTURE.md)):

* **The Exam Paper** generalizes to a **Canonical Prompt Portfolio** (`N` bounded tasks defining a domain surface).
* **Length/Format/Map Rules** generalize to a **Deliverable Constraint Envelope**.
* **Choosing Which Questions & Variants to Answer** generalizes to **Portfolio Selection & Adaptive Branch-Depth Policy** (`k_i` governed by empirical pluralism rather than fixed quotas).
* **Scoring Passes** generalize into **Decoupled Verification Middleware ("Content CI")**—declarative quality-check layers sitting orthogonal to generation, just as linters, unit tests, and code review gate software repositories.

Operationalizing this abstraction yields a **Six-Gate Control Plane**:
1. **Gate 0 — Portfolio Selection & Triage:** Admit, defer to meta-notes, or drop candidate prompts/lenses based on domain coverage, marginal novelty, and *predicted standalone viability* before spending drafting compute.
2. **Gate 1 — Deterministic Linter (USD 0):** Automated non-LLM checks on word/token budgets, required artifacts, schemas, links/anchors, and rendering syntax.
3. **Gate 2 — Judge Calibration Meta-Gate:** Stratified Canary Suite (positive anchors + negative controls) unit-testing the judge and rubric itself before any scoring pass gates production content.
4. **Gate 3 (Stage A) — Blind Standalone & External-Oracle Gate:** Isolated, anonymized, cross-question sharded cross-family judge running a decomposed `K × M` rubric + hard external verification gate (web search, case-law DB, compiler, or formal solver).
5. **Gate 4 (Stage B) — Portfolio Diversity & Cross-Artifact Consistency Gate:** Sibling-aware read-only auditor blocking baseline convergence and cross-item contradictions.
6. **Gate 5 — Adaptive Compute & Stop-Loss Routing Gate:** Deterministic state machine enforcing rewrite caps (`R_max`), spend caps (`B_max`), and immediate Pareto retirement (`PROMOTE` / `REVISE` / `ARCHIVE` / `ESCALATE`).

Because Gate 3 is strictly cross-question sharded and standalone, this layer supports **incremental diff re-certification**: editing one artifact only triggers Gate 1 + Gate 3 on the modified file and Gate 4 on its sibling group, never re-scoring the entire corpus.

---

## 7. Practical Conclusions for Future Exercises

Teams applying multi-agent LLMs to generate and verify high-stakes analytical, academic, legal, policy, or engineering corpora should adopt seven concrete practices immediately:

1. **Never rely solely on same-family LLM-as-a-Judge.** Same-family subagents can report 100% pass rates while correlating negatively (`r = −0.305`) with blind cross-family ground truth. Always audit with an isolated, cross-family judge grounded by an external verification oracle.
2. **Unit-test your judge before editing a single word of content.** Run a cheap (~10–15%) stratified Canary Probe with positive anchors and known-fail negative controls first. In our study, fixing rubric calibration alone lifted 10/12 baselines to passing with zero rewrites—preventing unnecessary edits that degrade quality.
3. **Shard cross-question by default (`≤1` candidate per prompt per judge call).** Placing sibling variants together contaminates standalone judgments with listwise ranking effects and artificial score spreads.
4. **Use decomposed additive rubrics + hard categorical error gates + fair-play buffers.** Separating `K` explicit components removes holistic ceiling compression and pinpoints exact bottlenecks (such as our `exam_craft_and_pacing` over-stuffing effect), while `fact_gate` prevents polished prose from masking factual mistakes and `unconfirmed_by_search` prevents false penalties on niche truths.
5. **Always pair blind standalone gating with sibling-aware distinctiveness auditing.** Single-gate blind optimization inevitably induces baseline convergence. Only opposing information horizons (zero-sibling Stage A + full-sibling Stage B) enforce quality and diversity simultaneously.
6. **Budget compute adaptively and archive cleanly.** Enforce hard rewrite/spend caps (`R_max`, `B_max`), let domain pluralism determine branch depth (`k_i`), and retire narrow or Pareto-dominated probes verbatim into an Archive Layer while preserving their concepts in a verified Meta-Analysis Layer.
7. **Treat rubrics, linters, and evaluation logs as versioned CI artifacts.** Persist immutable JSON score trajectories (`results.json`, `results_v2_calibrated.json`), pin explicit model IDs (never silently mixing model tiers), and run deterministic link, arithmetic, and hygiene validators on every commit.

---

## 8. Limitations, Future Directions & Research Roadmap

*(For the complete operational specification of scaling tiers and persuasive-synthesis verification gates, see [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md).)*

### 8.1 Current Experimental Limitations
* **Single Author–Judge Pair (`1 × 1`):** This study tested one authoring model family (`gemini-4-neon-xhigh`) against one blind judging model family (`claude-fable-5-2`). While this exposed severe intra-family blindness (`r = −0.305`), it cannot fully separate true quality from residual family-pair affinity.
* **No Human Expert Calibration Panel:** Live web retrieval objectively grounded factual precision and citations, but no blinded panel of human historians graded the essays to establish external human-to-judge agreement.
* **Shared Coarse Rubric & Ad-Hoc Search Coverage:** Our `5 × 20` sliders were shared across all 12 prompts rather than instantiated as prompt-specific binary checklists (Gunjal et al., 2025), and web verification was judge-initiated rather than preceded by exhaustive atomic claim extraction (Metropolitansky & Larson, 2025).

### 8.2 Scaling Experiments Up (500–5,000+ Prompts Across Domains)
To test statistical properties inaccessible at `N = 12`, future work should scale along five dimensions:
1. **Full `M × M` Author-by-Judge Matrix + PoLL Juries:** Author and blind-judge across `M ≥ 4` disjoint model families plus multi-family **PoLL juries** (Verga et al., 2024) to disentangle intrinsic quality, self-preference, and cross-family bias while reducing per-eval cost.
2. **Human-Anchored Statistical Calibration (`Calibrated PPI` + `AltRA-Test`):** Grade a stratified 2–5% gold subsample with blinded human domain experts, applying **Calibrated PPI** (Angelopoulos et al., 2023) to obtain debiased population estimates with valid confidence intervals, and **AltRA-Test** (Omar et al., 2026) to certify which dimensions can safely be judged without humans.
3. **Four-Tier Verification Funnel & IRT Adaptive Pruning:** Combine USD 0 deterministic linters and embedding-overlap drift alarms (Tier 0), fast distilled verifiers like **VeriFastScore** (Rajendhran et al., 2025) + PoLL juries (Tier 1), targeted frontier escalation on uncertain items (Tier 2), and **ATLAS** IRT adaptive testing (Li et al.) to prune low-discrimination prompts by up to 90%.
4. **Prompt-Specific Checklists & Perturbation Factories:** Adopt human-audited, instance-specific binary rubrics with isolated negative constraints (Gunjal et al., 2025; Zhang et al., 2026; Pombal et al.), continuously stress-tested via automated single-variable perturbations (*verbosity padding*, *single-fact corruption*, *style swaps*) in the spirit of **JudgeBench** (Tan et al., 2024).
5. **Multi-Axis Quality–Diversity Archives & Expected-Lift Scheduling:** Formalize Stage B into explicit **MAP-Elites / QDAIF** behavior grids (Bradley et al., 2024) and replace static rewrite caps (`R_max`) with an expected-lift budget scheduler prioritizing `(threshold − score) × P(fixable) / cost`.

### 8.3 Extending Verification to Persuasive Knowledge Synthesis
Many high-value real-world tasks—executive strategy memos, legal briefs, policy proposals, investment theses, and architecture RFCs—must both **synthesize complex evidence accurately** and **persuade a specific stakeholder audience**. Extending our Six-Gate Content-CI layer to persuasive synthesis requires verifying three new families of dimensions:
* **Speaker Voice, Style Fidelity & Anti-"AI Slop":** Verify register and rhetorical *ethos* against Golden Style Reference banks, zero-cost stylometrics (burstiness, lexical diversity, banned cliché filters, parenthetical-density caps), blind editing-friction tests (**WritingBench**, Wu et al., 2025), and fact-preserving style-transfer checks ensuring voice rewrites preserve 100% of verified atomic claims.
* **Reader Persona, Incentives & Skeptical Stakeholder Simulation:** Replace naive demographic prompts—which induce unrealistic "yes-man" compliance (**Beyond Cooperative Simulators**, `arXiv:2605.12894`)—with structured psychological/incentive schemas (**SPIRIT**, 2026) capturing KPIs, veto triggers, and loss aversion. Test outputs against competing skeptical stakeholders measuring *decision shifts* rather than surface praise, backed by hostile follow-up cross-examination and mandatory human calibration given weak automated persuasion agreement (`ρ = 0.25`, `arXiv:2610.10232`).
* **Seven High-Leverage Persuasive-Integrity Dimensions:** *(1)* **Epistemic Calibration vs. Assertiveness** (**KalshiBench**, `arXiv:2512.16030`) matching linguistic confidence to evidence strength; *(2)* **Evidence Proportionality (Anti-Cherry-Picking)** via an adversarial retrieval agent searching for omitted base rates and counter-evidence; *(3)* **Sycophancy vs. Productive Pushback** testing retention of uncomfortable truths under biased stakeholder prompts; *(4)* **Rhetorical Integrity** via isolated negative-constraint checks blocking strawmen and buried downsides; *(5)* **Decision Utility & Falsification Triggers** (explicit recommendation, costs, reversibility, and "what would change our mind" criteria); *(6)* **Cognitive Load & Progressive Disclosure (BLUF)**; and *(7)* **Two-Hop Multi-Turn Belief Durability** (**Belief Cascades**, `arXiv:2608.25152`) verifying whether persuaded readers can defend the brief's reasoning against a skeptical peer.

---

## 9. Reproducibility & Repository Artifacts

Every empirical claim, score, component mean, search count, and cost figure in this paper can be verified directly from the committed artifacts in this repository:
* **Generalized Systems Blueprint:** [ARCHITECTURE.md](ARCHITECTURE.md)
* **Literature Comparison, Scaling Blueprint & Persuasive-Synthesis Roadmap:** [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md)
* **Plain-English Overview:** [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md)
* **Detailed 3-Act Empirical Benchmark & 48-Essay Trajectory Table:** [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)
* **Raw Structured Evaluation Datasets:** [benchmark/results.json](../benchmark/results.json) (Act I) and [benchmark/results_v2_calibrated.json](../benchmark/results_v2_calibrated.json) (Acts II–III)
* **Executable Blind Harnesses:** [benchmark/build_blind_packets.py](../benchmark/build_blind_packets.py), [benchmark/run_blind_eval.sh](../benchmark/run_blind_eval.sh), [benchmark/run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh)
* **Dual-Certified Corpus & Archive:** [general_modern_history_period_iii_answers.md](../corpus/general_modern_history_period_iii_answers.md) (12 Baselines), [general_modern_history_period_iii_variants.md](../corpus/general_modern_history_period_iii_variants.md) (23 Variants), [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) (13 Archived Probes), and [historiography/index.md](../corpus/historiography/index.md) (12 Verified Literature Guides)
* **Step-by-Step Replication Runbook:** [REPLICATION_BRIEF.md](REPLICATION_BRIEF.md)

---

## 10. References

* Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). *Prediction-powered inference*. **Science**, 382(6671), 669–674.
* *Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents* (2026). [arXiv:2605.12894](https://arxiv.org/abs/2605.12894).
* *Belief Cascades Drive Persuasion in LLM Agent Networks* (2026). [arXiv:2608.25152](https://arxiv.org/abs/2608.25152).
* Bradley, H., et al. (2024). *Quality-Diversity through AI Feedback* (QDAIF). **ICLR 2024**, [arXiv:2310.12103](https://arxiv.org/abs/2310.12103).
* Calderon, N., Reichart, R., & Dror, R. *The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs* (Alt-Test). **ACL**.
* *Do Large Language Models Know What They Don't Know? Kalshibench: A New Benchmark for Evaluating Epistemic Calibration via Prediction Markets* (2025). [arXiv:2512.16030](https://arxiv.org/abs/2512.16030).
* Gunjal, A., et al. (2025). *Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains* (RaR). Scale AI, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746).
* Li, P., et al. *Adaptive Testing for LLM Evaluation: A Psychometric Alternative to Static Benchmarks* (ATLAS). **ICML**.
* *LLM Persuasion Is in the Eye of the Evaluation* (2026). [arXiv:2610.10232](https://arxiv.org/abs/2610.10232).
* Metropolitansky, D., & Larson, J. (2025). *Towards Effective Extraction and Evaluation of Factual Claims* (Claimify). Microsoft Research, **ACL 2025**.
* Min, S., et al. (2023). *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. **EMNLP 2023**.
* Omar, N., Dror, R., Gueta, A., Gal, A., Reichart, R., & Calderon, N. (2026). *AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators*. arXiv.
* Panickssery, A., Bowman, S. R., & Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. **NeurIPS 2024**.
* *Persona-Based Simulation of Human Opinion at Population Scale* (SPIRIT: Semi-structured Persona Inference and Reasoning for Individualized Trajectories) (2026). arXiv.
* Pombal, J., Rei, R., & Martins, A. F. T. *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*. arXiv.
* Rajendhran, R., et al. (2025). *VeriFastScore: Speeding up long-form factuality evaluation*. [arXiv:2505.16973](https://arxiv.org/abs/2505.16973).
* Song, Y., Kim, Y., & Iyyer, M. (2024). *VeriScore: Evaluating the factuality of verifiable claims in long-form text generation*. **EMNLP 2024**.
* Tan, S., et al. (2024). *JudgeBench: A Benchmark for Evaluating LLM-based Judges*. [arXiv:2410.12784](https://arxiv.org/abs/2410.12784).
* Verga, P., et al. (2024). *Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models* (PoLL). [arXiv:2404.18796](https://arxiv.org/abs/2404.18796).
* Wei, J., Yang, C., Le, Q. V., et al. (2024). *Long-form factuality in large language models* (SAFE / LongFact). **NeurIPS 2024**.
* Wu, Y., et al. (2025). *WritingBench: A Comprehensive Benchmark for Generative Writing*. arXiv.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
* Zhang, et al. (2026). *RubricBench: Aligning Model-Generated Rubrics with Human Standards*. [arXiv:2603.01562](https://arxiv.org/abs/2603.01562).
