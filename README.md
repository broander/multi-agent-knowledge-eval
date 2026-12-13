# Multi-Agent Knowledge Synthesis & Cross-Model LLM-as-a-Judge Evaluation

A same-family LLM judge rated all 48 generated history essays 90+, while a blind cross-family judge passed only 11. After recalibrating the grading harness (under which 10 of 12 baselines passed before any edits), archiving 13 variants (narrow, overlapping, or failing after repeated rewrites), and revising 21 of the 35 survivors, 35 of the original 48 essays (73%) cleared ≥90—by LLM judges only, with no human historian panel.

**Domain Testbed:** *British Civil Service Open Competitive Examination — General Modern History (1.), Period III (A.D. 1521–1715)* (inspired by [this post on X by @henrydodds](https://x.com/henrydodds/status/2131727662599360937)).

### Start Here

* **2-Minute Summary:** [EXECUTIVE_SUMMARY.md](docs/EXECUTIVE_SUMMARY.md)
* **Principles & Playbook:** [GROUNDING_PRINCIPLES.md](docs/GROUNDING_PRINCIPLES.md), [PLAYBOOK_CHECKLIST.md](docs/PLAYBOOK_CHECKLIST.md)
* **Research & Data:** [PAPER.md](docs/PAPER.md), [ARCHITECTURE.md](docs/ARCHITECTURE.md), [RESEARCH_ROADMAP.md](docs/RESEARCH_ROADMAP.md), [CROSS_MODEL_BENCHMARK.md](docs/CROSS_MODEL_BENCHMARK.md), [REPLICATION_BRIEF.md](docs/REPLICATION_BRIEF.md), `benchmark/`
* **History Corpus:** [12 baselines](corpus/general_modern_history_period_iii_answers.md), [23 variants](corpus/general_modern_history_period_iii_variants.md), [12 guides](corpus/historiography/index.md), [READING_GUIDE.md](corpus/READING_GUIDE.md)

---

## Applied AI Research Overview

We tested a multi-agent history pipeline across three acts: **Act I** (uncalibrated blind audit of 48 drafts), **Act II** (canary calibration and pre-fix re-score), and **Act III** (rewrites, archiving, and dual-stage audit). Full metrics live in [Experimental Summary](#experimental-summary).

### Key Findings

* **Cross-Family Disagreement & Confounds:** Act I changed judge family, blinding, and rubric simultaneously on one model pair, so `r = −0.305` (95% CI `[−0.542, −0.023]`) cannot isolate model family alone; it largely reflects between-cohort mean differences, while within-cohort correlations were weak and mixed in sign (`baseline −0.323`, `initial +0.146`, `expansion −0.101`). Because 10/12 baselines passed unedited once the harness was recalibrated (vs. 4/12 in Act I), much of the 11/48 headline reflected the Act I harness rather than essay quality or judge family alone ([CROSS_MODEL_BENCHMARK.md](docs/CROSS_MODEL_BENCHMARK.md)).
* **Calibrated Standalone Harness:** Act II kept anonymized packets ([build_blind_packets.py](benchmark/build_blind_packets.py)) while adding cross-question sharding (`≤1`/question/call), a code-summed `5 × 20` rubric, a hard `fact_gate`, and an `unconfirmed_by_search` buffer ([run_calibrated_eval.sh](benchmark/run_calibrated_eval.sh)); after these bundled, un-ablated harness changes, scores up to `93` appeared (`q12-a` pre-fix).
* **Baseline Convergence & Prose Craft:** Variants rewritten to satisfy a blind standalone judge risked converging toward the baseline answer; pairing blind **Stage A** (`claude-fable-5-2`) with sibling-aware **Stage B** (`gemini-4-neon`, xhigh effort) caught convergence (`q5-c`, `q7-b`, `q9-c`) and a map inversion (`q3-c`). Separately, `exam_craft_and_pacing` finished lowest (`17.43/20`) and was no higher on rewritten scripts (`17.38`, `n=21`) than on unedited ones (`17.50`, `n=14`)—comparing different script sets, not before/after.

### Grounding Principles & Repo Departures

[GROUNDING_PRINCIPLES.md](docs/GROUNDING_PRINCIPLES.md) connects this benchmark to external research across six tensions: four exercised here (criteria drift/recalibration, prose-craft rubric pressure, parametric-first grounding + post-hoc verification, minimal workflows/stop-loss) and two external-research-only extensions never tested on this history corpus (fact–persuasion decoupling, brainstorming-only personas; see [PLAYBOOK_CHECKLIST.md](docs/PLAYBOOK_CHECKLIST.md) and [RESEARCH_ROADMAP.md](docs/RESEARCH_ROADMAP.md)). This run departed from those principles in three ways: up to 4 rewrite rounds against a rubric including craft, authoring-family Stage B, and a 7-subagent initial build.

### Scope, Provenance & Limitations

* **LLM-Only:** All content and grades came from `gemini-4-neon-xhigh` and `claude-fable-5-2` (`claude-haiku-5-5` `WebSearch`) under human direction; **no human historians graded essays or audited guides**. Stage B ran on authoring-family `gemini-4-neon-xhigh`, not a third family.
* **Spot-Checking, Isolation & Survivorship:** Averaging ~2 searches per V2 pass is spot-checking, not exhaustive fact verification (`q3-c`'s map inversion slipped past blind Stage A). `--safe-mode` disables customizations while isolation comes from `/tmp` and tool restrictions (`--tools "WebSearch"`, zero file tools). Survivors reflect archiving 13 variants and up to 4 rewrite rounds (`10/35` sit at `90`; `pass^k` repeatability unmeasured).
* **Cost Scope:** **USD 0.88/survivor** divides total Claude spend (including the 13 archived scripts) across the 35 survivors, excluding authoring, rewrites, Stage B, and human time.

---

## Experimental Summary

**Initial Build (`gemini-4-neon-xhigh`):** 1 coordinator + 7 read-only subagents (`EnableWriteTools: false`, web search) drafted and same-family graded 48 essays (12 baselines, 23 initial variants, 13 Phase 4 expansion variants; mean `92.58`, `90–96`) and 12 guides.

| Act | Scope, Passes, Searches & Spend | Key Empirical Result |
| :--- | :--- | :--- |
| **Act I: Uncalibrated Blind Audit** (Commit `3be6602`, 48 essays) | `claude-fable-5-2` (`--effort high`, `/tmp`, zero file tools, `WebSearch` via `claude-haiku-5-5`): **48** passes, **20** searches, **USD 6.41** | **11/48 PASS (22.9%)**, `ρ = −0.338`, `1/12` top-essay agreement; Phase 4 expansion variants scored lowest (`83.23` vs. `93.85` same-family). Caught factual/map slips (`q2-d`, `q3-b`, `q9-b`, `q11-a`, `q11-c`, `q12-d`); no script scored above `91`. |
| **Act II: Canary Probe & Pre-Fix Re-Score** (40 then-remaining candidates + 2 archived controls) | Calibrated `claude-fable-5-2`: **42** passes, **67** searches, **USD 9.03** | Anchors reached `92–93` while known-fail controls dropped (`q2-d` 74, `q9-d` 77). **10/12 baselines** (and **5/28 variants**: **4/23** initial, **1/5** expansion) passed `≥90` before any edits (`14` of the `15` stayed unedited; `q11-a` took optional polish to `CLEAN`). |
| **Act III: Rewrites, Archiving & Dual-Stage Audit** | **Stage A** (`claude-fable-5-2`): **58** judge calls, **137** searches, **USD 15.49** + **Stage B** (2 read-only `gemini-4-neon` auditors) | Resolved Stage B overlap and map catches; **35 of 48 originals (73%)** survive as the active corpus—all **35/35** cleared `≥90` (mean **91.37**, `90–93`; **26 `CLEAN`**, **9 `MINOR_NUANCE`**, **0 `SUBSTANTIVE_ERROR`**) and **23/23** active variants passed Stage B. |

* **Combined Blind Totals:** Acts II–III (V2) = **100 judge calls, 204 searches, USD 24.52**; Acts I–III (V1+V2) = **148 judge calls, 224 searches, USD 30.93** (**USD 0.88/survivor** across the 35 final essays, blind Claude spend only).
* **13-Script Retirements (`6 + 2 + 5 = 13`):** **6** archived after Act I without V2 scoring (`q5-d`, `q6-d`, `q7-d`, `q7-e`, `q10-d`, `q12-d`); **2** already-archived probes (`q2-d`, `q9-d`) run as Act II canary controls; **5** retired during Act III rewrites/Stage B (`q1-c`, `q1-d`, `q8-d`, `q9-c`, `q10-b`)—preserved in [archived_specialist_variants.md](corpus/archive/archived_specialist_variants.md).

---

## Reproduce

* **Prerequisites:** Python 3 and `claude` CLI with API access for blind scoring (plus Gemini access to replicate authoring or Stage B; details in [REPLICATION_BRIEF.md](docs/REPLICATION_BRIEF.md)).
* **Run (re-scores the current 35-essay active corpus across 7 cross-question packets):** `python3 benchmark/build_blind_packets.py --out-dir /tmp/blind_packets --seed 42`, then loop `./benchmark/run_calibrated_eval.sh /tmp/blind_packets/blind_cross_p01.md /tmp/out_p01.json fable` through `p07` (scores will vary run-to-run because `pass^k` repeatability was not measured).
* **Expected Cost:** ~USD 9 for a 35-essay calibrated re-score (~USD 0.25/eval); the historical ~USD 31 / 148-call total included Act I (`run_blind_eval.sh` on commit `3be6602`) and intermediate Act III rewrites, excluding authoring and Stage B.

---

## Corpus & Directory Structure

Active corpus: **12 baselines** (`574–678` words; `q3-a: 440` + map; blind mean `91.83`), **23 active variants** (`524–651` words; `q3-b: 445`, `q3-c: 432` + maps; blind mean `91.13`), **13 archived commit-`3be6602` drafts** ([archived_specialist_variants.md](corpus/archive/archived_specialist_variants.md)), **12 LLM-audited guides** ([historiography/index.md](corpus/historiography/index.md)), and [READING_GUIDE.md](corpus/READING_GUIDE.md).

```text
multi-agent-knowledge-eval/
├── README.md
├── docs/
│   ├── EXECUTIVE_SUMMARY.md       # Summary
│   ├── GROUNDING_PRINCIPLES.md    # Six tensions
│   ├── PLAYBOOK_CHECKLIST.md      # Checklist
│   ├── PAPER.md                   # Short paper
│   ├── ARCHITECTURE.md            # Six-Gate CI
│   ├── RESEARCH_ROADMAP.md        # Roadmap
│   ├── CROSS_MODEL_BENCHMARK.md   # 3-Act benchmark
│   └── REPLICATION_BRIEF.md       # Runbook
├── corpus/
│   ├── general_modern_history_period_iii_answers.md
│   ├── general_modern_history_period_iii_variants.md
│   ├── READING_GUIDE.md
│   ├── archive/archived_specialist_variants.md
│   └── historiography/            # index.md + q01–q12
└── benchmark/
    ├── results.json               # Act I log
    ├── results_v2_calibrated.json # V2 35/35 log
    ├── blind_key.json
    ├── build_blind_packets.py
    ├── run_blind_eval.sh
    └── run_calibrated_eval.sh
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
