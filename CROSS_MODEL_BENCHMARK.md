# Cross-Model Blind Re-Scoring Benchmark (`claude-fable-5-2` vs. `gemini-4-neon-xhigh`)

> **Snapshot Discipline:** All 48 essays in [general_modern_history_period_iii_answers.md](general_modern_history_period_iii_answers.md) and [general_modern_history_period_iii_variants.md](general_modern_history_period_iii_variants.md) are **deliberately preserved unmodified** at the exact state tested in this experiment (commit `3be6602`), so readers can inspect the exact prose—including both genuine strengths and verified errors uncovered by cross-model blinding—that produced every score below.

---

## 1. Motivation & Experimental Protocol

In the original build of this corpus, every essay was authored and independently examined using **`gemini-4-neon-xhigh`** across isolated read-only subagent contexts. As documented in [REPLICATION_BRIEF.md](REPLICATION_BRIEF.md), that pipeline still retained three residual bias vectors:

1. **Same-model priors:** Author and examiners shared the exact same underlying model family.
2. **Non-blind variant framing:** Examiners saw explicit headers (`Variant B — ...`, `Variant D — ...`) and knew Phase 4 essays were newly drafted specialist historiographical schools evaluated under Criterion 6 (*distinctiveness from sibling answers*).
3. **Iterative re-submission anchoring:** After Round 1 rejections, the same sharded examiner received fix summaries on Round 2.

To measure how much those factors affected both scoring and defect detection, we ran a **completely blind cross-model re-scoring** of all 48 certified essays using Anthropic’s **`claude-fable-5-2`** (`--effort high`):

| Parameter | Configuration |
| :--- | :--- |
| **Author & Original Examiner Model** | Google **`gemini-4-neon-xhigh`** (1 coordinator + 5 read-only sharded examiners, non-blind, ≥90/100 gate) |
| **Blind Cross-Model Examiner** | Anthropic **`claude-fable-5-2`** (`--effort high`) across 4 parallel isolated shards (`Q1–Q3`, `Q4–Q6`, `Q7–Q9`, `Q10–Q12`) |
| **Live External Verification** | `WebSearch` enabled, dispatched internally via **`claude-haiku-5-5`** (**20 live web searches**: 4, 5, 6, 5 across shards) |
| **Blinding & Anonymization** | Stripped all Baseline/Variant labels, interpretive titles, prior scores, and Q3 map subtitles (`### Rough Map`); randomized script order within each question as `Script X.1`–`Script X.5` ([benchmark/blind_key.json](benchmark/blind_key.json)) |
| **Process & Filesystem Isolation** | Executed inside `/tmp` with `claude -p --safe-mode --tools "WebSearch" --allowedTools WebSearch --permission-mode dontAsk --strict-mcp-config --no-session-persistence --output-format json --json-schema ...` (zero filesystem access; physically unable to read repo files or prior scores) |
| **Total API Cost** | **USD 6.41** across all 48 evaluations (USD 1.59 + USD 1.47 + USD 1.74 + USD 1.62) |
| **Reproducible Artifacts** | [benchmark/results.json](benchmark/results.json), [benchmark/blind_key.json](benchmark/blind_key.json), [benchmark/build_blind_packets.py](benchmark/build_blind_packets.py), [benchmark/run_blind_eval.sh](benchmark/run_blind_eval.sh) |

---

## 2. Headline Statistical Findings

### Cohort Breakdown

| Cohort | Count | Neon Mean (`gemini-4-neon-xhigh`) | Blind Claude Mean (`claude-fable-5-2`) | Mean Delta | Claude ≥90 PASS |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **All Essays** | **48** | **92.58** (med 93.0, range 90–96, σ 1.40) | **86.38** (med 87.0, range 80–91, σ 3.32) | **−6.21** | **11 / 48 (22.9%)** |
| Baselines (Phase 1, Line A) | 12 | 92.58 | 88.50 | −4.08 | 4 / 12 (33.3%) |
| Initial Variants (Phase 2) | 23 | 91.91 | 87.09 | −4.83 | 5 / 23 (21.7%) |
| Expansion Variants (Phase 4) | 13 | **93.77** | **83.15** | **−10.62** | 2 / 13 (15.4%) |

