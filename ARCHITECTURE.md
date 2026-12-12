# Generalized Architecture: Multi-Perspective Scholarly Corpus Generation & Dual-Gate Cross-Model Certification

This document abstracts the end-to-end multi-agent workflow, evaluation methodology, and empirical lessons validated in this repository into a **domain-agnostic blueprint**. While this reference implementation covers an early modern European history examination (*General Modern History, Period III, 1521–1715*), the underlying architecture applies directly to **any interpretive, essay-based, or multi-school knowledge domain**—including Philosophy, Law, Economics, Political Science, International Relations, Literary Criticism, Sociology, Public Policy, Bioethics, and structured Systems/Architecture Design Reviews.

---

## System Overview

Most LLM-generated educational or analytical corpora fail in one of three predictable ways: they collapse into a single "average consensus" voice, they hallucinate citations or niche facts that same-family judges overlook, or they produce clever specialist takes that fail to stand on their own as complete answers.

This architecture solves all three by combining a **four-layer knowledge model**, **blind cross-model psychometric evaluation**, and a **two-stage Dual-Gate certification loop** that simultaneously enforces *standalone excellence* and *genuinely distinct perspectives*.

```mermaid
flowchart TD
    P["Prompt Set & Authentic Format Spec"] --> P1["Phase 1: Canonical Baselines (Model Family A)"]
    P1 --> P2["Phase 2: Orthogonal Variants (Model Family A)"]
    P2 --> P3["Phase 3: Meta-Analysis & Verified Citation Audit"]
    P3 --> P4["Phase 4: Literature Gap-Filling"]
    P4 --> PACK["Double-Blind Anonymizer & Cross-Question Sharder"]
    PACK --> CANARY["Canary Probe Calibration (Positive + Negative Anchors)"]
    CANARY -->|"Rubric Unlocks Ceiling & Fails Canaries"| STAGEA["Stage A: Blind Standalone Gate (Model Family B + Live Verification)"]
    CANARY -->|"Scale Drift or Leniency Detected"| FIXRUBRIC["Recalibrate Component Rubric"]
    FIXRUBRIC --> CANARY
    STAGEA -->|"Score >= Threshold & Zero Substantive Errors"| STAGEB["Stage B: Sibling-Aware Distinctiveness & Consistency Audit (Read-Only)"]
    STAGEA -->|"Defects Fixable Within Cap"| REWRITE["Targeted Revision (Preserve Distinct Thesis)"]
    STAGEA -->|"Too Narrow or Hits Iteration Cap"| ARCHIVE["Archive Layer (Verbatim Preservation + Rationale)"]
    STAGEB -->|"Distinct Thesis + Cross-Corpus Consistent"| CERT["Dual-Certified Active Corpus"]
    STAGEB -->|"Converged on Baseline or Structural Error"| DECISION{"Can Sharpen Without Losing Standalone Score?"}
    DECISION -->|"Yes"| REWRITE
    DECISION -->|"No (Irreconcilable Trade-Off)"| ARCHIVE
    REWRITE --> STAGEA
    CERT --> SYNC["Sync Meta-Analysis, Reading Guide & Provenance JSON"]
    ARCHIVE --> SYNC
```

---

## 1. The Four-Layer Corpus Data Model

Rather than storing flat model outputs, partition the corpus into four cross-linked layers with strict separation of concerns:

| Layer | Role | Inclusion Invariant | Reference Implementation |
| :--- | :--- | :--- | :--- |
| **1. Canonical Baselines** | One balanced, authoritative response per prompt covering the full prompt scope. | Must clear the top-tier bar standalone under authentic format/length constraints. | [general_modern_history_period_iii_answers.md](general_modern_history_period_iii_answers.md) |
| **2. Orthogonal Variants** | Substantively distinct analytical frameworks ("schools of thought") for each prompt. | **Standalone Completeness Invariant:** Must stand completely on its own as a top-tier answer while preserving a *majority distinct thesis and evidentiary spine*. | [general_modern_history_period_iii_variants.md](general_modern_history_period_iii_variants.md) |
| **3. Preserved Archive** | Specialist, narrow, or micro-lens probes that add intellectual value but cannot carry a full standalone answer. | Retired unmodified with archival rationale and score trajectory; never silently deleted, never left polluting the active corpus. | [archive/archived_specialist_variants.md](archive/archived_specialist_variants.md) |
| **4. Meta-Analysis & Reading Layer** | Field map explaining *why* every active and archived school is valid, backed by audited authorities, plus a tiered reading guide. | Covers **100% of active + archived lines** with independently verified primary and secondary citations. | [historiography/index.md](historiography/index.md), [READING_GUIDE.md](READING_GUIDE.md) |

