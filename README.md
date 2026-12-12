# General Modern History (1.), Period III (A.D. 1521–1715) — Civil Service Examination Corpus

A complete, independently examined and bibliographically audited scholarly companion to a late-nineteenth/early-twentieth-century **British Civil Service Open Competitive Examination** paper (*General Modern History (1.), Period III.—A.D. 1521–1715*; 12 prompts; original sitting: 3 hours, 6 questions at ~30 minutes each).

> **Origin:** Inspired by [this post on X by @henrydodds](https://x.com/henrydodds/status/2131727662599360937) sharing a photograph of the original examination paper.

---

## Corpus at a Glance

* **48 First-Class Certified Essays** (strictly graded **90–96/100**; overall mean **92.58/100**):
  * **12 Baseline Essays** ([general_modern_history_period_iii_answers.md](general_modern_history_period_iii_answers.md)) — classic balanced syntheses calibrated to 30-minute handwritten exam length (574–678 prose words; Q3: 431 words + regional political rough map; scores 91–95/100, mean **92.58**).
  * **36 Substantive Variant Essays** ([general_modern_history_period_iii_variants.md](general_modern_history_period_iii_variants.md)) — genuinely distinct historiographical theses, causal frameworks, and two additional custom rough maps for Question 3 (535–643 prose words; Q3: 430 and 411 words + maps; scores 90–96/100, mean **92.58**).
* **12 Per-Question Historiographical Guides + Master Index** ([historiography/index.md](historiography/index.md)) — comparing all 3–5 interpretive lines per question, explaining why each is valid (including exam caveats), tracing its scholarly genealogy, and providing independently verified **primary and secondary** citations linked to every certified essay (**100% independently audited CLEAN**).
* **Recommended Reading Guide** ([READING_GUIDE.md](READING_GUIDE.md)) — curated directly from the corpus, starting with six high-craft general-reader panoramic histories and progressing topic by topic (Q1–Q12) from accessible overviews to classic scholarly monographs and lively primary sources.
* **Multi-Agent Replication Runbook** ([REPLICATION_BRIEF.md](REPLICATION_BRIEF.md)) — full methodology, sharded examiner/auditor architecture, grading rubric, failure-mode checklist, and Python verification scripts enabling a fresh team of agents to repeat this workflow on any comparable examination paper.
* **Cross-Model Blind Benchmark** ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)) — follow-up blind re-scoring of all 48 essays by Anthropic’s **`claude-fable-5-2`** (`--effort high`, isolated in `/tmp` with anonymized scripts, zero filesystem access, and live web verification), plus raw JSON results and reproducible harness in [benchmark/](benchmark/results.json).

---

## Directory Structure

```text
civil-service-history-exam/
├── README.md                                       # This overview
├── CROSS_MODEL_BENCHMARK.md                        # Blind Claude vs. Neon 48-essay re-scoring report
├── READING_GUIDE.md                                # General-reader & topic-by-topic reading roadmap
├── REPLICATION_BRIEF.md                            # Complete multi-agent workflow & verification runbook
├── general_modern_history_period_iii_answers.md    # 12 certified First-Class baseline essays (indexed)
├── general_modern_history_period_iii_variants.md   # 36 certified First-Class variant essays (indexed)
├── benchmark/
│   ├── results.json                                # Full 48-essay structured blind evaluation dataset
│   ├── blind_key.json                              # Exact Script X.Y -> essay ID anonymization key
│   ├── build_blind_packets.py                      # Reproducible anonymized packet generator
│   └── run_blind_eval.sh                           # Isolated /tmp Claude CLI blind grading runner
└── historiography/
    ├── index.md                                    # Master index of all 12 historiographical guides
    ├── q01_charles_v_spain.md                      # 4 lines (A–D)
    ├── q02_francis_i_italy.md                      # 4 lines (A–D)
    ├── q03_swiss_confederation_1521.md             # 3 lines (A–C) + 3 custom rough maps
    ├── q04_luther_conservative_influence.md        # 4 lines (A–D)
    ├── q05_french_renaissance_francis_i.md         # 4 lines (A–D)
    ├── q06_paul_iv_papacy.md                       # 4 lines (A–D)
    ├── q07_swedish_history_16th_century.md         # 5 lines (A–E)
    ├── q08_spain_southern_netherlands.md           # 4 lines (A–D)
    ├── q09_turks_vs_moguls.md                      # 4 lines (A–D)
    ├── q10_counter_reformation_austria.md          # 4 lines (A–D)
    ├── q11_counter_reformation_italy.md            # 4 lines (A–D)
    └── q12_henry_iv_economy.md                     # 4 lines (A–D)
```