### Distribution & Cross-Model Agreement

* **Claude Score Bands:**
  * `90–91` (First-Class Distinction / **PASS**): **11 essays** (`q1-a`, `q1-b`, `q2-a`, `q3-c`, `q4-b`, `q5-a`, `q6-a`, `q7-c`, `q8-b`, `q8-c`, `q11-d`)
  * `87–89` (High First / just below distinction gate): **15 essays**
  * `84–86` (Solid First / Upper Second border): **10 essays**
  * `80–83` (Narrow / off-prompt Upper Second): **12 essays**
* **Cross-Model Rank Correlation (All 48 Essays):**
  * **Pearson `r = −0.305`**
  * **Spearman `ρ = −0.338`**
* **Per-Question Top-Essay Agreement:** Neon and Blind Claude agreed on the single highest-scoring essay on only **1 of 12 questions** (`q11-d`).

### Per-Question Summary

| Q# | Guide | Neon Top Essay | Blind Claude Top Essay | Agreement | Neon Mean | Claude Mean | Claude ≥90 PASS |
|---:|---|---|---|:---:|:---:|:---:|:---:|
| **Q1** | [q01](historiography/q01_charles_v_spain.md) | `q1-d` (94) | `q1-a` (91) | No | 93.00 | 86.75 | 2 / 4 |
| **Q2** | [q02](historiography/q02_francis_i_italy.md) | `q2-c` (94) | `q2-a` (91) | No | 92.50 | 87.25 | 1 / 4 |
| **Q3** | [q03](historiography/q03_swiss_confederation_1521.md) | `q3-a`, `q3-b` (93) | `q3-c` (90) | No | 92.33 | 88.33 | 1 / 3 |
| **Q4** | [q04](historiography/q04_luther_conservative_influence.md) | `q4-a` (95) | `q4-b` (91) | No | 93.00 | 86.25 | 1 / 4 |
| **Q5** | [q05](historiography/q05_french_renaissance_francis_i.md) | `q5-d` (94) | `q5-a` (90) | No | 91.50 | 85.50 | 1 / 4 |
| **Q6** | [q06](historiography/q06_paul_iv_papacy.md) | `q6-d` (94) | `q6-a` (91) | No | 92.00 | 86.50 | 1 / 4 |
| **Q7** | [q07](historiography/q07_swedish_history_16th_century.md) | `q7-d` (94) | `q7-c` (90) | No | 92.60 | 86.20 | 1 / 5 |
| **Q8** | [q08](historiography/q08_spain_southern_netherlands.md) | `q8-a`, `q8-d` (94) | `q8-c` (91) | No | 93.00 | 88.50 | 2 / 4 |
| **Q9** | [q09](historiography/q09_turks_vs_moguls.md) | `q9-d` (95) | `q9-a` (89) | No | 92.50 | 84.50 | 0 / 4 |
| **Q10** | [q10](historiography/q10_counter_reformation_austria.md) | `q10-d` (93) | `q10-c` (89) | No | 91.75 | 86.00 | 0 / 4 |
| **Q11** | [q11](historiography/q11_counter_reformation_italy.md) | `q11-d` (96) | `q11-d` (90) | **Yes** | 93.75 | 86.00 | 1 / 4 |
| **Q12** | [q12](historiography/q12_henry_iv_economy.md) | `q12-d` (95) | `q12-a` (88) | No | 93.00 | 85.25 | 0 / 4 |

---

## 3. Complete 48-Essay Comparison Table

*(Cohort: `Base` = Phase 1 Baseline, `Var` = Phase 2 Initial Variant, `Exp` = Phase 4 Expansion Variant. Full critiques and itemized issue arrays for every script are stored in [benchmark/results.json](benchmark/results.json).)*