### The Standalone Completeness Invariant
In multi-perspective corpora, two competing philosophies exist: *(a)* treat variants as complementary supplements to the baseline, or *(b)* require every active answer to stand completely on its own. Requiring **(b) Standalone Completeness**—allowing enough shared core material to satisfy every clause of the prompt while keeping a majority novel thesis—produces far more durable primary artifacts, while Layer 3 (`archive/`) and Layer 4 (`meta-analysis/`) capture valuable narrow lenses that cannot survive standalone constraints.

---

## 2. Six-Phase Multi-Agent Production Lifecycle

1. **Phase 1 — Format Calibration & Canonical Baselines:** Before drafting, establish authentic domain constraints (target length, time budget, required structural elements or diagrams). Generate baselines and iteratively gate each through an independent examiner until 100% pass.
2. **Phase 2 — Divergent Variant Generation:** Enumerate orthogonal analytical lenses per prompt (e.g., institutional, material/economic, intellectual/cultural, comparative/structural) and draft variants gated by the same examiner standard.
3. **Phase 3 — Meta-Analytical Synthesis & Citation Verification:** Write per-prompt comparative guides mapping each variant to primary and secondary literature. Audit every citation with an independent, live-search-enabled verifier to eliminate hallucinated titles, years, editions, or misattributed arguments.
4. **Phase 4 — Systematic Gap-Filling:** Compare the corpus against the Phase 3 literature map to identify omitted major schools; draft new candidates to close those gaps and update the meta-analysis.
   * *Empirical caution:* Phase 4 gap-fillers are disproportionately likely to be hyper-specialized monograph themes that struggle under standalone grading. Expect a higher archival rate from this cohort.
5. **Phase 5 — Blind Cross-Model Stress Testing:** Audit the full corpus with a **different model family** under strict anti-contamination controls (Section 3) and a calibrated additive rubric (Section 4).
6. **Phase 6 — Dual-Gate Revision, Archiving & Certification:** Run bounded rewrite loops (e.g., max 2–3 cycles) alternating between Stage A (blind standalone certification) and Stage B (sibling-aware distinctiveness & consistency auditing), retiring irreconcilable probes cleanly to the Archive Layer.

---

## 3. Anti-Contamination & Blind Evaluation Architecture

Standard "LLM-as-a-Judge" pipelines suffer from severe examiner pollution. Four architectural barriers eliminate it:

1. **Process & Workspace Isolation:** Execute graders in stateless, zero-persistence subprocesses (`--no-session-persistence`, read-only verification tools only) launched from an isolated working directory outside the repository (e.g., `/tmp`). The grader must have zero access to git history, author transcripts, filenames, or sibling documentation.
2. **Double-Blind Anonymization:** Pass scripts through a deterministic packet builder (`build_blind_packets.py`) that strips all cohort labels (`Baseline`, `Variant B`, `Phase 4`), thesis titles, prior scores, and telltale subheadings, recording the mapping only in a private `blind_key.json`.
3. **Cross-Question Sharding (≤1 Script per Prompt per Call):** **Never place multiple answers to the same prompt in a single grading context.** Grouping sibling variants induces artificial relative ranking, winner-take-all quotas, and hidden-reference bias. Sharding packets so each prompt appears *at most once per call* enforces genuine standalone evaluation.
4. **Cross-Family Model Diversity + External Verification Oracle:** Author with Model Family A and blind-grade with Model Family B equipped with live search (or a domain-specific verification oracle such as a legal database, compiler, or theorem prover). Cross-family grading breaks shared style preferences and catches persistent factual errors that same-family subagents rationalize away.

---

## 4. Psychometric Rubric Calibration Protocol

A cross-model judge can produce low pass rates for two completely different reasons: genuine content defects or **scoring-scale miscalibration**. Always diagnose calibration *before* launching mass rewrites.

