# Multi-Agent Knowledge Synthesis & Cross-Model LLM-as-a-Judge Evaluation

**Applied AI Research Case Study** | **Domain Testbed:** *British Civil Service Open Competitive Examination — General Modern History (1.), Period III (A.D. 1521–1715)*

> **Origin:** Inspired by [this post on X by @henrydodds](https://x.com/henrydodds/status/2131727662599360937) sharing a photograph of an original late-nineteenth/early-twentieth-century examination paper, used here as a demanding, high-precision testbed for multi-agent generation and blind LLM evaluation.

---

## Applied AI Research Overview

This repository is an end-to-end applied AI research experiment investigating a core problem in **multi-agent synthetic knowledge generation** and **LLM-as-a-Judge evaluation**:

> *How can an agentic pipeline generate a diverse, multi-perspective corpus of expert-level long-form answers—where every output is factually grounded, genuinely distinct, and standalone top-tier—without succumbing to self-preference bias, judge scale compression, hallucinated citations, or mode collapse during iterative refinement?*

Across 48 initial generated essays, 224 live tool-augmented verification searches, and multi-round cross-family auditing (`gemini-4-neon-xhigh` authoring + `claude-fable-5-2` blind judging), this repo documents, implements, and benchmarks six standard applied AI techniques:

* **Cross-Family LLM-as-a-Judge & Self-Preference Bias:** Quantifies intra-family evaluation failure—same-family subagent scores correlated negatively (`r = −0.305`) with blind cross-family scores, exposing hidden factual slips, cartographic errors, and rubric drift ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)).
* **Judge Isolation & Debiasing (Zero-Leakage Evaluation):** Eliminates prompt-context contamination and listwise **sibling-contrast bias** using stateless, sandboxed CLI subprocesses outside the repository tree (`/tmp`), double-blind anonymization ([build_blind_packets.py](benchmark/build_blind_packets.py)), and **cross-question sharding** (`≤1` candidate per prompt per judge call).
* **Rubric Calibration via Decomposed Scoring & Canary Controls:** Diagnoses and resolves **holistic ceiling compression** (an artificial 91/100 cap caused by scale collision) by replacing single-integer grading with a deterministic **`5 × 20` decomposed additive rubric**, a hard tool-verified **`fact_gate`**, a fair-play `unconfirmed_by_search` rule, and **stratified canary validation** (positive anchors + negative controls) before scaling re-evaluation ([run_calibrated_eval.sh](benchmark/run_calibrated_eval.sh)).
* **Quality–Diversity Dual-Gate Optimization (Preventing Mode Collapse):** Iterative refinement against a blind standalone reward/judge model induces **baseline convergence** (diverse variants drifting into paraphrases of the canonical answer). Pairing **Stage A (blind standalone quality & factual gating)** with **Stage B (sibling-aware semantic distinctiveness & cross-corpus consistency auditing)**—plus bounded rewrite caps and principled archiving of Pareto-dominated probes—solves the trade-off cleanly ([ARCHITECTURE.md](ARCHITECTURE.md)).
* **Tool-Augmented Verification & Citation Grounding:** Integrates live web retrieval into both blind evaluation (`fact_gate`) and bibliographic auditing, catching subtle date, attribution, and edition hallucinations across primary and secondary sources.
* **Reproducible Evaluation Provenance:** Publishes a concise technical paper ([PAPER.md](PAPER.md)), complete machine-readable score trajectories ([results.json](benchmark/results.json), [results_v2_calibrated.json](benchmark/results_v2_calibrated.json)), anonymization keys, runnable evaluation harnesses, a generalized **Six-Gate Content-CI** systems blueprint ([ARCHITECTURE.md](ARCHITECTURE.md)), and a step-by-step replication protocol ([REPLICATION_BRIEF.md](REPLICATION_BRIEF.md)).

---

## Domain Testbed: Civil Service History Corpus at a Glance

Using the 12-prompt examination paper (*Period III.—A.D. 1521–1715*; original sitting: 3 hours, 6 questions at ~30 minutes each) as our concrete evaluation testbed, the pipeline produced:

* **35 Dual-Model Certified Standalone First-Class Essays** (**100% ≥90/100 PASS** on calibrated blind **`claude-fable-5-2`**, mean **91.37/100**, range **90–93**, **0 substantive errors**, and **100% Stage B `gemini-4-neon-xhigh` distinctiveness & consistency PASS**):
  * **12 Baseline Essays** ([general_modern_history_period_iii_answers.md](general_modern_history_period_iii_answers.md)) — classic balanced syntheses calibrated to 30-minute handwritten exam length (574–678 prose words; Q3: 431 words + regional political rough map; blind `claude-fable-5-2` scores **90–93/100**, mean **91.83**).
  * **23 Active Substantive Variant Essays** ([general_modern_history_period_iii_variants.md](general_modern_history_period_iii_variants.md)) — genuinely distinct historiographical theses capable of standing completely on their own as 30-minute exam answers, plus two additional custom rough maps for Question 3 (blind `claude-fable-5-2` scores **90–93/100**, mean **91.13**).
* **13 Archived Specialist Probes** ([archive/archived_specialist_variants.md](archive/archived_specialist_variants.md)) — unmodified commit-`3be6602` specialist essays retired from the active exam corpus after blind cross-model review showed their lenses were too narrow or overlapping to stand alone as 30-minute exam scripts, preserved for methodological transparency alongside full scholarly coverage in `historiography/`.
* **12 Per-Question Historiographical Guides + Master Index** ([historiography/index.md](historiography/index.md)) — mapping all **48 scholarly approaches** (35 active standalone essays + 13 archived specialist threads), explaining validity and exam trade-offs, tracing scholarly genealogies, and providing independently verified **primary and secondary** citations.
* **Cross-Model Blind Benchmark & Calibration Report** ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)) — full 3-Act empirical record documenting Round 1 blind cross-model failure analysis (`r = −0.305`), psychometric rubric calibration via canary probes, targeted rewrites/archiving, Stage B distinctiveness catches, and final 35/35 certification, backed by raw JSON datasets and harnesses in `benchmark/`.
* **Recommended Reading Guide** ([READING_GUIDE.md](READING_GUIDE.md)) — curated directly from the corpus, starting with six high-craft general-reader panoramic histories and progressing topic by topic (Q1–Q12) from accessible overviews to classic monographs and lively primary sources.
* **Multi-Agent Replication Runbook** ([REPLICATION_BRIEF.md](REPLICATION_BRIEF.md)) — full dual-model methodology, calibrated 5×20 standalone grading rubric, Stage B distinctiveness protocol, failure-mode checklist, and automated verification scripts.
* **Short Applied AI Research Paper** ([PAPER.md](PAPER.md)) — concise technical report synthesizing our experimental design, empirical cohort/component/cost results, Six-Gate Content-CI generalization, and seven actionable recommendations for future exercises.
* **Generalized Domain-Agnostic Architecture** ([ARCHITECTURE.md](ARCHITECTURE.md)) — reusable systems blueprint generalizing the exam, prompt selection, adaptive compute budgeting, and decoupled scoring passes into a **Six-Gate Content-CI Control Plane** applicable across academic, legal, policy, and engineering domains.

---

## Directory Structure