| Essay | Anon ID | Cohort | Neon | Claude | Delta | Gate | Claude’s Primary Verdict & Top Flag |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [q1-a](general_modern_history_period_iii_answers.md#question-1) | Script 1.4 | Base | 93 | **91** | −2 | **PASS** | Most complete answer to prompt; zero substantive errors (minor Fuggers/Genoese parenthesis slip). |
| [q1-b](general_modern_history_period_iii_variants.md#q1-b) | Script 1.3 | Var | 93 | **90** | −3 | **PASS** | Sharp sustained constitutional argument; exact detail; finance/Indies thin. |
| [q1-c](general_modern_history_period_iii_variants.md#q1-c) | Script 1.2 | Var | 92 | 84 | −8 | REJECT | Exact on finance/Indies, but omits Comuneros, Cortes, councils & religion; 1/3 spent on America. |
| [q1-d](general_modern_history_period_iii_variants.md#q1-d) | Script 1.1 | Exp | 94 | 82 | −12 | REJECT | Learned on Erasmianism/Inquisition, but omits how Spain was governed or taxed; drifts past Spain. |
| [q2-a](general_modern_history_period_iii_answers.md#question-2) | Script 2.3 | Base | 91 | **91** | 0 | **PASS** | Disciplined, comprehensive, error-free multi-causal synthesis through 1544. |
| [q2-b](general_modern_history_period_iii_variants.md#q2-b) | Script 2.4 | Var | 92 | 89 | −3 | REJECT | Sharpest thesis of Q2; missed gate on Doria’s service dates (1522, not 1524) & overstated determinism. |
| [q2-c](general_modern_history_period_iii_variants.md#q2-c) | Script 2.1 | Var | 94 | 86 | −8 | REJECT | Fresh Italian-politics angle, but waves away finance/military/Bourbon & overstates Cognac/post-1529. |
| [q2-d](general_modern_history_period_iii_variants.md#q2-d) | Script 2.2 | Exp | 93 | 83 | −10 | REJECT | **Verified factual error:** credits Marignano (1515) to *hired Swiss* (Swiss were the enemy); post-1530 anachronism. |
| [q3-a](general_modern_history_period_iii_answers.md#question-3) | Script 3.3 | Base | 93 | 87 | −6 | REJECT | Accurate taxonomy but stays a catalogue; map omits Alpine crest/Leventina & puts Valais on Lake Geneva. |
| [q3-b](general_modern_history_period_iii_variants.md#q3-b) | Script 3.2 | Var | 93 | 88 | −5 | REJECT | Best Q3 map, but **verified slip** claiming Stans (1481) locked 13 cantons; Rhaetian pass & map Lake Geneva slips. |
| [q3-c](general_modern_history_period_iii_variants.md#q3-c) | Script 3.1 | Var | 91 | **90** | −1 | **PASS** | Most analytically ambitious & exact constitutional taxonomy; busy but geographically reliable map. |
| [q4-a](general_modern_history_period_iii_answers.md#question-4) | Script 4.4 | Base | 95 | 87 | −8 | REJECT | Accurate, balanced, well-proportioned, but textbook thesis; cultural section perfunctory, little counter-evidence. |
| [q4-b](general_modern_history_period_iii_variants.md#q4-b) | Script 4.3 | Var | 92 | **91** | −1 | **PASS** | Best-conceived answer to “in what sense” (relational vs. humanists/Swiss/radicals); accurate throughout. |
| [q4-c](general_modern_history_period_iii_variants.md#q4-c) | Script 4.1 | Var | 92 | 84 | −8 | REJECT | Inverts prompt (3/4 argues Luther was revolutionary); overstates “abolishing canon law”; *cuius regio* anachronism. |
| [q4-d](general_modern_history_period_iii_variants.md#q4-d) | Script 4.2 | Exp | 93 | 83 | −10 | REJECT | Sets aside theology/liturgy (half the prompt); mixes *Lehr-/Wehr-/Hausstand* triads; prosecutorial tone. |
| [q5-a](general_modern_history_period_iii_answers.md#question-5) | Script 5.4 | Base | 91 | **90** | −1 | **PASS** | Only Q5 script treating both halves in proportion; accurate, lucid, realistic length. |
| [q5-b](general_modern_history_period_iii_variants.md#q5-b) | Script 5.2 | Var | 91 | 87 | −4 | REJECT | Strong evidence (Gaillon, Meaux, Lyon); slightly over-decenters crown; Bullant dated too early at Écouen. |
| [q5-c](general_modern_history_period_iii_variants.md#q5-c) | Script 5.1 | Var | 90 | 85 | −5 | REJECT | Sharp statist thesis, but sidelines Christian humanism & provinces; ignores Italian princely courts. |
| [q5-d](general_modern_history_period_iii_variants.md#q5-d) | Script 5.3 | Exp | 94 | 80 | −14 | REJECT | Shifts “French Renaissance” to 1560–98; omits art/Rabelais/Fontainebleau; **verified slip:** Estienne fled under Henry II (1550). |
| [q6-a](general_modern_history_period_iii_answers.md#question-6) | Script 6.1 | Base | 93 | **91** | −2 | **PASS** | Directly illustrates conflict with concrete, accurately dated episodes; zero substantive errors. |
| [q6-b](general_modern_history_period_iii_variants.md#q6-b) | Script 6.2 | Var | 91 | 88 | −3 | REJECT | Most interesting thesis (hierocratic logic), but partly dissolves the conflict; reform side thin. |
| [q6-c](general_modern_history_period_iii_variants.md#q6-c) | Script 6.4 | Var | 90 | 85 | −5 | REJECT | Good on Catholic crowns’ church control, but deterministic on war; Paul’s positive reform aims scarce. |
| [q6-d](general_modern_history_period_iii_variants.md#q6-d) | Script 6.3 | Exp | 94 | 82 | −12 | REJECT | Specialist erudition, but reframes “political interests” as curial faction; 1/3 is 1559–72 (after reign). |
| [q7-a](general_modern_history_period_iii_answers.md#question-7) | Script 7.2 | Base | 93 | 88 | −5 | REJECT | Accurate five-feature survey, but catalogues rather than argues; minor slips on Sigismund’s 1598 troops & revenue. |
| [q7-b](general_modern_history_period_iii_variants.md#q7-b) | Script 7.5 | Var | 92 | 89 | −3 | REJECT | Strong fiscal-military spine; misses gate on thin Reformation (Uppsala in passing) & unqualified superlatives. |
| [q7-c](general_modern_history_period_iii_variants.md#q7-c) | Script 7.3 | Var | 91 | **90** | −1 | **PASS** | Sharpest Q7 thesis (contingency until 1598–1600) while covering every chief feature; precise chronology. |
| [q7-d](general_modern_history_period_iii_variants.md#q7-d) | Script 7.1 | Exp | 94 | 81 | −13 | REJECT | Strong Baltic trade essay, but omits Reformation (1527), hereditary monarchy (1544), Dacke War & Uppsala. |
| [q7-e](general_modern_history_period_iii_variants.md#q7-e) | Script 7.4 | Exp | 93 | 83 | −10 | REJECT | Original peasant/Riksdag lens, but treats one feature as the whole century; Finland population understated (~200k). |
| [q8-a](general_modern_history_period_iii_answers.md#question-8) | Script 8.3 | Base | 94 | 88 | −6 | REJECT | Clear, well-organized synthesis, but doesn’t test confessional ranking vs. Geyl; 1648–1714 an afterthought; 1581 Antwerp ban compressed. |
| [q8-b](general_modern_history_period_iii_variants.md#q8-b) | Script 8.4 | Var | 92 | **90** | −2 | **PASS** | Sharp Geyl logistics/geography thesis with exact river-line detail; handles counter-evidence well. |
| [q8-c](general_modern_history_period_iii_variants.md#q8-c) | Script 8.1 | Exp | 92 | **91** | −1 | **PASS** | **Only Q8 script** treating “retain” across the full 1579–1715 span (Barrier diplomacy); exact treaties. |
| [q8-d](general_modern_history_period_iii_variants.md#q8-d) | Script 8.2 | Exp | 94 | 85 | −9 | REJECT | Strong on Ghent/Kallo/Amsterdam, but omits Parma’s reconquest, river barrier, Archdukes & 1648–1713; Luxembourg mislabelled French-speaking. |
| [q9-a](general_modern_history_period_iii_answers.md#question-9) | Script 9.2 | Base | 92 | 89 | −3 | REJECT | Best-proportioned Q9 answer; minor looseness on “both fracturing by 1715” (Morea recovered 1715) & Rumelia’s centrality. |
| [q9-b](general_modern_history_period_iii_variants.md#q9-b) | Script 9.3 | Var | 93 | 86 | −7 | REJECT | Good fiscal comparison, but **verified slip** conflating Bahadur Shah I & Jahandar Shah over Zulfiqar Khan; *paroikoi/sebri* misused. |
| [q9-c](general_modern_history_period_iii_variants.md#q9-c) | Script 9.1 | Var | 90 | 83 | −7 | REJECT | One-sided contrast; calls all Balkans an “outer borderland” (ignores Rumelia/Constantinople); Rami Mehmed headed Karlowitz, not Mavrokordatos. |
| [q9-d](general_modern_history_period_iii_variants.md#q9-d) | Script 9.4 | Exp | 95 | 80 | −15 | REJECT | Off-prompt (skips Balkans/Hungary rule); **verified slips:** Buda *kanunname* called *fatwas*, Chinggisid *Yasa* vs. *tura*; 1579 *Mahzar*/*Sulh-i Kul* stages clash. |
| [q10-a](general_modern_history_period_iii_answers.md#question-10) | Script 10.4 | Base | 91 | 87 | −4 | REJECT | Most factually careful Q10 script; clean narrative, but lacks analytical edge of `q10-b`/`q10-c`. |
| [q10-b](general_modern_history_period_iii_variants.md#q10-b) | Script 10.2 | Var | 91 | 87 | −4 | REJECT | Sharp *Ständestaat* thesis, but pastoral side vanishes; **verified slips:** Canisius arrived 1552 (not 1551 under him), Moravian magnates, Horn league nuance. |
| [q10-c](general_modern_history_period_iii_variants.md#q10-c) | Script 10.3 | Var | 92 | 89 | −3 | REJECT | Best of Q10: explanatory regional thesis integrating pastoral renewal & politics; held under 90 by 1571/Horn/Canisius nuances & frontier logic. |
| [q10-d](general_modern_history_period_iii_variants.md#q10-d) | Script 10.1 | Exp | 93 | 81 | −12 | REJECT | Monocausal external axis; compresses Lower/Upper Austria & Tyrol; **verified slips:** Oñate wasn’t “troops and bullion” & Albert V was dying Oct 1579. |
| [q11-a](general_modern_history_period_iii_answers.md#question-11) | Script 11.2 | Base | 93 | 85 | −8 | REJECT | Balanced textbook synthesis, but art is a roll-call; **verified drafting muddle** yoking Il Gesù & Borromini to Bernini’s St. Peter’s colonnade. |
| [q11-b](general_modern_history_period_iii_variants.md#q11-b) | Script 11.1 | Var | 92 | 82 | −10 | REJECT | Advocate’s brief; strains art section, ignores Baronius, calls Vignola “Baroque”, overstates Venetian book collapse. |
| [q11-c](general_modern_history_period_iii_variants.md#q11-c) | Script 11.3 | Var | 94 | 87 | −7 | REJECT | Strong positive case (music, science, Baronius), but literature is thin; **verified slip:** Lilius (not Clavius) designed the 1582 calendar; 1610 Vespers ≠ drama. |
| [q11-d](general_modern_history_period_iii_variants.md#q11-d) | Script 11.4 | Exp | 96 | **90** | −6 | **PASS** | **#1 for both models:** exceptional command carrying “codes of expression” across literature, thought & art; synthesizes rival schools. |
| [q12-a](general_modern_history_period_iii_answers.md#question-12) | Script 12.3 | Base | 92 | 88 | −4 | REJECT | Most complete Q12 answer; held under 90 by conventional thesis, rapid post-1598 demographic rebound, & Claude’s double-entry doubt. |
| [q12-b](general_modern_history_period_iii_variants.md#q12-b) | Script 12.2 | Var | 93 | 86 | −7 | REJECT | Sharp skeptical case (1595 edict, Miron 1605, Péréfixe); presses verdict too hard; over-simplifies *paulette* tax-exemption. |
| [q12-c](general_modern_history_period_iii_variants.md#q12-c) | Script 12.4 | Var | 92 | 86 | −6 | REJECT | Fresh on 1602 monetary reform & Bradley, but slides from “initiated” to “founded”; embellished Place Royale pavilion detail. |
| [q12-d](general_modern_history_period_iii_variants.md#q12-d) | Script 12.1 | Exp | 95 | 81 | −14 | REJECT | Answers “could any king restore prosperity?” while skipping Sully/Laffemas policies; **verified slip:** groups prosperous *fermiers* as “precarious leaseholders”. |

---

## 4. Analytical Interpretation

### A. Why Cross-Model Rank Correlation Was *Negative* (`r = −0.305`)

The score gap is **not** a uniform shift caused merely by one model grading harsher than another:

* On **Phase 1 Baselines**, Neon (92.58) and Blind Claude (88.50) differ by **−4.08 points**, largely reflecting a baseline ceiling difference (Claude never scored any script above 91).
* On **Phase 4 Expansion Variants**, however, Neon gave its **highest** scores of the entire corpus (**93.77**), while Blind Claude gave its **lowest** (**83.15**, a **−10.62** drop—more than 2.5× the baseline gap).

The driver is structural:

1. **Non-blind Criterion-6 specialization reward (Neon):** Because Neon’s examiners *knew* they were grading newly added Phase 4 “missing historiographical school” variants and scored Criterion 6 (*substantive distinctiveness from sibling answers*), essays that pursued a bold, narrow graduate-level lens (e.g., *Annales* agrarian *longue durée* on Q12, comparative millennial kingship on Q9, post-1560 *mos gallicus* legal humanism on Q5) were rewarded with the highest marks in the dataset (94–96).
2. **Blind standalone exam-prompt alignment (Claude):** Blind Claude saw no variant labels and judged each script strictly as a **standalone 30-minute British Civil Service examination answer** to the printed prompt. Whenever a specialist variant bracketed out major clauses of the question (`q1-d` omitting Castilian governance and taxation; `q5-d` omitting art, architecture, and Rabelais; `q7-d`/`q7-e` omitting the Swedish Reformation; `q9-d` omitting Ottoman administration in Hungary and the Balkans; `q12-d` omitting Sully’s and Laffemas’s concrete fiscal/industrial measures), Claude penalized it heavily as *“erudite, but answers a different question.”*
3. **The two Phase 4 exceptions confirm the mechanism:** The only two expansion variants to clear Claude’s blind ≥90 gate were **[q11-d](general_modern_history_period_iii_variants.md#q11-d) (90; #1 for both models)**—which applied its specialist thesis (*codes of expression, dissimulation, and bifurcated patronage*) across **all three domains** required by Q11 (literature, thought, and art)—and **[q8-c](general_modern_history_period_iii_variants.md#q8-c) (91; Claude’s #1 on Q8)**—the sole Q8 essay to trace Spanish retention across the entire 1579–1715 chronology, including Barrier diplomacy.

### B. Verified Objective Errors Caught by Cross-Model Blinding

Independent of scope and rubric disagreements, cross-model blind review surfaced concrete, verifiable factual, chronological, cartographic, and drafting slips that same-model grading passed at 91–95 (each verified directly against the committed Markdown text):

* **[q2-d](general_modern_history_period_iii_variants.md#q2-d) (Neon 93 → Claude 83):** Claims Francis I’s victory at **Marignano (1515)** rested on *"shock assaults by hired Swiss pikemen."* At Marignano, the Swiss were Francis’s **opponents**; French infantry consisted chiefly of Landsknechts and Gascons.
* **[q3-b](general_modern_history_period_iii_variants.md#q3-b) (Neon 93 → Claude 88) & Q3 maps ([q3-a](general_modern_history_period_iii_answers.md#question-3), [q3-b](general_modern_history_period_iii_variants.md#q3-b)):** States that *"the Covenant of Stans (1481) had locked full sovereignty tightly at Thirteen Cantons upon Appenzell’s entry (1513)"*, conflating Stans (which admitted Fribourg and Solothurn to reach 10 cantons) with the subsequent 1501–1513 admissions (Basel, Schaffhausen, Appenzell). On both the `q3-a` and `q3-b` ASCII maps, Valais touches Lake Geneva in 1521 (the Chablais shore remained Savoyard until 1536) and Neuchâtel carries `*`, clashing with the legend key (`Asterisks = Foreign Powers / Neighbours`).
* **[q5-d](general_modern_history_period_iii_variants.md#q5-d) (Neon 94 → Claude 80):** Attributes *"driving even Robert Estienne’s family to Geneva"* to Francis I, contradicting [q5-a](general_modern_history_period_iii_answers.md#question-5) and [q5-b](general_modern_history_period_iii_variants.md#q5-b), which accurately note Francis protected Estienne until his death in 1547 and Estienne emigrated in 1550 under Henry II.
* **[q9-b](general_modern_history_period_iii_variants.md#q9-b) (Neon 93 → Claude 86):** Places the post-1707 *ijara* explosion *"(under Bahadur Shah I and wazir Zulfiqar Khan, 1712–1713)"*, eliding **Jahandar Shah** (1712–1713), under whom Zulfiqar Khan served as wazir after Bahadur Shah I’s death in February 1712; also labels *paroikoi* and *sebri* "feudal burdens" rather than dependent peasant statuses.
* **[q9-d](general_modern_history_period_iii_variants.md#q9-d) (Neon 95 → Claude 80):** Refers to Ebussuud Efendi’s 1541–1542 Buda *kanunname* (drafted as *kazasker* of Rumelia) as *"Buda land-law fatwas"* under his 1545–1574 *Şeyhülislam* tenure, writes *"Timurid Yasa"* (strictly Chinggisid *Yasa* vs. Timurid *tura*), and arranges the simultaneous 1579 *Mahzar* and *Sulh-i Kul* as sequential convergence/divergence stages.
* **[q10-b](general_modern_history_period_iii_variants.md#q10-b) (Neon 91 → Claude 87) & [q10-d](general_modern_history_period_iii_variants.md#q10-d) (Neon 93 → Claude 81):** `q10-b` states the Jesuits arrived in Vienna in 1551 *"under Peter Canisius"* (Claude Jay led the 1551 mission; Canisius arrived in March 1552, as `q10-d` correctly notes). `q10-d` characterizes the 1617 Oñate Treaty as pledging *"Spanish troops and bullion"* (it exchanged Philip III’s succession claims for Italian and Alsatian territorial cessions) and portrays the dying Duke Albert V (d. 24 Oct 1579) as co-convener of the October 1579 Munich Conference.
* **[q11-a](general_modern_history_period_iii_answers.md#question-11) (Neon 93 → Claude 85) & [q11-c](general_modern_history_period_iii_variants.md#q11-c) (Neon 94 → Claude 87):** `q11-a` contains a garbled sentence (*"later crowned by Francesco Borromini and Gian Lorenzo Bernini’s baldacchino and colonnade at St. Peter’s"*) conflating Il Gesù with St. Peter’s and implying Borromini co-built the colonnade. `q11-c` states Christopher Clavius *"designed"* the 1582 Gregorian Calendar (Aloysius Lilius devised the scheme; Clavius was its principal expositor and defender).
* **[q12-d](general_modern_history_period_iii_variants.md#q12-d) (Neon 95 → Claude 81):** Groups *fermiers* with dispossessed *"precarious leaseholders"*, whereas in the Paris basin studied by Jacquart and Goubert (cited in the essay itself), major *fermiers-laboureurs* were characteristically the prosperous rural elite.

### C. Symmetrical Audit: Claude’s Calibration Offset & Verified False Alarms

Blind cross-model review is not an infallible oracle either—auditing Claude’s flags revealed two symmetrical limitations:

* **Verified false alarms from partial web checking:** Even with 20 `WebSearch` calls across the 4 shards, Claude penalized **[q12-a](general_modern_history_period_iii_answers.md#question-12)**, **[q12-b](general_modern_history_period_iii_variants.md#q12-b)**, and **[q12-c](general_modern_history_period_iii_variants.md#q12-c)** for stating that Sully *"explicitly rejected merchant double-entry bookkeeping"*, dismissing the claim as *"unverified"* and *"unsupported."* Standard scholarship on Sully’s financial administration (Bernard Barbiche & David Buisseret; Simon Stevin’s c. 1607 proposal of state double-entry accounting) confirms that Sully **did** reject double-entry bookkeeping in favor of *états de prévoyance* and *états au vrai*. Similarly, Claude flagged the May 25, 1552 Castilian Cortes ban on exporting cloth outside the Indies ([q1-c](general_modern_history_period_iii_variants.md#q1-c)) as unconfirmed by its search, though it is historically attested.
* **Compressed ceiling & stylistic strictness:** Claude never scored any script above **91/100**—even essays where it found zero factual errors and praised them as the most complete answer on the prompt (`q1-a`, `q2-a`, `q6-a`). It also penalized dense parentheticals and archival date-packing within a 30-minute exam budget far more strictly than Neon.

### D. Methodological Lesson for Multi-Agent Evaluation

This experiment demonstrates that **same-model, non-blind multi-agent grading and cross-model blind grading measure subtly different things—and catch different bugs**:

1. **Always separate standalone exam grading from sibling distinctiveness.** Evaluating Criterion 6 (*distinctiveness*) in the same pass as overall exam quality systematically rewarded narrower specialist lenses at the expense of full-prompt coverage. Future multi-agent runs should run a **two-stage blind gate**: (1) score every script completely blind against the printed exam prompt alone, and (2) evaluate sibling distinctiveness only after standalone prompt alignment passes.
2. **Cross-model blinding pays off immediately on defect detection.** For USD 6.41 and ~3.5 minutes of parallel wall-clock time, an independent frontier model in `/tmp` surfaced real factual and cartographic slips (`q2-d` Marignano, `q3-b` Stans, `q5-d` Estienne, `q9-b` Zulfiqar Khan, `q9-d` Buda *kanunname*, `q11-a` Borromini/Bernini, `q11-c` Lilius, `q12-d` *fermiers*) that five rounds of same-model read-only examination had missed.
3. **Never treat a single second model as ground truth either.** Cross-model flags must themselves be adjudicated against primary/secondary evidence—otherwise legitimate niche scholarship (like Sully rejecting Stevin’s double-entry bookkeeping) gets wrongly stripped out.

---

## 5. Reproducing or Extending This Benchmark

To re-generate anonymized packets and run a fresh blind pass (with `claude-fable-5-2` or another model):

```bash
# 1. Generate shuffled, anonymized packets outside the repository (e.g., /tmp)
python3 benchmark/build_blind_packets.py --out-dir /tmp/blind_packets --seed 42

# 2. Run all 4 isolated blind shards in parallel (defaults to model "fable")
./benchmark/run_blind_eval.sh /tmp/blind_packets/blind_q01_q03.md /tmp/out_q01_q03.json &
./benchmark/run_blind_eval.sh /tmp/blind_packets/blind_q04_q06.md /tmp/out_q04_q06.json &
./benchmark/run_blind_eval.sh /tmp/blind_packets/blind_q07_q09.md /tmp/out_q07_q09.json &
./benchmark/run_blind_eval.sh /tmp/blind_packets/blind_q10_q12.md /tmp/out_q10_q12.json &
wait
```

The exact blind key and full unblinded structured JSON output from our December 2026 run are preserved in [benchmark/blind_key.json](benchmark/blind_key.json) and [benchmark/results.json](benchmark/results.json).
