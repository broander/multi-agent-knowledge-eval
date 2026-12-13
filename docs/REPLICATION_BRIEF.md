# Replication Brief & Multi-Agent Runbook — Civil Service Modern History Exam Corpus (Period III, 1521–1715)

> **Purpose:** This brief documents **what we built** and specifies the exact **repeatable multi-agent workflow, grading rubric, verification scripts, and quality gates** required for a fresh team of agents to reproduce this corpus from scratch on any comparable historical examination paper.\
> **Status:** Verified accurate against the completed workspace on disk; preserved as a reusable blueprint (not re-executed).

---

## 1. What We Built (Verified Inventory & Metrics)

Starting from a photograph of a late-nineteenth/early-twentieth-century **British Civil Service Open Competitive Examination** paper—***General Modern History (1.), Period III.—A.D. 1521–1715*** (*"[Six questions and six questions only should be answered.]"*, 12 prompts, 3-hour sitting), originally shared in [this post by @henrydodds on X](https://x.com/henrydodds/status/2131727662599360937)—we produced a complete, independently certified scholarly corpus in `multi-agent-knowledge-eval/`:

| Artifact | Path | Size / Scope | Certification Status |
| :--- | :--- | :--- | :--- |
| **Baseline Answers Volume** | [general_modern_history_period_iii_answers.md](../corpus/general_modern_history_period_iii_answers.md) | **12 essays** (Q1–Q12), indexed; 574–678 prose words (Q3: 440 prose words + regional political rough map) | **12/12 Dual-Certified PASS** (Blind `claude-fable-5-2` **90–93**, mean **91.83**; 0 errors) |
| **Substantive Variants Volume** | [general_modern_history_period_iii_variants.md](../corpus/general_modern_history_period_iii_variants.md) | **23 active standalone variants**, indexed; 524–651 prose words (Q3: `q3-b` 445 words + pass-corridor map; `q3-c` 432 words + regime/conquest-ring map) | **23/23 Dual-Certified PASS** (Blind `claude-fable-5-2` **90–93**, mean **91.13**; 100% Stage B `gemini-4-neon-xhigh` Distinctiveness PASS) |
| **Archived Specialist Probes** | [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) | **13 retired specialist probes** preserved verbatim at commit `3be6602` (`q1-c`, `q1-d`, `q2-d`, `q5-d`, `q6-d`, `q7-d`, `q7-e`, `q8-d`, `q9-c`, `q9-d`, `q10-b`, `q10-d`, `q12-d`) with archival rationale & score history | Preserved for transparency; scholarly threads retained in `historiography/` |
| **Historiography Directory Index** | [historiography/index.md](../corpus/historiography/index.md) | Master index of all 12 prompts, active essay counts, archived probe counts, and file links | **CERTIFIED CLEAN** (all links verified) |
| **Per-Question Historiography Guides** | `historiography/q01_*.md` – `q12_*.md` (12 files) | Maps all **48 approaches** (35 active standalone + 13 archived specialist threads), validity/caveats, scholarly genealogies, verified primary & secondary citations, and exact links | **12/12 CERTIFIED CLEAN** (all active & archive links verified, 0 errors) |
| **Cross-Model Blind Benchmark** | [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md) + `benchmark/` | Complete 3-Act empirical record: Round 1 uncalibrated run (`r = −0.305`), 12-essay canary calibration probe, 40-essay re-score, revision trajectories, Stage B catches, [results.json](../benchmark/results.json), [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json), packet builder, and calibrated runner | **35/35 Active = 100% Blind `claude-fable-5-2` PASS** (mean **91.37**; 224 total live web searches) |
| **Recommended Reading Guide** | [READING_GUIDE.md](../corpus/READING_GUIDE.md) | General-reader panoramic gateways, Q1–Q12 *Start Here* / *Go Deeper* roadmap, and six lively primary sources curated strictly from the corpus | Verified against corpus |
| **Repository Overview** | [README.md](../README.md) | Executive summary, full 12-question directory with active/archived splits and blind scores, general-reader gateway highlights, and dual-model verification summary | Verified CLEAN against disk |

### Final Dual-Model Certified Score Ledger (35 Active Standalone Essays; Mean: **91.37/100** Blind `claude-fable-5-2`)

*(Scores below are final calibrated blind standalone scores on Anthropic’s **`claude-fable-5-2`** at `--effort high` with zero `SUBSTANTIVE_ERROR`; all 23 active variants additionally passed Stage B read-only `gemini-4-neon-xhigh` distinctiveness & consistency auditing. Archived specialist probes are marked `Arch.` and preserved in [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md).)*

| Q# | Baseline (Line A) | Variant B | Variant C | Variant D | Variant E | Active / Archived |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Q1** | **92** (`CLEAN`) | **91** | Arch. (`q1-c`) | Arch. (`q1-d`) | — | 2 / 2 |
| **Q2** | **92** (`CLEAN`) | **90** | **92** (`CLEAN`) | Arch. (`q2-d`) | — | 3 / 1 |
| **Q3** | **93** (`CLEAN`) | **91** (`CLEAN`) | **91** (`CLEAN`) | — | — | 3 / 0 |
| **Q4** | **93** (`CLEAN`) | **92** (`CLEAN`) | **92** (`CLEAN`) | **93** (`CLEAN`) | — | 4 / 0 |
| **Q5** | **93** (`CLEAN`) | **91** | **92** | Arch. (`q5-d`) | — | 3 / 1 |
| **Q6** | **91** (`CLEAN`) | **90** (`CLEAN`) | **92** | Arch. (`q6-d`) | — | 3 / 1 |
| **Q7** | **90** (`CLEAN`) | **91** | **90** (`CLEAN`) | Arch. (`q7-d`) | Arch. (`q7-e`) | 3 / 2 |
| **Q8** | **92** (`CLEAN`) | **93** (`CLEAN`) | **93** (`CLEAN`) | Arch. (`q8-d`) | — | 3 / 1 |
| **Q9** | **90** | **91** (`CLEAN`) | Arch. (`q9-c`) | Arch. (`q9-d`) | — | 2 / 2 |
| **Q10** | **91** (`CLEAN`) | Arch. (`q10-b`) | **90** (`CLEAN`) | Arch. (`q10-d`) | — | 2 / 2 |
| **Q11** | **92** (`CLEAN`) | **90** (`CLEAN`) | **90** | **90** (`CLEAN`) | — | 4 / 0 |
| **Q12** | **93** (`CLEAN`) | **90** | **91** (`CLEAN`) | Arch. (`q12-d`) | — | 3 / 1 |

---

## 2. Multi-Agent Architecture & Independence Rules

To prevent self-grading bias and bibliography hallucinations, separate **authorship** strictly from **examination and auditing**:

1. **Coordinator / Author Agent (1 instance; full read/write/shell/web tools):**
   * Transcribes prompts, calibrates exam rubric, performs pre-drafting web verification of tricky facts/citations, drafts and revises essays and historiography guides, runs deterministic Python verification scripts, and performs atomic merges only *after* certification.
2. **Independent Examiner Subagent Type (`history-examiner`, defined once via `define_subagent`):**
   * **Strict Sandbox:** `EnableWriteTools: false` (read-only file inspection + web search for independent verification + messaging back to Coordinator). Examiners **never** edit files directly.
   * **Persona & Mandate:** Senior British Civil Service Class I / Oxford Final Honour School Examiner. Ruthlessly grades every script out of 100 against six formal criteria; rejects any essay scoring `< 90/100` or containing *any* factual, chronological, geographical, map, or distinctiveness error.
3. **Sharded Subagent Topology (7 subagent instances total, reused across rounds via `send_message`):**
   * **1 Baseline Examiner:** Audits all 12 baseline answers end-to-end.
   * **4 Sharded Variant Examiners (Q1–Q3, Q4–Q6, Q7–Q9, Q10–Q12):** Grade variants in parallel. **Reuse these exact 4 subagents** during Phase 4 expansion so each retains full cross-essay memory of Baseline + Variants B–C when checking distinctiveness and cross-volume factual consistency.
   * **2 Sharded Historiography & Bibliography Auditors (Q1–Q6; Q7–Q12 + `index.md`):** Independently verify every primary/secondary author, exact title/subtitle, publication year, volume count, historiographical characterization, essay fidelity, and `#L...` anchor against external scholarly catalogs and the certified essay files. **Reuse these exact 2 auditors** during Phase 4 updates.
4. **Reactive Coordination:** Launch parallel subagents and end the turn to wait reactively for incoming reports—never poll in a loop.

### Models Used in Our Reference Execution

Our reference run executed inside **Google Antigravity** with **`gemini-4-neon-xhigh`** (Neon at `xhigh` reasoning effort) powering **every agent across every phase**. All 7 subagents were spawned with `Model: inherit` (inheriting the coordinator's exact frontier model rather than stepping down to a lighter tier like `flash` or `flash_lite`):

| Agent Role | Subagent Type | Model Used | Sandbox / Tools | Scope & Observed Execution Depth |
| :--- | :--- | :--- | :--- | :--- |
| **Coordinator / Author (Main)** | Main agent | `gemini-4-neon-xhigh` | Read/write/edit/shell/web | All 6 phases: prompt transcription, web pre-verification, drafting, rewrites, merges, Python verification |
| **Baseline Examiner (Q1–Q12)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Graded all 12 baseline answers across rejection/rewrite rounds (25 planner turns) |
| **Variant Examiner (Q1–Q3)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Graded initial variants + Phase 4 (`q1-d`, `q2-d`, `q3-c` & map) across rounds (29 planner turns) |
| **Variant Examiner (Q4–Q6)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Graded initial variants + Phase 4 (`q4-d`, `q5-d`, `q6-d`) across rounds (39 planner turns) |
| **Variant Examiner (Q7–Q9)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Graded initial variants + Phase 4 (`q7-d`, `q7-e`, `q8-d`, `q9-d`) across rounds (33 planner turns) |
| **Variant Examiner (Q10–Q12)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Graded initial variants + Phase 4 (`q10-d`, `q11-d`, `q12-d`) across rounds (30 planner turns) |
| **Historiography & Bibliography Auditor (Q1–Q6)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Audited `q01`–`q06` citations, volume spans, theses & anchors across initial + expansion rounds (44 planner turns) |
| **Historiography & Bibliography Auditor (Q7–Q12 + Index/Docs)** | `history-examiner` | `gemini-4-neon-xhigh` (`inherit`) | Read-only + web search | Audited `index.md`, `q07`–`q12` across initial + expansion rounds, plus final read-only audit of `README.md` & `REPLICATION_BRIEF.md` (55 planner turns) |

**Model-Selection Guidance for Replicating Agents:**
* **Do not downgrade examiners or bibliographic auditors to a weaker/faster model.** Catching multi-volume archival scope errors (e.g., Gachard stopping in 1577, Jedin Vol. 3 vs. Vol. 4, *Grazer Nuntiatur* Bands 3–5 stopping in 1602), subtle historical inversions, and ASCII map topology bugs required frontier-level reasoning paired with live web search.
* **Mandatory cross-family blind review for certification:** While isolated same-family subagents caught many initial flaws during drafting, our blind cross-model audit (`r = −0.305`) showed that same-family review alone missed real factual/map slips and over-rewarded narrow variants. Replicating teams must include a cross-family blind evaluation pass (Section 2 below) rather than relying solely on `Model: inherit`.

### Examiner Independence, Anti-Pollution Controls & Future Improvements

#### What Prevented Examiner Pollution in This Run
* **Fresh, isolated conversation contexts:** Every subagent started cleanly via `invoke_subagent` without access to the coordinator's drafting history, reasoning traces, discarded outlines, or pre-drafting web searches.
* **Strict read-only tool sandbox:** The `history-examiner` subagent type was configured with `EnableWriteTools: false`, `EnableMCPTools: false`, and `EnableSubagentTools: false`, preventing examiners from editing files or sharing scratch artifacts with the author.
* **Sharded separation with zero peer crosstalk:** Baseline grading (1 examiner), Variant grading (4 sharded examiners), and Historiography auditing (2 sharded auditors) ran in separate contexts and never communicated with one another.
* **Independent live external verification & hard zero-flaw gate:** Examiners and auditors ran their own independent web searches against external historical and library records under a strict `≥90/100` zero-error rule. Empirically, this had genuine adversarial bite: in Phase 4 Round 1, examiners rejected **12 of 13** newly drafted variants; in Phase 3 Round 1, auditors rejected **all 12** initial historiography guides—and even caught brand-new errors introduced *during* Round 1 edits on Round 2 (e.g., Jedin Vol. 3 vs. Vol. 4 and *Regimini universalis* in `q06`, and Campanella's 1836 Lugano Italian re-translation vs. Edmondo Solmi's 1904 edition in `q11`).

#### Honest Limitations & Residual Contamination Vectors in This Run
* **Same underlying model family (`gemini-4-neon-xhigh`):** Author and examiners inherited the exact same model, sharing training priors, stylistic preferences, and potential blind spots (no cross-model adversarial check).
* **Multi-round subagent reuse with fix-summary prompts (anchoring risk):** After a Round 1 `REJECT`, the coordinator re-messaged the *same* examiner with a summary of edits made. While this preserved cross-essay memory and ensured every flagged error was verified, listing edits in the re-submission prompt risks **anchoring / confirmation bias**—nudging the reviewer toward checking a list rather than conducting a cold re-read.
* **Non-blind labels and framing:** Essays were read with explicit headers (`Variant B — ...`, `Variant D — ...`) and coordinator framing (*"newly identified missing major historiographical variants"*), and historiography guides displayed prior numeric scores inline rather than being graded blind.
* **Shared read-only workspace visibility:** Subagents used the default inherited workspace view so they could cross-check distinctiveness and cross-volume consistency against sibling essays, rather than operating on isolated single-essay payloads.

#### Validated Dual-Model Certification Standard (Implemented in Our V2 Run)
1. **Two-Stage Dual-Model Gate (Stage A Blind Standalone → Stage B Distinctiveness & Consistency):** Never score Criterion 6 (*distinctiveness*) in the same pass as standalone prompt alignment. Run **Stage A** completely blind on a **different frontier model family** (`claude-fable-5-2`, `--effort high`, `/tmp` isolated, zero filesystem tools) using **cross-question sharding** (strictly at most 1 script per question per call—zero sibling contrast bias!), **additive 5 × 20 component subscores** summed deterministically in code (explicitly decoupled from the UK 0–70+ scale), a hard `fact_gate`, and a fair-play `unconfirmed_by_search` rule. Once essays pass Stage A (≥90 and zero `SUBSTANTIVE_ERROR`), run **Stage B** with read-only sibling auditors (`gemini-4-neon-xhigh`) to guarantee every surviving variant retains a genuinely distinct majority organizing thesis and cross-corpus factual/cartographic consistency.
2. **Canary Probe Before Full Re-Scoring:** Validate any calibrated rubric on a small cross-question slice (e.g., 12 scripts) embedding 1–2 known-flawed canaries before scaling—verifying that top scripts unlock above 91 while defective/off-prompt canaries still fail decisively (`q2-d` 74, `q9-d` 77 in our run).
3. **Auto-Archive Non-Standalone Lenses into Historiography:** If a variant cannot clear Stage A (≥90 standalone) and Stage B (majority distinctiveness) simultaneously within 2–3 revision passes, **archive it** (`archive/archived_specialist_variants.md`) and keep its scholarly genealogy and citations inside `historiography/` rather than watering it down into a clone of the baseline.
4. **Zero-Hint Cold Re-Submission:** Never summarize prior edits or argue why a defect was resolved; submit clean anonymized packets cold on every round.
5. **Independent Primary-Source & Catalog Check:** Where digitized primary sources or national library catalogs (BnF, WorldCat, DNB, British Library) are queryable, verify exact primary titles, incipits, edition dates, and multi-volume boundaries directly against bibliographic records prior to drafting *and* again independently during auditing.

---

## 3. End-to-End Replication Protocol (6 Phases)

### Phase 0 — Transcription, Exam-Rubric Calibration & Workspace Setup
1. **Transcribe every prompt verbatim** from the source exam paper (preserving original spelling, punctuation, and rubric line, e.g., *"Six questions and six questions only should be answered"*).
2. **Calibrate expected length to the historical exam format:**
   * A 3-hour British Civil Service paper requiring 6 answers grants **~30 minutes per essay**, corresponding in fluent examination handwriting to **~400–700 words** (target sweet spot: **~535–650 prose words**, or **~410–440 prose words + hand-drawn rough ASCII map** when a question requires a map).
   * Explicitly avoid essay-mill bloat (>750 words) and superficial bulleted outlines.
3. **Create a clean workspace directory** (with a `historiography/` subdirectory and a scratch staging area for uncertified drafts).

### Phase 1 — Baseline First-Class Suite + Adversarial Grading Loop
1. **Draft all 12 baseline answers** (`answers.md`), beginning with a clickable Markdown **Index of Questions** linked to explicit HTML anchors (`<a id="question-1"></a>` … `<a id="question-12"></a>`).
   * Each baseline essay should establish the classic, balanced, comprehensive First-Class synthesis for its prompt.
2. **Verify tricky primary dates/facts via web search** before submitting to the examiner.
3. **Run the Adversarial Rejection/Rewrite Loop:**
   * Send `answers.md` to the **Baseline Examiner**.
   * **Throw out or surgically rewrite every answer marked `REJECT` (<90/100 or any factual/scope flaw).**
   * Re-submit until **12/12 answers score ≥ 90/100 PASS with zero flaws**. Record every final numeric score in a score ledger.

### Phase 2 — Substantive Variants Suite + Sharded Multi-Examiner Loop
1. **Design an orthogonal variant matrix** for every prompt before writing:
   * Each variant must adopt a **genuinely distinct historiographical thesis, causal hierarchy, or analytical framework** (e.g., constitutional dualism vs. fiscal-military political economy; Pieter Geyl military geography vs. Habsburg accommodation & Barrier diplomacy; De Sanctis constriction vs. Wittkower Baroque revitalization)—**never** a stylistic paraphrase of the baseline.
   * For map/geography questions (like Q3), every variant must pair its fresh analytical framing with a **genuinely distinct rough map conception** (e.g., strategic Alpine-pass corridors rather than simple political adjacency).
2. **Draft variants** (`variants.md`) with a nested Index pointing to explicit anchors (`<a id="q1-b"></a>`, `<a id="q1-c"></a>`, etc.), respecting the same 30-minute word envelope.
3. **Dispatch in parallel to the 4 Sharded Variant Examiners** (3 questions per examiner).
4. **Iterate Reject → Rewrite → Re-Grade** until **100% of variants pass at ≥ 90/100** with zero factual, chronological, cartographic, or distinctness defects.
   * *Cross-Volume Sync Rule:* Whenever a variant audit uncovers a sharper primary-source nuance affecting a baseline answer (e.g., an exact treaty date or primary chronology), sync `answers.md` cleanly so no essay contradicts another across the corpus.

### Phase 3 — Per-Question Historiographical Guides + Multi-Round Bibliographic Audit
1. **Pre-verify bibliographies via web search** before drafting guides—checking exact author names, exact book/article titles & subtitles, original-language vs. English translation publication years, multi-volume counts/spans, and primary document dates.
2. **Create one Markdown file per question** (`historiography/q01_*.md` … `q12_*.md`) plus a master [historiography/index.md](../corpus/historiography/index.md), using a uniform structure for every guide:
   * Header with verbatim prompt, exam paper title, and clickable relative links (`../answers.md#question-1`, `../variants.md#q1-b`) to every certified answer (showing exact certified score).
   * **Comparative Summary Table** (Approach | Governing Thesis | Analytical Axis / Verdict | Signature Evidence).
   * **Dedicated Section per Approach (Line A, Line B, Line C, …):**
     * *Summary of the Approach*
     * *Why This Approach Is Valid* (including examination trade-offs/caveats)
     * *Historiographical Context* (scholarly genealogy)
     * *Major Authorities* split explicitly into **Primary** and **Secondary**
   * **Synthesis: How the Approaches Fit Together**
3. **Run the Automated Link & Anchor Checker** (Section 6) to verify that **every** cross-file Markdown link resolves to an existing file and exact `<a id="..."></a>` anchor.
4. **Dispatch to the 2 Sharded Independent Historiography & Bibliography Auditors** (Q1–Q6; Q7–Q12 + `index.md`).
5. **Apply every Critical, Major, Moderate, and Minor fix** and re-audit (Rounds 2–3 as needed) until **100% of files are certified CLEAN**.

### Phase 4 — Historiographical Gap Audit & Expansion Pass
1. **Read all 12 completed historiographical guides holistically** to identify any **genuinely major, canonical historiographical school** missing from any question—while strictly refusing to invent artificial or redundant filler.
   * *In our run, this surfaced 13 major missing schools* (1 each for Q1–Q6 and Q8–Q12, including a 3rd distinct map for Q3, plus 2 orthogonal missing schools for Q7: the Baltic-commercial *Dominium Maris Baltici* school and Eva Österberg's bottom-up peasant "interaction model").
2. **Use a Staging Scratch File (`scratch/new_major_variants_draft.md`):**
   * Draft all newly identified variants into the staging file first—**do not touch the certified `variants.md`** until every new draft passes independent grading.
   * Pre-verify tricky historical details via web search; verify prose word counts programmatically.
3. **Grade via the same 4 Sharded Variant Examiners** (reused via `send_message`). Reject, fix, and re-grade until **100% of new variants pass at ≥ 90/100**.
4. **Atomic Merge & Line-Anchor Remap:**
   * Merge all certified new variants into `variants.md` programmatically (updating the top Index and inserting each essay cleanly under its question section).
   * Programmatically extract the **new exact `<a id="..."></a>` line numbers for every variant** (since inserting earlier variants shifts all downstream line numbers!).
5. **Pre-verify every new primary/secondary citation**, update `historiography/index.md` and all affected `q01`–`q12` guides (refreshing **every** shifted `#L...` anchor, comparative matrix row, approach section, bibliography, and synthesis), run the link/anchor validator, and re-audit through the **same 2 Independent Auditors** until **100% CLEAN**.

### Phase 5 — Reading Roadmap & Final Integrity Verification
1. **Distill a readability-first reading guide strictly from the verified corpus:**
   * Start with high-craft general-reader panoramic gateways covering multiple questions simultaneously, followed by a topic-by-topic *Start Here (General Reader)* → *Go Deeper (Scholarly Classics)* progression and vivid primary sources.
2. **Run a final automated integrity sweep** checking every file path, internal index anchor across both essay volumes, and every cross-file relative Markdown link and `#anchor` across the entire repository (must exit with `Errors: 0`). *(If local line-number `file://#L...` links were used during IDE drafting, convert all links to portable relative Markdown `#anchor` links before pushing to GitHub.)*

---

## 4. Grading Rubric & Exit Gates

### Essay Examination Rubric (6 Criteria; Strictly ≥ 90/100 to PASS)
1. **Prompt Fidelity & Scope Discipline:** Directly answers every clause and verb of the prompt (*Define*, *Account for*, *Trace*, *How far*, *To what extent*) within exact geographical/chronological boundaries (e.g., strictly the German Habsburg *Erblande* up to 1618 in Q10; strictly 1521 Switzerland without 1524/1526/1536 anachronisms in Q3).
2. **Thesis Clarity & Analytical Architecture:** Opens with a sharp governing argument and sustains cohesive argumentative prose (no bulleted essay dumps).
3. **Factual, Chronological & Cartographic Precision (Zero-Error Gate):** Zero wrong dates, misattributed offices/treaties, causal inversions, or broken map adjacencies. *Any confirmed factual error triggers automatic REJECT regardless of prose elegance.*
4. **Interpretive Balance & Counter-Evidence:** Even strong revisionist theses must fairly handle major counter-evidence and state clear analytical caveats.
5. **30-Minute Exam Pacing:** Realistic handwritten exam envelope (**~535–650 prose-word sweet spot within a ~400–700 hard ceiling**; ~410–440 prose words + legible rough map for map questions).
6. **Substantive Distinctiveness (Variants Only):** Must embody a genuinely different historiographical school or explanatory axis from the baseline and sibling variants—never a reskinned paraphrase.

### Historiography Audit Exit Gate (`CLEAN` Required on Every File)
1. **Bibliographic Accuracy:** Exact author, title/subtitle, original vs. translation publication year, exact volume/part count, and exact scope of multi-volume series.
2. **Essay & Score Fidelity:** 100% faithful summaries, zero stale cross-references, exact certified numeric scores, and exact `#L...` anchor lines.
3. **Historiographical Accuracy:** Accurate characterization of each scholar's actual argument (never inverting a scholar's thesis or conflating rival schools).

---

## 5. High-Value Pitfalls Caught in Practice (Checklist for Future Agents)

Future agent teams should proactively guard against these exact failure modes caught during our independent audits:
* **Phantom or Conflated Primary Sources:** Do not assume founding charters exist without checking (e.g., Francis I's 1530 *Lecteurs Royaux* had treasury *mandements de paiement*, not a formal charter; there was no 1624 universal Roman Index—only a Congregation decree condemning Marino's *L'Adone*; Paul IV's 1559 Index was titled *Index auctorum et librorum*, not *Index Librorum Prohibitorum*; *Actas de las Cortes de Castilla* begin in 1563, not under Charles V).
* **Multi-Volume Scope Traps:** Always verify *which years* a published archival series or multi-volume work actually covers (e.g., Gachard's *Correspondance de Philippe II* stops in 1577 before Parma; Jedin Vol. 3 covers 1547–1552, not Paul IV; *Svenska Riksdagsakter* Vols. I–IV stop at 1598; *Grazer Nuntiatur* published Bands 3–5 cover Porzia only to 1602; Tschudi's *Chronicon* stops at 1470).
* **Inverted Scholarly Theses & Chapter Misattributions:** Verify what a famous scholar *actually argued* and *which chapter* they wrote in edited volumes (e.g., Benedetto Croce polemicized *against* Baroque rehabilitation; Muzaffar Alam broke with Irfan Habib's impoverishment thesis; E. I. Kouri stopped at 1560 in Grell's *Scandinavian Reformation* while Ingun Montgomery wrote the post-1560 chapter; Thomas Kaufmann's 2017 *Luther's Jews* translates *Luthers Juden* [2014], not *Luthers "Judenschriften"* [2011]).
* **Subtle Chronological & Technical Inversions:** Watch for compressed timelines (e.g., John III's July 1569 noble privileges preceded the Dec 1570 Stettin ransom; Rudolf II's Imperial Nunciature sat in Prague 1583–1612, not Vienna; Akbar's 1579 *Mahzar* proclaimed him *Sultan-i Adil / Imam-i Adil* above any *mujtahid*; Henri Estienne's 1562 Latin Sextus Empiricus was printed in Geneva, not Paris; *laboureurs* and *manouvriers* were opposite rural classes; the Little Ice Age was already severe in the 1590s).
* **Shifted Line Anchors After Merges:** Whenever inserting new variants into a single compiled Markdown file, **always** re-extract and update every downstream `#L...` anchor programmatically and verify with a script.
* **ASCII Map Geometry:** Check every cardinal direction (N/S/E/W), every neighbor pair, and ensure foreign/unacquired territories never sit inside subject-territory legend brackets.

---

## 6. Drop-In Automated Verification Scripts

Run these deterministic Python checks after every drafting, merge, or historiography edit pass:

### A. Prose Word-Count Checker (Stripping Headings & ASCII Map Blocks)
```python
import re

def check_word_counts(md_path):
    with open(md_path, "r", encoding="utf-8") as fh:
        txt = fh.read()
    parts = re.split(r'(<a id="[^"]+"></a>)', txt)
    for i in range(1, len(parts), 2):
        aid = re.search(r'id="([^"]+)"', parts[i]).group(1)
        body = parts[i + 1].split("\n---\n")[0]
        fence = chr(96) * 3
        prose_only = re.sub(rf'{fence}text.*?{fence}', '', body, flags=re.S)
        prose_lines = [l for l in prose_only.splitlines() if not l.strip().startswith("#")]
        print(f"{aid:12s}: {len(' '.join(prose_lines).split()):3d} prose words")
```

### B. Full Corpus Cross-File Relative Link & Anchor Validator
```python
import os, re, glob

def verify_corpus(
    root_dir,
    answers_fname="general_modern_history_period_iii_answers.md",
    variants_fname="general_modern_history_period_iii_variants.md",
    expected_baseline=12,
    expected_variants=23,
):
    md_files = sorted(
        glob.glob(os.path.join(root_dir, "*.md"))
        + glob.glob(os.path.join(root_dir, "historiography", "*.md"))
    )
    link_re = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
    errors, checked = 0, 0

    for f in md_files:
        with open(f, "r", encoding="utf-8") as fh:
            content = fh.read()
        cur_dir = os.path.dirname(f)
        for m in link_re.finditer(content):
            href = m.group(2)
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            checked += 1
            if href.startswith("#"):
                target_path, frag = f, href[1:]
            else:
                rel_part, _, frag = href.partition("#")
                target_path = os.path.normpath(os.path.join(cur_dir, rel_part))
            if not os.path.exists(target_path):
                print(f"MISSING FILE in {os.path.relpath(f, root_dir)}: {href}")
                errors += 1
                continue
            if frag:
                with open(target_path, "r", encoding="utf-8") as tf:
                    target_txt = tf.read()
                if f'id="{frag}"' not in target_txt:
                    print(f"MISSING ANCHOR in {os.path.relpath(f, root_dir)}: {href}")
                    errors += 1

    for fname, count in [(answers_fname, expected_baseline), (variants_fname, expected_variants)]:
        with open(os.path.join(root_dir, fname), "r", encoding="utf-8") as fh:
            txt = fh.read()
        aids = set(re.findall(r'<a id="([^"]+)"></a>', txt))
        ilinks = re.findall(r'\]\(#([^)]+)\)', txt)
        if len(ilinks) != count or set(ilinks) != aids:
            print(f"INTERNAL LINK MISMATCH in {fname}: links={len(ilinks)}, anchors={len(aids)}")
            errors += 1

    print(f"Checked {len(md_files)} markdown files ({checked} relative/internal links). Errors: {errors}")
    return errors == 0
```
