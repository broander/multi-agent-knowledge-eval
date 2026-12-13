# Multi-Agent Knowledge Synthesis & Cross-Model LLM-as-a-Judge Evaluation

**Applied AI Research Case Study** | **Domain Testbed:** *British Civil Service Open Competitive Examination — General Modern History (1.), Period III (A.D. 1521–1715)*

> **Origin:** Inspired by [this post on X by @henrydodds](https://x.com/henrydodds/status/2131727662599360937) sharing a photograph of an original late-nineteenth/early-twentieth-century examination paper, used here as a demanding, high-precision testbed for multi-agent generation and blind LLM evaluation.

### Quick Navigation
* **Want the 2-Minute Plain-English Summary?** Start with [EXECUTIVE_SUMMARY.md](docs/EXECUTIVE_SUMMARY.md) (jargon-free overview of what we built, what went wrong, what fixed it, and why it generalizes).
* **Building a New AI Synthesis / Persuasion Project?** Copy the step-by-step operational checklist (including commonly missed traps) in [PLAYBOOK_CHECKLIST.md](docs/PLAYBOOK_CHECKLIST.md).
* **Here for Applied AI / Evaluation Research?** Read the short paper ([PAPER.md](docs/PAPER.md)), the generalized **Six-Gate Content-CI** blueprint ([ARCHITECTURE.md](docs/ARCHITECTURE.md)), the literature comparison & scaling/persuasion roadmap ([RESEARCH_ROADMAP.md](docs/RESEARCH_ROADMAP.md)), the full 3-Act empirical report ([CROSS_MODEL_BENCHMARK.md](docs/CROSS_MODEL_BENCHMARK.md)), and the runnable harnesses & JSON datasets in `benchmark/`.
* **Here for Early Modern European History?** Start with the 12 baseline essays ([answers](corpus/general_modern_history_period_iii_answers.md)), 23 distinct variant essays ([variants](corpus/general_modern_history_period_iii_variants.md)), 12 per-question historiographical guides ([historiography/index.md](corpus/historiography/index.md)), or the general-reader book guide ([READING_GUIDE.md](corpus/READING_GUIDE.md)).

---

## Applied AI Research Overview

This repository is an empirical applied AI research case study investigating a core challenge in **multi-agent synthetic knowledge generation** and **LLM-as-a-Judge evaluation**:

> *How can an agentic workflow produce a diverse, multi-perspective corpus of expert-level long-form answers—where every active item is factually grounded, genuinely distinct, and standalone top-tier—without falling prey to self-preference bias, judge scale compression, hallucinated citations, or mode collapse during iterative refinement?*

Starting from 48 multi-agent generated essays that scored 100% First-Class (90–96/100) under same-family evaluation (`gemini-4-neon-xhigh`), we ran 148 blind cross-family evaluations (`claude-fable-5-2`), 224 live tool-augmented verification searches (`claude-haiku-5-5`), psychometric rubric calibration, bounded iterative refinement, and sibling-aware distinctiveness auditing. The repository documents and implements six standard applied AI research methods:

* **Cross-Family LLM-as-a-Judge & Self-Preference Bias:** Measures intra-family evaluation failure—initial same-family subagent scores correlated **negatively** (`Pearson r = −0.305`, `Spearman ρ = −0.338`, `1/12` top-essay agreement) with blind cross-family scores, exposing real factual/cartographic errors and showing that narrow Phase 4 gap-fillers scored *highest* intra-family (**93.85**) yet *lowest* blind (**83.23**) ([CROSS_MODEL_BENCHMARK.md](docs/CROSS_MODEL_BENCHMARK.md)).
* **Zero-Leakage Judge Isolation & Debiasing:** Eliminates context contamination and listwise **sibling-contrast bias** using stateless, sandboxed CLI subprocesses outside the repository tree (`/tmp`), double-blind anonymization ([build_blind_packets.py](benchmark/build_blind_packets.py)), and **cross-question sharding** (`≤1` script per prompt per judge call).
* **Rubric Calibration via Decomposed Scoring & Canary Controls:** Diagnoses and resolves **holistic ceiling compression** (an artificial 91/100 cap from scale collision) using a deterministic **`5 × 20` decomposed additive rubric**, a hard tool-verified **`fact_gate`**, a fair-play `unconfirmed_by_search` buffer, and **stratified canary validation** (positive anchors + negative controls) before scaling re-evaluation ([run_calibrated_eval.sh](benchmark/run_calibrated_eval.sh)).
* **Quality–Diversity Dual-Gate Optimization (Preventing Mode Collapse):** Iterative rewriting against a blind standalone judge pulls variants toward baseline paraphrases (**the Convergence Trap**). Pairing **Stage A (blind standalone quality & factual gating)** with **Stage B (sibling-aware distinctiveness & cross-corpus consistency auditing)**—plus stop-loss rewrite caps and principled archiving of Pareto-dominated probes—balances both objectives cleanly.
* **Generalized Six-Gate Content-CI Architecture:** Abstracts the exam paper, prompt/variant selection, adaptive compute budgeting, and decoupled scoring passes into a reusable **Content-CI verification middleware** applicable across humanities, law, economics, policy, and engineering RFCs ([ARCHITECTURE.md](docs/ARCHITECTURE.md)).
* **Reproducible Research Artifacts:** Full short technical paper with cited literature review ([PAPER.md](docs/PAPER.md)), scaling & persuasive-synthesis roadmap ([RESEARCH_ROADMAP.md](docs/RESEARCH_ROADMAP.md)), immutable JSON score trajectories ([results.json](benchmark/results.json), [results_v2_calibrated.json](benchmark/results_v2_calibrated.json)), anonymization keys, runnable evaluation harnesses, and a step-by-step replication runbook ([REPLICATION_BRIEF.md](docs/REPLICATION_BRIEF.md)).
* **What Comes Next (Scaling & Persuasive Synthesis):** [RESEARCH_ROADMAP.md](docs/RESEARCH_ROADMAP.md) maps this work against 2023–2026 evaluation literature—identifying next-step upgrades for 10–100× scale (multi-family **PoLL** juries, **Claimify**/**VeriFastScore** claim extraction, **Calibrated PPI** + **AltRA-Test** human anchoring, and **ATLAS** IRT adaptive pruning) and concrete verification gates for **persuasive knowledge synthesis** (speaker voice & anti-"AI slop", incentive-grounded skeptical stakeholder panels, epistemic calibration, anti-cherry-picking, and multi-turn belief durability).

### Scope, Provenance & Limitations
To represent this work fairly and transparently:
* **AI-Authored & AI-Evaluated Under Human Direction:** All essays, historiographical guides, and blind grades were produced by LLMs (`gemini-4-neon-xhigh` for authoring, bibliographic auditing, and Stage B distinctiveness/consistency audits; `claude-fable-5-2` + `claude-haiku-5-5` `WebSearch` for all blind standalone evaluations) under human experimental design, rubric governance, and oversight. **No external human historian grading panel has evaluated the corpus.**
* **What "Dual-Model Certified" Means:** Every one of the **35 active essays** cleared both **(Stage A)** calibrated blind `claude-fable-5-2` evaluation (`≥90/100`, `0` verifiable `SUBSTANTIVE_ERROR` across 224 live web searches) and **(Stage B)** read-only sibling-aware `gemini-4-neon-xhigh` distinctiveness & consistency auditing—after **13** narrow or overlapping specialist probes were retired unmodified to `corpus/archive/` rather than forced through endless rewrites.
* **Experimental Boundaries:** This study evaluates one authoring-vs.-judging model pair across **148** blind script evaluations (**USD 30.93** total cross-model API spend, or **USD 0.88** per final dual-certified essay). Expanding to a multi-family jury panel and blinded human-expert calibration anchors is noted as future work in [PAPER.md](docs/PAPER.md).

---

## Domain Testbed: Civil Service History Corpus

Using the 12-prompt examination paper (*General Modern History (1.), Period III.—A.D. 1521–1715*; original human sitting: 3 hours, 6 of 12 questions at ~30 minutes each) as a concrete testbed, the pipeline produced a four-layer scholarly corpus:

* **Layer 1 — 12 Canonical Baseline Essays** ([general_modern_history_period_iii_answers.md](corpus/general_modern_history_period_iii_answers.md)): Balanced standalone syntheses calibrated to 30-minute handwritten exam length (574–678 prose words; Q3: 440 prose words + regional political ASCII rough map; blind `claude-fable-5-2` **90–93/100**, mean **91.83**).
* **Layer 2 — 23 Active Substantive Variant Essays** ([general_modern_history_period_iii_variants.md](corpus/general_modern_history_period_iii_variants.md)): Distinct historiographical frameworks capable of standing on their own as complete 30-minute exam scripts (524–651 prose words; Q3 variants: 445 and 432 prose words + two additional custom ASCII rough maps; blind `claude-fable-5-2` **90–93/100**, mean **91.13**; **100%** Stage B distinctiveness PASS).
* **Layer 3 — 13 Archived Specialist Probes** ([archive/archived_specialist_variants.md](corpus/archive/archived_specialist_variants.md)): Unmodified commit-`3be6602` drafts retired from the active exam corpus after blind cross-model and Dual-Gate review showed their specialist angles were too narrow or overlapping to stand alone, preserved with score histories and archival rationale.
* **Layer 4 — 12 Historiographical Guides & Curated Reading Roadmap** ([historiography/index.md](corpus/historiography/index.md), [READING_GUIDE.md](corpus/READING_GUIDE.md)): Per-question guides mapping all **48 scholarly approaches** (35 active + 13 archived) to independently web-verified **primary and secondary** authorities, paired with a general-reader-first book guide.

---

## Directory Structure

```text
multi-agent-knowledge-eval/
├── README.md                                           # Root overview & quick navigation
├── docs/                                               # Research paper, architecture, playbook & reports
│   ├── EXECUTIVE_SUMMARY.md                            # Plain-English, jargon-free 2-minute executive summary
│   ├── PAPER.md                                        # Short applied AI research paper: literature, results & roadmap
│   ├── ARCHITECTURE.md                                 # Generalized Six-Gate Content-CI architecture for other fields
│   ├── PLAYBOOK_CHECKLIST.md                           # Practical 6-phase outline & checklist for new synthesis/persuasion projects
│   ├── RESEARCH_ROADMAP.md                             # 2023–2026 literature gaps, large-scale design & persuasion gates
│   ├── CROSS_MODEL_BENCHMARK.md                        # 3-Act blind Claude vs. Neon benchmark & certification report
│   └── REPLICATION_BRIEF.md                            # Step-by-step dual-model multi-agent workflow & verification runbook
├── corpus/                                             # Concrete History Period III exam testbed & verified guides
│   ├── general_modern_history_period_iii_answers.md    # 12 dual-certified First-Class baseline essays (indexed)
│   ├── general_modern_history_period_iii_variants.md   # 23 dual-certified First-Class variant essays (indexed)
│   ├── READING_GUIDE.md                                # General-reader & topic-by-topic reading roadmap
│   ├── archive/
│   │   └── archived_specialist_variants.md             # 13 retired specialist probes (unmodified commit-3be6602 drafts)
│   └── historiography/
│       ├── index.md                                    # Master index of all 12 historiographical guides
│       ├── q01_charles_v_spain.md                      # 2 active (A–B) + 2 archived probes (C–D)
│       ├── q02_francis_i_italy.md                      # 3 active (A–C) + 1 archived probe (D)
│       ├── q03_swiss_confederation_1521.md             # 3 active (A–C) + 3 custom verified rough maps
│       ├── q04_luther_conservative_influence.md        # 4 active (A–D)
│       ├── q05_french_renaissance_francis_i.md         # 3 active (A–C) + 1 archived probe (D)
│       ├── q06_paul_iv_papacy.md                       # 3 active (A–C) + 1 archived probe (D)
│       ├── q07_swedish_history_16th_century.md         # 3 active (A–C) + 2 archived probes (D–E)
│       ├── q08_spain_southern_netherlands.md           # 3 active (A–C) + 1 archived probe (D)
│       ├── q09_turks_vs_moguls.md                      # 2 active (A–B) + 2 archived probes (C–D)
│       ├── q10_counter_reformation_austria.md          # 2 active (A, C) + 2 archived probes (B, D)
│       ├── q11_counter_reformation_italy.md            # 4 active (A–D)
│       └── q12_henry_iv_economy.md                     # 3 active (A–C) + 1 archived probe (D)
└── benchmark/                                          # Executable harnesses & immutable JSON provenance logs
    ├── results.json                                    # Act I: Round 1 uncalibrated 48-essay blind dataset
    ├── results_v2_calibrated.json                      # Acts II–III: Canary probe, calibrated re-score & 35/35 ledger
    ├── blind_key.json                                  # Act I Script X.Y -> essay ID anonymization key
    ├── build_blind_packets.py                          # Reproducible anonymized packet generator (V2 cross-question & V1)
    ├── run_blind_eval.sh                               # Act I isolated /tmp Claude CLI blind runner
    └── run_calibrated_eval.sh                          # Acts II–III calibrated cross-question 5x20 blind runner
```

---

## Complete 12-Question Index

| Q# | Exam Prompt | Active Essays | Blind Claude Range | Baseline | Active Variants | Archived Probes | Historiographical Guide |
|---:|---|---:|:---:|---|---|---|---|
| **1** | Define the policy of the Emperor Charles V. in Spain. | 2 | 91–92 | [A (92)](corpus/general_modern_history_period_iii_answers.md#question-1) | [B (91)](corpus/general_modern_history_period_iii_variants.md#q1-b) | [C](corpus/archive/archived_specialist_variants.md#q1-c), [D](corpus/archive/archived_specialist_variants.md#q1-d) | [q01_charles_v_spain.md](corpus/historiography/q01_charles_v_spain.md) |
| **2** | Account for the expulsion of Francis I. from Italy. | 3 | 90–92 | [A (92)](corpus/general_modern_history_period_iii_answers.md#question-2) | [B (90)](corpus/general_modern_history_period_iii_variants.md#q2-b), [C (92)](corpus/general_modern_history_period_iii_variants.md#q2-c) | [D](corpus/archive/archived_specialist_variants.md#q2-d) | [q02_francis_i_italy.md](corpus/historiography/q02_francis_i_italy.md) |
| **3** | Describe the Swiss confederation, and its allied and subject states at the beginning of your period; illustrating your answer by a rough map. | 3 | 91–93 | [A (93)](corpus/general_modern_history_period_iii_answers.md#question-3) | [B (91)](corpus/general_modern_history_period_iii_variants.md#q3-b), [C (91)](corpus/general_modern_history_period_iii_variants.md#q3-c) | — | [q03_swiss_confederation_1521.md](corpus/historiography/q03_swiss_confederation_1521.md) |
| **4** | In what sense is it true that Luther exercised a conservative influence? | 4 | 92–93 | [A (93)](corpus/general_modern_history_period_iii_answers.md#question-4) | [B (92)](corpus/general_modern_history_period_iii_variants.md#q4-b), [C (92)](corpus/general_modern_history_period_iii_variants.md#q4-c), [D (93)](corpus/general_modern_history_period_iii_variants.md#q4-d) | — | [q04_luther_conservative_influence.md](corpus/historiography/q04_luther_conservative_influence.md) |
| **5** | What were the special characteristics of the French Renaissance? How far was that movement promoted by Francis I.? | 3 | 91–93 | [A (93)](corpus/general_modern_history_period_iii_answers.md#question-5) | [B (91)](corpus/general_modern_history_period_iii_variants.md#q5-b), [C (92)](corpus/general_modern_history_period_iii_variants.md#q5-c) | [D](corpus/archive/archived_specialist_variants.md#q5-d) | [q05_french_renaissance_francis_i.md](corpus/historiography/q05_french_renaissance_francis_i.md) |
| **6** | Illustrate from the reign of Paul IV. the conflict between the ecclesiastical and the political interests of the Papacy. | 3 | 90–92 | [A (91)](corpus/general_modern_history_period_iii_answers.md#question-6) | [B (90)](corpus/general_modern_history_period_iii_variants.md#q6-b), [C (92)](corpus/general_modern_history_period_iii_variants.md#q6-c) | [D](corpus/archive/archived_specialist_variants.md#q6-d) | [q06_paul_iv_papacy.md](corpus/historiography/q06_paul_iv_papacy.md) |
| **7** | What are the chief features of Swedish history during the sixteenth century? | 3 | 90–91 | [A (90)](corpus/general_modern_history_period_iii_answers.md#question-7) | [B (91)](corpus/general_modern_history_period_iii_variants.md#q7-b), [C (90)](corpus/general_modern_history_period_iii_variants.md#q7-c) | [D](corpus/archive/archived_specialist_variants.md#q7-d), [E](corpus/archive/archived_specialist_variants.md#q7-e) | [q07_swedish_history_16th_century.md](corpus/historiography/q07_swedish_history_16th_century.md) |
| **8** | Why did Spain retain the sovereignty of the Southern Netherlands? | 3 | 92–93 | [A (92)](corpus/general_modern_history_period_iii_answers.md#question-8) | [B (93)](corpus/general_modern_history_period_iii_variants.md#q8-b), [C (93)](corpus/general_modern_history_period_iii_variants.md#q8-c) | [D](corpus/archive/archived_specialist_variants.md#q8-d) | [q08_spain_southern_netherlands.md](corpus/historiography/q08_spain_southern_netherlands.md) |
| **9** | To what extent can you compare the work of the Turks in Eastern Europe with that of the Moguls in India? | 2 | 90–91 | [A (90)](corpus/general_modern_history_period_iii_answers.md#question-9) | [B (91)](corpus/general_modern_history_period_iii_variants.md#q9-b) | [C](corpus/archive/archived_specialist_variants.md#q9-c), [D](corpus/archive/archived_specialist_variants.md#q9-d) | [q09_turks_vs_moguls.md](corpus/historiography/q09_turks_vs_moguls.md) |
| **10** | Trace the history of the Counter Reformation in the hereditary dominions of the German branch of the House of Austria up to the beginning of the Thirty Years' War. | 2 | 90–91 | [A (91)](corpus/general_modern_history_period_iii_answers.md#question-10) | [C (90)](corpus/general_modern_history_period_iii_variants.md#q10-c) | [B](corpus/archive/archived_specialist_variants.md#q10-b), [D](corpus/archive/archived_specialist_variants.md#q10-d) | [q10_counter_reformation_austria.md](corpus/historiography/q10_counter_reformation_austria.md) |
| **11** | Show the influence of the Counter Reformation on the literature, thought, and art of Italy. | 4 | 90–92 | [A (92)](corpus/general_modern_history_period_iii_answers.md#question-11) | [B (90)](corpus/general_modern_history_period_iii_variants.md#q11-b), [C (90)](corpus/general_modern_history_period_iii_variants.md#q11-c), [D (90)](corpus/general_modern_history_period_iii_variants.md#q11-d) | — | [q11_counter_reformation_italy.md](corpus/historiography/q11_counter_reformation_italy.md) |
| **12** | How far did Henry IV. restore the economic prosperity of France? | 3 | 90–93 | [A (93)](corpus/general_modern_history_period_iii_answers.md#question-12) | [B (90)](corpus/general_modern_history_period_iii_variants.md#q12-b), [C (91)](corpus/general_modern_history_period_iii_variants.md#q12-c) | [D](corpus/archive/archived_specialist_variants.md#q12-d) | [q12_henry_iv_economy.md](corpus/historiography/q12_henry_iv_economy.md) |

---

## Start Here: Six Panoramic General-Reader Books

Drawn directly from the corpus's verified bibliography, these six readable, high-craft narrative histories provide an authoritative overview spanning nearly every topic on the paper (for the complete topic-by-topic general-reader and deeper reading roadmap plus six lively primary sources, see [READING_GUIDE.md](corpus/READING_GUIDE.md)):

1. **Diarmaid MacCulloch**, *Reformation: Europe's House Divided, 1490–1700* (2003) — **Q3, Q4, Q6, Q7, Q8, Q10, Q11**
2. **Geoffrey Parker**, *Emperor: A New Life of Charles V* (2019) — **Q1, Q2, Q4, Q6, Q8**
3. **J. H. Elliott**, *Imperial Spain, 1469–1716* (1963) — **Q1, Q2, Q8**
4. **R. J. Knecht**, *Renaissance Warrior and Patron: The Reign of Francis I* (1994) — **Q2, Q5**
5. **Peter H. Wilson**, *The Thirty Years War: Europe's Tragedy* (2009) — **Q10** (plus context for **Q7, Q8, Q12**)
6. **Stephen F. Dale**, *The Muslim Empires of the Ottomans, Safavids, and Mughals* (2010) — **Q9**

---

## Experimental Summary: Build, Calibration & Dual-Model Certification

### Phases 1–4 — Initial Multi-Agent Corpus Build (`gemini-4-neon-xhigh`)
Initial drafting, same-family examination, and multi-round bibliographic auditing ran inside **Google Antigravity** using **`gemini-4-neon-xhigh`** across 1 coordinator and 7 read-only subagents (`Model: inherit`, `EnableWriteTools: false`, live web search), certifying 48 initial essays (12 baselines, 23 initial variants, 13 expansion variants; mean **92.58**) and 12 bibliographically audited historiographical guides.

### Acts I–III — Blind Cross-Model Audit, Calibration & Dual-Gate Certification (`claude-fable-5-2` + `gemini-4-neon-xhigh`)

| Stage | Model & Isolation | Key Empirical Result |
| :--- | :--- | :--- |
| **Act I: Round 1 Blind Benchmark** (Commit `3be6602`, 48 essays) | `claude-fable-5-2` (`--effort high`, `/tmp` `--safe-mode`, 0 file tools, 20 `WebSearch` checks via `claude-haiku-5-5`, USD 6.41) | **11/48 PASS (22.9%)**, `r = −0.305` (`ρ = −0.338`); caught real factual/map slips (`q2-d`, `q3-b`, `q9-b`, `q11-a`, `q11-c`, `q12-d`) AND exposed a harness-induced UK-70/sibling-contrast 91 ceiling. |
| **Act II: Canary Probe & 40-Essay Calibrated Re-Score** | `claude-fable-5-2` (`--effort high`, cross-question sharding = 0 siblings/call, `5 × 20` additive rubric, hard `fact_gate`, fair-play `unconfirmed_by_search`; 67 searches, USD 9.03) | Canary probe unlocked strong anchors (`q12-a` 93, `q8-a` 92, `q4-b` 92) while crushing both known-fail canaries (`q2-d` 74, `q9-d` 77); **10/12 baselines** immediately passed ≥90 with zero rewrites. |
| **Act III: Rewrites, Archiving & Stage B Distinctiveness Audit** | **Stage A:** Blind `claude-fable-5-2` (204 total V2 searches; total V1+V2 cost USD 30.93) + **Stage B:** 2 read-only `gemini-4-neon-xhigh` sibling-aware auditors | Retired **13** narrow/overlapping probes (10 of 13 Phase 4 expansion variants + 3 initial variants) to [archive/archived_specialist_variants.md](corpus/archive/archived_specialist_variants.md); fixed Stage B catches (`q3-c` map, `q5-c`/`q7-b` overlap, `q9-c` Dual-Gate retirement); finalized **35 / 35 active essays at 100% ≥90 Blind PASS** (**mean 91.37**, **26 `CLEAN`**, **9 `MINOR_NUANCE`**, **0 `SUBSTANTIVE_ERROR`**). |