```text
civil-service-history-exam/
├── README.md                                       # This overview
├── PAPER.md                                        # Short applied AI research paper: results, generalization & playbook
├── ARCHITECTURE.md                                 # Generalized Six-Gate Content-CI architecture for other fields
├── CROSS_MODEL_BENCHMARK.md                        # 3-Act blind Claude vs. Neon benchmark & certification report
├── READING_GUIDE.md                                # General-reader & topic-by-topic reading roadmap
├── REPLICATION_BRIEF.md                            # Complete dual-model multi-agent workflow & verification runbook
├── general_modern_history_period_iii_answers.md    # 12 dual-certified First-Class baseline essays (indexed)
├── general_modern_history_period_iii_variants.md   # 23 dual-certified First-Class variant essays (indexed)
├── archive/
│   └── archived_specialist_variants.md             # 13 retired specialist probes (unmodified commit-3be6602 drafts)
├── benchmark/
│   ├── results.json                                # Act I: Round 1 uncalibrated 48-essay blind dataset
│   ├── results_v2_calibrated.json                  # Acts II–III: Canary probe, calibrated re-score & 35/35 ledger
│   ├── blind_key.json                              # Act I Script X.Y -> essay ID anonymization key
│   ├── build_blind_packets.py                      # Reproducible anonymized packet generator
│   ├── run_blind_eval.sh                           # Act I isolated /tmp Claude CLI blind runner
│   └── run_calibrated_eval.sh                      # Acts II–III calibrated cross-question 5x20 blind runner
└── historiography/
    ├── index.md                                    # Master index of all 12 historiographical guides
    ├── q01_charles_v_spain.md                      # 2 active (A–B) + 2 archived probes (C–D)
    ├── q02_francis_i_italy.md                      # 3 active (A–C) + 1 archived probe (D)
    ├── q03_swiss_confederation_1521.md             # 3 active (A–C) + 3 custom verified rough maps
    ├── q04_luther_conservative_influence.md        # 4 active (A–D)
    ├── q05_french_renaissance_francis_i.md         # 3 active (A–C) + 1 archived probe (D)
    ├── q06_paul_iv_papacy.md                       # 3 active (A–C) + 1 archived probe (D)
    ├── q07_swedish_history_16th_century.md         # 3 active (A–C) + 2 archived probes (D–E)
    ├── q08_spain_southern_netherlands.md           # 3 active (A–C) + 1 archived probe (D)
    ├── q09_turks_vs_moguls.md                      # 2 active (A–B) + 2 archived probes (C–D)
    ├── q10_counter_reformation_austria.md          # 2 active (A, C) + 2 archived probes (B, D)
    ├── q11_counter_reformation_italy.md            # 4 active (A–D)
    └── q12_henry_iv_economy.md                     # 3 active (A–C) + 1 archived probe (D)
```

---

## Complete 12-Question Index