### Four Calibration Controls
1. **Replace Holistic Scores with Deterministic Additive Components:** Single holistic 0–100 grades frequently trigger scale collision (e.g., mapping academic essays onto compressed 70–88 university scales) and ceiling aversion. Instead, require `K` orthogonal integer components (e.g., `5 × 20 = 100`) whose deterministic arithmetic sum yields the total score, with explicit band descriptors anchored at the top tier (`18–20 = solid-to-outstanding top tier`):
   * `prompt_coverage` (0–20): Full, proportional coverage of every clause, operative verb, and scope boundary.
   * `thesis_and_analysis` (0–20): Sharp, sustained explanatory architecture rather than descriptive listing.
   * `factual_and_technical_precision` (0–20): Exact accuracy of domain particulars, dates, citations, formulas, or diagrams.
   * `evidence_and_balance` (0–20): Concrete supporting particulars paired with honest engagement with counter-evidence.
   * `craft_and_pacing` (0–20): Authentic format/length calibration, lucid prose, and coherent progression.
2. **Hard Categorical Verification Gate (`fact_gate`):** Require an explicit enum (`CLEAN` / `MINOR_NUANCE` / `SUBSTANTIVE_ERROR`) alongside arrays of `verified_errors` and `minor_nuances`. Enforce a hard policy rule: **any `SUBSTANTIVE_ERROR` fails the script automatically regardless of numeric score.**
3. **Fair-Play `unconfirmed_by_search` Rule:** Instruct the grader to log niche, esoteric claims that a quick verification lookup neither confirms nor refutes in an `unconfirmed_by_search` array *without* docking points unless counter-evidence actually contradicts them. This prevents false-negative penalties on genuine specialist detail.
4. **Mandatory Canary Probe Validation:** Before running a full corpus re-score on a newly calibrated rubric, evaluate a small stratified **Canary Probe (~10–15% of the corpus)** containing:
   * **Positive anchors:** Clearly top-tier items expected to break the previous ceiling.
   * **Borderline probes:** Items sitting near the pass threshold.
   * **Negative (known-fail) canaries:** Items with confirmed factual errors or narrow off-prompt scope.
   * **Validation criterion:** Proceed to full re-scoring *only* if positive anchors unlock above the old ceiling **while negative canaries remain decisively suppressed**.

---

## 5. The Dual-Gate Certification Pattern (Solving the Convergence Trap)

Iterative revision against a blind standalone grader introduces a subtle failure mode we call the **Convergence Trap**:

> As a variant is rewritten to satisfy every clause of the prompt for a blind grader who cannot see the baseline, the variant naturally pulls in canonical facts, consensus narrative beats, and standard counter-arguments—gradually converging into a paraphrase of the baseline while earning a high blind score.

Solving the Convergence Trap requires **two orthogonal gates** that deliberately hold opposing information horizons:

| Gate | Information Horizon | Evaluator Role | Primary Question Answered |
| :--- | :--- | :--- | :--- |
| **Stage A: Blind Standalone Gate** | **Zero sibling visibility** (cross-question sharded, double-blind) | Model Family B + Live Verification Oracle | *"Does this script stand completely on its own as a top-tier, error-free answer to the prompt?"* |
| **Stage B: Cross-Corpus Distinctiveness & Consistency Audit** | **Full sibling visibility** (all active scripts for a prompt read side by side) | Model Family A or Independent Read-Only Auditor | *"Does each variant maintain a genuinely distinct thesis and evidentiary spine, and are all active scripts mutually consistent in facts, diagrams, and formatting?"* |

### The Clean Retirement Rule
When an item fails Stage B for baseline overlap and is re-sharpened into a genuinely distinct lens, re-submit it to Stage A. If re-sharpening drops it below the Stage A standalone bar (an **irreconcilable Dual-Gate trade-off**), or if an item fails to clear Stage A within a fixed **iteration cap (2–3 rewrite rounds)**:
1. **Retire it cleanly** to the Archive Layer with its unmodified text, score trajectory, and archival rationale.
2. **Preserve its analytical thread and citations** inside the Meta-Analysis Layer so zero intellectual breadth is lost.

---

## 6. Domain Adaptation Matrix

To apply this architecture to a new field, keep the pipeline, Dual-Gate structure, and isolation harness intact, and swap four domain-specific slots:

| Knowledge Domain | Prompt / Task Unit | Orthogonal Variant Lenses (Examples) | External Verification Oracle | Domain-Specific Precision Artifacts |
| :--- | :--- | :--- | :--- | :--- |
| **History & Humanities** | Exam essays / historiography prompts | Institutional, economic/material, cultural/intellectual, social/bottom-up, comparative | Live web search over academic monographs & encyclopedias | Rough maps, chronologies, primary-source attributions |
| **Philosophy & Ethics** | Normative or conceptual prompts | Deontological, consequentialist, virtue-ethical, pragmatist, feminist/critical | Stanford Encyclopedia of Philosophy / primary-text lookup | Formal argument validity, textual citations, counterexample rigor |
| **Law & Constitutional Analysis** | Issue-spotter or appellate prompts | Originalist/textualist, doctrinal/precedential, purposivist, law-and-economics, comparative | Case-law / statutory lookup (exact holdings, citations, years) | Case holdings, statutory text accuracy, procedural posture |
| **Economics & Public Policy** | Policy evaluation / macro-micro prompts | Neoclassical/market, institutional/political-economy, Keynesian/fiscal, behavioral, empirical-causal | Economic data & peer-reviewed empirical literature search | Quantitative magnitudes, identification assumptions, counterfactuals |
| **Political Science / IR / Sociology** | Structural or explanatory essays | Realist, liberal-institutionalist, constructivist, Marxist/world-systems, bureaucratic-politics | Treaties, historical events, empirical datasets | Causal mechanism clarity, case-selection validity |
| **Systems & Software Architecture** | Architecture Decision Records / RFCs | Consistency-first, availability/eventual-consistency, serverless/managed, edge-first, cost-optimized | Official technical docs, benchmarks, RFC specs, prototype tests | Topology diagrams, failure-mode tables, latency/throughput bounds |

---

## 7. Engineering Hygiene & Provenance Invariants

Treat a scholarly or analytical knowledge corpus with the same automated verification discipline as production software:

* **Structured Provenance Logs:** Persist machine-readable JSON outputs for every benchmark phase (`results.json`, `results_v2_calibrated.json`) recording per-component scores, categorical verification gates, trajectories across rounds, tool-call counts, and API costs. Never overwrite earlier phase baselines—append or version them so every design decision remains auditable.
* **Deterministic Repo Validators:** Run automated checks before every commit/release to verify:
  1. **100% link and anchor integrity** across all Markdown files (zero broken relative paths or fragment anchors).
  2. **JSON schema and arithmetic consistency** (every total equals the exact sum of its components; summary means/counts match the underlying item array).
  3. **Format and rendering invariants** (word-count bounds, blank lines before `---` horizontal rules to prevent CommonMark Setext heading bugs, zero trailing whitespace).
  4. **Zero environment leaks** (no hardcoded local paths, temporary files, or `__pycache__` artifacts).
* **Model & Budget Governance:** Pin explicit model identifiers across every run—never silently mix model tiers inside a single benchmark table—and track cost per certified item alongside pass rates so stakeholders can evaluate quality-per-dollar trade-offs transparently.

---

## 8. Key Failure Modes & Anti-Patterns (Empirical Checklist)

1. **Same-Family Echo Chamber:** Relying solely on subagents from the authoring model family yields inflated pass rates and misses shared blind spots (in our reference run, initial intra-family scores showed `r = −0.305` against blind cross-model scores).
2. **Sibling-Grouped Grading:** Placing multiple answers to the same prompt in one judge call creates artificial score spread and unfair baseline anchoring. Always shard cross-question (`≤1` script per prompt per call).
3. **Blindly Rewriting Before Calibrating:** Rewriting content to fix an uncalibrated grader's scale ceiling wastes tokens and degrades strong scripts. Always run a small mixed Canary Probe first.
4. **The Over-Stuffing Reflex:** When told to fix thin coverage or narrow scope, LLM rewriters often pack parenthetical dates and lists into cramped sentences, tanking craft/pacing scores. Enforce explicit prose-craft and word-budget components.
5. **The Convergence Trap:** Optimizing variants solely for a blind standalone grader causes them to drift into baseline clones. Always pair Stage A (blind standalone) with Stage B (sibling-aware distinctiveness).
6. **Sunk-Cost Thrashing:** Forcing an inherently narrow specialist lens through endless rewrites wastes budget and produces bloated compromises. Cap iterations and archive cleanly.
7. **Unverified Bibliography Drift:** Even top frontier models subtly hallucinate publication years, subtitle phrasing, or translator names when synthesizing reading lists. Always verify every citation against live external lookup.