---

## Complete 12-Question Index

| Q# | Exam Prompt | Lines | Score Range | Baseline | Variants | Historiographical Guide |
|---:|---|---:|:---:|---|---|---|
| **1** | Define the policy of the Emperor Charles V. in Spain. | 4 (A–D) | 92–94 | [Line A](general_modern_history_period_iii_answers.md#question-1) | [B](general_modern_history_period_iii_variants.md#q1-b), [C](general_modern_history_period_iii_variants.md#q1-c), [D](general_modern_history_period_iii_variants.md#q1-d) | [q01_charles_v_spain.md](historiography/q01_charles_v_spain.md) |
| **2** | Account for the expulsion of Francis I. from Italy. | 4 (A–D) | 91–94 | [Line A](general_modern_history_period_iii_answers.md#question-2) | [B](general_modern_history_period_iii_variants.md#q2-b), [C](general_modern_history_period_iii_variants.md#q2-c), [D](general_modern_history_period_iii_variants.md#q2-d) | [q02_francis_i_italy.md](historiography/q02_francis_i_italy.md) |
| **3** | Describe the Swiss confederation, and its allied and subject states at the beginning of your period; illustrating your answer by a rough map. | 3 (A–C) | 91–93 | [Line A](general_modern_history_period_iii_answers.md#question-3) | [B](general_modern_history_period_iii_variants.md#q3-b), [C](general_modern_history_period_iii_variants.md#q3-c) | [q03_swiss_confederation_1521.md](historiography/q03_swiss_confederation_1521.md) |
| **4** | In what sense is it true that Luther exercised a conservative influence? | 4 (A–D) | 92–95 | [Line A](general_modern_history_period_iii_answers.md#question-4) | [B](general_modern_history_period_iii_variants.md#q4-b), [C](general_modern_history_period_iii_variants.md#q4-c), [D](general_modern_history_period_iii_variants.md#q4-d) | [q04_luther_conservative_influence.md](historiography/q04_luther_conservative_influence.md) |
| **5** | What were the special characteristics of the French Renaissance? How far was that movement promoted by Francis I.? | 4 (A–D) | 90–94 | [Line A](general_modern_history_period_iii_answers.md#question-5) | [B](general_modern_history_period_iii_variants.md#q5-b), [C](general_modern_history_period_iii_variants.md#q5-c), [D](general_modern_history_period_iii_variants.md#q5-d) | [q05_french_renaissance_francis_i.md](historiography/q05_french_renaissance_francis_i.md) |
| **6** | Illustrate from the reign of Paul IV. the conflict between the ecclesiastical and the political interests of the Papacy. | 4 (A–D) | 90–94 | [Line A](general_modern_history_period_iii_answers.md#question-6) | [B](general_modern_history_period_iii_variants.md#q6-b), [C](general_modern_history_period_iii_variants.md#q6-c), [D](general_modern_history_period_iii_variants.md#q6-d) | [q06_paul_iv_papacy.md](historiography/q06_paul_iv_papacy.md) |
| **7** | What are the chief features of Swedish history during the sixteenth century? | 5 (A–E) | 91–94 | [Line A](general_modern_history_period_iii_answers.md#question-7) | [B](general_modern_history_period_iii_variants.md#q7-b), [C](general_modern_history_period_iii_variants.md#q7-c), [D](general_modern_history_period_iii_variants.md#q7-d), [E](general_modern_history_period_iii_variants.md#q7-e) | [q07_swedish_history_16th_century.md](historiography/q07_swedish_history_16th_century.md) |
| **8** | Why did Spain retain the sovereignty of the Southern Netherlands? | 4 (A–D) | 92–94 | [Line A](general_modern_history_period_iii_answers.md#question-8) | [B](general_modern_history_period_iii_variants.md#q8-b), [C](general_modern_history_period_iii_variants.md#q8-c), [D](general_modern_history_period_iii_variants.md#q8-d) | [q08_spain_southern_netherlands.md](historiography/q08_spain_southern_netherlands.md) |
| **9** | To what extent can you compare the work of the Turks in Eastern Europe with that of the Moguls in India? | 4 (A–D) | 90–95 | [Line A](general_modern_history_period_iii_answers.md#question-9) | [B](general_modern_history_period_iii_variants.md#q9-b), [C](general_modern_history_period_iii_variants.md#q9-c), [D](general_modern_history_period_iii_variants.md#q9-d) | [q09_turks_vs_moguls.md](historiography/q09_turks_vs_moguls.md) |
| **10** | Trace the history of the Counter Reformation in the hereditary dominions of the German branch of the House of Austria up to the beginning of the Thirty Years' War. | 4 (A–D) | 91–93 | [Line A](general_modern_history_period_iii_answers.md#question-10) | [B](general_modern_history_period_iii_variants.md#q10-b), [C](general_modern_history_period_iii_variants.md#q10-c), [D](general_modern_history_period_iii_variants.md#q10-d) | [q10_counter_reformation_austria.md](historiography/q10_counter_reformation_austria.md) |
| **11** | Show the influence of the Counter Reformation on the literature, thought, and art of Italy. | 4 (A–D) | 92–96 | [Line A](general_modern_history_period_iii_answers.md#question-11) | [B](general_modern_history_period_iii_variants.md#q11-b), [C](general_modern_history_period_iii_variants.md#q11-c), [D](general_modern_history_period_iii_variants.md#q11-d) | [q11_counter_reformation_italy.md](historiography/q11_counter_reformation_italy.md) |
| **12** | How far did Henry IV. restore the economic prosperity of France? | 4 (A–D) | 92–95 | [Line A](general_modern_history_period_iii_answers.md#question-12) | [B](general_modern_history_period_iii_variants.md#q12-b), [C](general_modern_history_period_iii_variants.md#q12-c), [D](general_modern_history_period_iii_variants.md#q12-d) | [q12_henry_iv_economy.md](historiography/q12_henry_iv_economy.md) |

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

## How This Corpus Was Produced & Verified

Every deliverable was produced via an adversarial **Author vs. Independent Read-Only Examiner/Auditor** pipeline:
1. **Strict Independent Grading (≥90/100 PASS Gate):** Read-only `history-examiner` subagents (one for the 12 baseline answers; four sharded examiners for Q1–Q3, Q4–Q6, Q7–Q9, and Q10–Q12 variants) rejected any draft scoring under 90/100 or containing *any* factual, chronological, geographical, cartographic, or distinctiveness error—driving iterative rewrites until all **48 essays** passed.
2. **Gap Audit & Staging Discipline:** After drafting the initial 23 variants and 12 historiographical guides, a holistic gap review identified **13 missing major historiographical schools** (e.g., the Military Revolution on Q2, socio-political/patriarchal conservatism on Q4, Firpo's Roman Inquisition school on Q6, Baltic trade and Österberg's peasant "interaction model" on Q7, comparative Islamic sacred kingship on Q9, Baroque dissimulation/patronage on Q11, and the *Annales* *longue durée* on Q12). All 13 were drafted in an isolated staging file, graded to First-Class Distinction, and merged atomically with programmatic anchor remapping.
3. **Independent Multi-Round Bibliographic Audit:** Two read-only bibliographic auditors verified every primary and secondary citation, multi-volume span, historiographical characterization, and line anchor across all 13 guides until **100% CLEAN**.

### Models & Execution Environment

All drafting, examination, and bibliographic auditing in this run executed inside **Google Antigravity** using **`gemini-4-neon-xhigh`** (Neon at `xhigh` reasoning effort) across **all 8 agent instances** (1 coordinator + 7 read-only subagents):

| Role | Instances | Model | Configuration & Scope |
| :--- | :---: | :--- | :--- |
| **Coordinator / Author** | 1 | `gemini-4-neon-xhigh` | Full read/write/shell/web tools; drafted & revised all 48 essays, 13 historiography guides, reading guide, README, and replication brief |
| **Baseline Examiner** | 1 | `gemini-4-neon-xhigh` (`inherit`) | Read-only (`EnableWriteTools: false`) + independent web search; graded Q1–Q12 baseline answers |
| **Sharded Variant Examiners** | 4 | `gemini-4-neon-xhigh` (`inherit`) | Read-only + independent web search; parallel shards (Q1–Q3, Q4–Q6, Q7–Q9, Q10–Q12) reused across both the initial 23 variants and the 13-variant expansion |
| **Historiography & Bibliography Auditors** | 2 | `gemini-4-neon-xhigh` (`inherit`) | Read-only + independent web search; parallel shards (Q1–Q6; Q7–Q12 + `index.md`, plus final read-only audit of `README.md` & `REPLICATION_BRIEF.md`) |

Independence was enforced through **separate conversation contexts, strict read-only tool sandboxing, adversarial examiner personas, and independent live web searches**—keeping every verifier at full frontier reasoning strength rather than downgrading examiners or auditors to a lighter model.

**Methodological Note & Limitations:** While context isolation, read-only sandboxing, and independent web searches gave examiners genuine adversarial teeth (rejecting 12/13 expansion drafts and 12/12 initial historiography guides on Round 1), the initial build still had known residual bias vectors: author and examiners shared the same underlying model (`gemini-4-neon-xhigh`), multi-round revisions reused the same subagent with edit-summary prompts (creating anchoring risk), and variant headers were graded non-blind. See [REPLICATION_BRIEF.md](REPLICATION_BRIEF.md) for the full anti-pollution breakdown and concrete improvements for future replications.

---

## Cross-Model Blind Benchmark (`claude-fable-5-2` vs. `gemini-4-neon-xhigh`)

To test those exact residual bias vectors empirically, all 48 unmodified essays were stripped of titles, Baseline/Variant headers, Q3 map subtitles, and prior scores, shuffled within each question, and graded completely blind in `/tmp` by Anthropic’s **`claude-fable-5-2`** (`--effort high`, zero filesystem tools, 20 live `WebSearch` checks routed via `claude-haiku-5-5`, total cost USD 6.41).

| Cohort | Count | Neon Mean (`gemini-4-neon-xhigh`) | Blind Claude Mean (`claude-fable-5-2`) | Mean Delta | Claude ≥90 PASS |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **All Essays** | **48** | **92.58** (90–96) | **86.38** (80–91) | **−6.21** | **11 / 48 (22.9%)** |
| Baselines (Phase 1) | 12 | 92.58 | 88.50 | −4.08 | 4 / 12 (33.3%) |
| Initial Variants (Phase 2) | 23 | 91.91 | 87.09 | −4.83 | 5 / 23 (21.7%) |
| Expansion Variants (Phase 4) | 13 | **93.77** | **83.15** | **−10.62** | 2 / 13 (15.4%) |

**Three headline findings** (full 48-essay table, itemized critiques, and reproducible scripts in [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md) and [benchmark/results.json](benchmark/results.json)):

1. **Negative rank correlation (`r = −0.305`, `ρ = −0.338`) driven by non-blind Criterion-6 inflation:** Neon rewarded specialized Phase 4 expansion variants most highly (**93.77** mean) for historiographical distinctiveness, whereas Blind Claude judged every script strictly as a standalone 30-minute answer to the literal exam prompt—penalizing narrow-lens variants that omitted core prompt clauses (**83.15** mean, −10.62). The only two Phase 4 variants to pass Claude’s ≥90 gate—`q8-c` (91) and `q11-d` (90, #1 for both models)—sustained a specialist thesis across the prompt’s *full* chronological or topical scope.
2. **Real objective errors caught by cross-model blinding:** Independent of scope disagreements, Blind Claude surfaced concrete factual, chronological, and cartographic slips Neon missed (e.g., `q2-d` crediting Marignano 1515 to *hired Swiss* when the Swiss were the enemy; `q3-b` misattributing the 13-canton closure to Stans 1481; `q5-d` attributing Estienne’s 1550 exile to Francis I; `q9-b` conflating Bahadur Shah I and Jahandar Shah over Zulfiqar Khan; `q9-d` calling Ebussuud’s Buda *kanunname* fatwas; `q11-a`’s garbled Borromini/Bernini colonnade clause; `q11-c` crediting Clavius rather than Lilius with designing the 1582 calendar; `q12-d` grouping prosperous *fermiers* as dispossessed leaseholders). The 48 essays are intentionally preserved unmodified at this commit so readers can inspect the exact snapshot that was tested.
3. **Symmetrical limits on the second model:** Claude also displayed a stricter baseline ceiling (max 91 across all 48 scripts) and occasional false alarms despite web search (notably penalizing `q12-a`/`q12-b`/`q12-c` for Sully’s rejection of double-entry bookkeeping, which Barbiche and Buisseret confirm Sully actually rejected after Simon Stevin’s c. 1607 proposal).