| Q# | Exam Prompt | Active Essays | Blind Claude Range | Baseline | Active Variants | Archived Probes | Historiographical Guide |
|---:|---|---:|:---:|---|---|---|---|
| **1** | Define the policy of the Emperor Charles V. in Spain. | 2 | 91–92 | [A (92)](general_modern_history_period_iii_answers.md#question-1) | [B (91)](general_modern_history_period_iii_variants.md#q1-b) | [C](archive/archived_specialist_variants.md#q1-c), [D](archive/archived_specialist_variants.md#q1-d) | [q01_charles_v_spain.md](historiography/q01_charles_v_spain.md) |
| **2** | Account for the expulsion of Francis I. from Italy. | 3 | 90–92 | [A (92)](general_modern_history_period_iii_answers.md#question-2) | [B (90)](general_modern_history_period_iii_variants.md#q2-b), [C (92)](general_modern_history_period_iii_variants.md#q2-c) | [D](archive/archived_specialist_variants.md#q2-d) | [q02_francis_i_italy.md](historiography/q02_francis_i_italy.md) |
| **3** | Describe the Swiss confederation, and its allied and subject states at the beginning of your period; illustrating your answer by a rough map. | 3 | 91–93 | [A (93)](general_modern_history_period_iii_answers.md#question-3) | [B (91)](general_modern_history_period_iii_variants.md#q3-b), [C (91)](general_modern_history_period_iii_variants.md#q3-c) | — | [q03_swiss_confederation_1521.md](historiography/q03_swiss_confederation_1521.md) |
| **4** | In what sense is it true that Luther exercised a conservative influence? | 4 | 92–93 | [A (93)](general_modern_history_period_iii_answers.md#question-4) | [B (92)](general_modern_history_period_iii_variants.md#q4-b), [C (92)](general_modern_history_period_iii_variants.md#q4-c), [D (93)](general_modern_history_period_iii_variants.md#q4-d) | — | [q04_luther_conservative_influence.md](historiography/q04_luther_conservative_influence.md) |
| **5** | What were the special characteristics of the French Renaissance? How far was that movement promoted by Francis I.? | 3 | 91–93 | [A (93)](general_modern_history_period_iii_answers.md#question-5) | [B (91)](general_modern_history_period_iii_variants.md#q5-b), [C (92)](general_modern_history_period_iii_variants.md#q5-c) | [D](archive/archived_specialist_variants.md#q5-d) | [q05_french_renaissance_francis_i.md](historiography/q05_french_renaissance_francis_i.md) |
| **6** | Illustrate from the reign of Paul IV. the conflict between the ecclesiastical and the political interests of the Papacy. | 3 | 90–92 | [A (91)](general_modern_history_period_iii_answers.md#question-6) | [B (90)](general_modern_history_period_iii_variants.md#q6-b), [C (92)](general_modern_history_period_iii_variants.md#q6-c) | [D](archive/archived_specialist_variants.md#q6-d) | [q06_paul_iv_papacy.md](historiography/q06_paul_iv_papacy.md) |
| **7** | What are the chief features of Swedish history during the sixteenth century? | 3 | 90–91 | [A (90)](general_modern_history_period_iii_answers.md#question-7) | [B (91)](general_modern_history_period_iii_variants.md#q7-b), [C (90)](general_modern_history_period_iii_variants.md#q7-c) | [D](archive/archived_specialist_variants.md#q7-d), [E](archive/archived_specialist_variants.md#q7-e) | [q07_swedish_history_16th_century.md](historiography/q07_swedish_history_16th_century.md) |
| **8** | Why did Spain retain the sovereignty of the Southern Netherlands? | 3 | 92–93 | [A (92)](general_modern_history_period_iii_answers.md#question-8) | [B (93)](general_modern_history_period_iii_variants.md#q8-b), [C (93)](general_modern_history_period_iii_variants.md#q8-c) | [D](archive/archived_specialist_variants.md#q8-d) | [q08_spain_southern_netherlands.md](historiography/q08_spain_southern_netherlands.md) |
| **9** | To what extent can you compare the work of the Turks in Eastern Europe with that of the Moguls in India? | 2 | 90–91 | [A (90)](general_modern_history_period_iii_answers.md#question-9) | [B (91)](general_modern_history_period_iii_variants.md#q9-b) | [C](archive/archived_specialist_variants.md#q9-c), [D](archive/archived_specialist_variants.md#q9-d) | [q09_turks_vs_moguls.md](historiography/q09_turks_vs_moguls.md) |
| **10** | Trace the history of the Counter Reformation in the hereditary dominions of the German branch of the House of Austria up to the beginning of the Thirty Years' War. | 2 | 90–91 | [A (91)](general_modern_history_period_iii_answers.md#question-10) | [C (90)](general_modern_history_period_iii_variants.md#q10-c) | [B](archive/archived_specialist_variants.md#q10-b), [D](archive/archived_specialist_variants.md#q10-d) | [q10_counter_reformation_austria.md](historiography/q10_counter_reformation_austria.md) |
| **11** | Show the influence of the Counter Reformation on the literature, thought, and art of Italy. | 4 | 90–92 | [A (92)](general_modern_history_period_iii_answers.md#question-11) | [B (90)](general_modern_history_period_iii_variants.md#q11-b), [C (90)](general_modern_history_period_iii_variants.md#q11-c), [D (90)](general_modern_history_period_iii_variants.md#q11-d) | — | [q11_counter_reformation_italy.md](historiography/q11_counter_reformation_italy.md) |
| **12** | How far did Henry IV. restore the economic prosperity of France? | 3 | 90–93 | [A (93)](general_modern_history_period_iii_answers.md#question-12) | [B (90)](general_modern_history_period_iii_variants.md#q12-b), [C (91)](general_modern_history_period_iii_variants.md#q12-c) | [D](archive/archived_specialist_variants.md#q12-d) | [q12_henry_iv_economy.md](historiography/q12_henry_iv_economy.md) |

---

## Start Here: Six Panoramic General-Reader Books

Drawn directly from the corpus's verified bibliography, these six readable, high-craft narrative histories provide an authoritative overview spanning nearly every topic on the paper (for the complete topic-by-topic general-reader and deeper reading roadmap plus six lively primary sources, see [READING_GUIDE.md](READING_GUIDE.md)):

1. **Diarmaid MacCulloch**, *Reformation: Europe's House Divided, 1490–1700* (2003) — **Q3, Q4, Q6, Q7, Q8, Q10, Q11**
2. **Geoffrey Parker**, *Emperor: A New Life of Charles V* (2019) — **Q1, Q2, Q4, Q6, Q8**
3. **J. H. Elliott**, *Imperial Spain, 1469–1716* (1963) — **Q1, Q2, Q8**
4. **R. J. Knecht**, *Renaissance Warrior and Patron: The Reign of Francis I* (1994) — **Q2, Q5**
5. **Peter H. Wilson**, *The Thirty Years War: Europe's Tragedy* (2009) — **Q10** (plus context for **Q7, Q8, Q12**)
6. **Stephen F. Dale**, *The Muslim Empires of the Ottomans, Safavids, and Mughals* (2010) — **Q9**

---

## How This Corpus Was Built, Audited & Dual-Model Certified

### Phase 1–4 Initial Build (`gemini-4-neon-xhigh`)
All initial drafting, examination, and multi-round bibliographic auditing ran inside **Google Antigravity** using **`gemini-4-neon-xhigh`** across 1 coordinator and 7 read-only subagents (`Model: inherit`, `EnableWriteTools: false`, independent live web search), certifying 48 initial essays and 12 historiographical guides (**100% bibliographically audited CLEAN**).

### Cross-Model Blind Testing, Calibration & Final Dual-Model Certification (`claude-fable-5-2` + `gemini-4-neon-xhigh`)
To eliminate same-model priors, non-blind Criterion-6 variant inflation, and re-submission anchoring, we subjected the corpus to a three-act cross-model experiment (full details, canary probes, and 48-essay trajectories in [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md) and [benchmark/results_v2_calibrated.json](benchmark/results_v2_calibrated.json)):

| Stage | Model & Isolation | Key Empirical Result |
| :--- | :--- | :--- |
| **Act I: Round 1 Blind Benchmark** (Commit `3be6602`, 48 essays) | `claude-fable-5-2` (`--effort high`, `/tmp` `--safe-mode`, 0 file tools, 20 `WebSearch` checks via `claude-haiku-5-5`) | **11/48 PASS** (`r = −0.305`); uncovered real factual/map slips (`q2-d` Marignano, `q3-b` Stans, `q9-b` Zulfiqar Khan, `q11-a` Borromini/Bernini, `q11-c` Lilius, `q12-d` *fermiers*) AND exposed our harness’s UK-70/sibling-contrast 91 ceiling. |
| **Act II: Calibration Probe & 40-Essay Re-Score** | `claude-fable-5-2` (`--effort high`, cross-question sharding = 0 siblings/prompt, additive 5×20 rubric, explicit `fact_gate`, fair-play `unconfirmed_by_search`) | Unlocked ceiling (`q12-a` 93, `q8-a` 92, `q4-b` 92) while crushing both known-fail canaries (`q2-d` 74, `q9-d` 77); **10/12 baselines** immediately passed ≥90 with zero rewrites. |
| **Act III: Rewrites, Archiving & Stage B Audit** | **Stage A:** Blind `claude-fable-5-2` (204 V2 `WebSearch` checks, total V1+V2 cost USD 30.93) + **Stage B:** 2 read-only `gemini-4-neon-xhigh` distinctiveness/consistency auditors | Retired **13** non-standalone/overlapping probes to [archive/archived_specialist_variants.md](archive/archived_specialist_variants.md); fixed Stage B catches (`q3-c` Leventina map, `q5-c`/`q7-b` distinctiveness upgrades, `q9-c` Dual-Gate retirement); finalized **35 / 35 active essays at 100% ≥90 Blind PASS** (**mean 91.37**, **26 `CLEAN`**, **9 `MINOR_NUANCE`**, **0 `SUBSTANTIVE_ERROR`**). |
