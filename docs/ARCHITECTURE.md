# Generalized Architecture: Six-Gate Content-CI & Dual-Gate Cross-Model Certification

This document abstracts the multi-agent workflow, blind cross-model evaluation harness, and empirical lessons validated in this repository into a **domain-agnostic systems blueprint**. While this reference implementation uses an early modern European history examination (*General Modern History, Period III, 1521–1715*) as its testbed, the architecture generalizes to **any interpretive, essay-based, or multi-perspective knowledge domain**—including Philosophy, Law, Economics, Political Science, International Relations, Literary Criticism, Sociology, Public Policy, Bioethics, and Systems/Software Architecture Design Reviews (RFCs/ADRs).

---

## 1. Generalizing the Exercise: From "Exam Paper" to a Six-Gate Control Plane

Strip away historical subject matter, and an examination paper is a **formal task-and-verification specification**. Every element of the exercise maps directly onto a reusable systems primitive:

| Examination Primitive | Generalized Systems Primitive | Cross-Domain Equivalents |
| :--- | :--- | :--- |
| **The Exam Paper** | **Canonical Prompt Portfolio** (`N` bounded problems defining a domain surface) | Appellate issue docket, RFC backlog, policy memo slate, curriculum test bank |
| **30-min / ~600-word / Rough Map Rule** | **Deliverable Constraint Envelope** (length, time budget, format, required structured artifacts) | Page cap, latency/cost SLA table, topology diagram, formal citation rules |
| **"Answer 6 of 12" & Variant Count** | **Portfolio Selection & Adaptive Branch-Depth Policy** (which prompts to tackle and how many orthogonal lenses `k_i` each warrants) | Prioritizing high-impact RFCs; assigning 3–4 competing analyses to contested policy questions and 2 to binary-axis questions |
| **Examiner Marking Passes** | **Decoupled Verification Middleware ("Content CI")** (declarative scoring passes acting as automated QA gates over content diffs) | Unit tests + linters + static analysis + peer review, generalized to long-form reasoning |

### End-to-End Gated Control Plane

```mermaid
flowchart TD
    PORT["Canonical Prompt Portfolio & Deliverable Constraint Envelope"] --> G0["Gate 0: Portfolio Selection & Triage (Coverage, Novelty, Standalone Viability)"]
    G0 -->|"Defer Narrow Scope"| META["Layer 4: Meta-Analysis & Synthesis Layer"]
    G0 -->|"Admit Active Slot"| GEN["Content Generation (Model Family A: Baselines + Orthogonal Lenses)"]
    GEN --> G1["Gate 1: Deterministic Linter (USD 0 — Length, Schema, Links, Formatting)"]
    G1 -->|"Syntax / Budget Violation"| GEN
    G1 -->|"Clean"| PACK["Double-Blind Anonymizer & Cross-Question Sharder (<= 1/Prompt/Call)"]
    G2["Gate 2: Judge Calibration Meta-Gate (Stratified Positive + Negative Canaries)"] -->|"Rubric Validated"| G3
    G2 -->|"Scale Drift / Leniency"| FIXR["Recalibrate Decomposed Rubric"] --> G2
    PACK --> G3["Gate 3 (Stage A): Blind Standalone Quality & Oracle Gate (Model Family B + Live Verification)"]
    G3 -->|"Pass (Score >= T & Zero Substantive Errors)"| G4["Gate 4 (Stage B): Sibling-Aware Diversity & Cross-Corpus Consistency Gate (Read-Only)"]
    G3 -->|"Fail"| G5["Gate 5: Adaptive Compute & Stop-Loss Routing Gate"]
    G4 -->|"Distinct + Consistent"| CERT["Dual-Certified Active Corpus (Layers 1 & 2)"]
    G4 -->|"Baseline Convergence / Cross-Item Defect"| G5
    G5 -->|"Fixable & Within R_max / B_max"| REWRITE["Targeted Revision (Defect List Only)"] --> G1
    G5 -->|"Irreconcilable Trade-Off or Cap Hit"| ARCH["Layer 3: Preserved Archive (Verbatim + Rationale)"]
    G5 -->|"High-Stakes Ambiguity"| HUMAN["Human Domain Escalation"]
    CERT --> SYNC["Immutable Provenance JSON + Sync Meta-Analysis & Reading Layer"]
    ARCH --> SYNC
```

### The Six Gates Defined

| Gate | Control Objective | Mechanism / Signal | Routing Outputs |
| :--- | :--- | :--- | :--- |
| **Gate 0: Portfolio Selection & Triage** | *What questions to answer & initial branch budget* | Scores candidate prompts and perspective slots on domain coverage, marginal novelty, and **predicted standalone viability** before investing drafting compute. | `ADMIT_ACTIVE`, `DEFER_TO_META_NOTE`, `DROP` |
| **Gate 1: Deterministic Linter** | *Zero-cost structural & rendering hygiene* | Automated checks on word/token bounds, required structured artifacts (maps/tables/code), schema conformance, relative links/anchors, and Markdown rendering traps. | `PASS` → Gate 3; `FAIL` → immediate automated/author fix |
| **Gate 2: Judge Calibration Meta-Gate** | *Unit-testing the scorer itself* | Runs a stratified **Canary Suite** (~10–15% sample: positive anchors + borderline probes + known-fail negative controls) before any judge/rubric change gates production content. | `CALIBRATED` → unlock Gate 3; `MISCALIBRATED` → recalibrate rubric first |
| **Gate 3: Stage A — Blind Standalone Gate** | *Intrinsic quality & grounded accuracy* | Cross-family judge in an isolated sandbox (`/tmp`), double-blind, **cross-question sharded (`≤1` item/prompt/call)**, decomposed `K × M` additive rubric + hard external-oracle `fact_gate` + fair-play `unconfirmed` buffer. | `PASS` (`score ≥ T` & `fact_gate ≠ SUBSTANTIVE_ERROR`) → Gate 4; `FAIL` → Gate 5 |
| **Gate 4: Stage B — Portfolio Diversity & Consistency Gate** | *Preventing mode collapse & cross-item contradictions* | Sibling-aware read-only auditor inspecting all active variants for a prompt side by side to detect **baseline convergence**, diagram/fact inconsistencies, and metadata drift. | `PROMOTE` → Active Corpus; `DEFECT` → Gate 5 |
| **Gate 5: Adaptive Compute & Stop-Loss Gate** | *Resource allocation & bounded convergence* | Deterministic state machine reading `(defect_class, score_gap, rewrite_round, spend_so_far, Stage A/B conflict)` against explicit caps `R_max` and `B_max`. | `REVISE` (targeted patch), `ARCHIVE` (preserve verbatim + distill to synthesis), `ESCALATE` (human review) |

---

## 2. Adaptive Resource Allocation & Stop-Loss Governance

Rather than allocating uniform compute across every prompt and variant, Gate 0 and Gate 5 govern spend dynamically:

1. **Variable Portfolio Depth (`k_i`):** Avoid rigid per-prompt quotas (e.g., forcing 4 variants on every question). Let empirically validated pluralism set branch depth—high-debate topics sustain 3–4 dual-certified standalone lenses (e.g., Q4 and Q11 in our reference run), while tighter structural or binary-axis prompts settle cleanly at 2 opposite poles (e.g., Q1, Q9, Q10).
2. **Staged Compute Funnel:** Escalate verification spend strictly from cheapest to most expensive:
   * Zero-cost deterministic linters (Gate 1) → small `~10–15%` Canary Probe (Gate 2) → single-pass blind cross-family audit (Gate 3) → targeted rewrite loops *only* for candidates with high expected marginal lift (narrow gap to threshold and concrete, localized defects).
3. **Hard Stop-Loss & Pareto Retirement:** Enforce explicit per-item rewrite caps (`R_max`, typically 2–3 rounds) and spend caps (`B_max`). Halt compute immediately and route to the **Archive Layer** whenever an item:
   * Fails core prompt scope (`prompt_coverage` well below threshold) rather than localized detail;
   * Exhibits non-monotonic score progress across consecutive passes; or
   * Hits an **irreconcilable Dual-Gate trade-off** (passing Gate 3 only when collapsing into a paraphrase of the baseline, and falling below threshold when sharpened to satisfy Gate 4).

---

## 3. Scoring Passes as a Decoupled Quality-Check Layer ("Content CI")

A central architectural insight of this design is **decoupling scoring passes completely from content generation** so verification functions as reusable CI/CD middleware over a knowledge repository:

* **Declarative Rubric-as-Code:** Component definitions (`prompt_coverage`, `thesis_and_analysis`, `factual_and_technical_precision`, `evidence_and_balance`, `craft_and_pacing`), pass thresholds, hard `fact_gate` rules, and JSON output schemas live in version-controlled scripts (`benchmark/run_calibrated_eval.sh`), independent of the authoring agent.
* **Meta-Testing the Judge (Gate 2):** Any prompt edit, rubric tweak, or judge-model upgrade must pass the stratified Canary Suite before gating content—preventing silent regressions in judge strictness or scale calibration.
* **Incremental Diff Re-Certification:** Because Gate 3 is strictly standalone and cross-question sharded, modifying *one* document requires re-running Gate 1 + Gate 3 only on the edited artifact(s) and Gate 4 only on that prompt's sibling set—never re-scoring the entire corpus from scratch.
* **Immutable Provenance Ledger:** Every scoring pass appends structured JSON (`components`, `fact_gate`, `verified_errors`, `unconfirmed_by_search`, `model_id`, `tool_calls`, `cost_usd`) rather than overwriting prior evaluations, enabling longitudinal audits and cross-model regression benchmarks.

---

## 4. The Four-Layer Corpus Data Model

Partition generated knowledge into four cross-linked layers with strict inclusion invariants:

| Layer | Role | Inclusion Invariant | Reference Implementation |
| :--- | :--- | :--- | :--- |
| **1. Canonical Baselines** | One balanced, authoritative response per prompt covering the full prompt scope. | Must pass Gate 1 + Gate 3 standalone under authentic format/length constraints. | [general_modern_history_period_iii_answers.md](../corpus/general_modern_history_period_iii_answers.md) |
| **2. Orthogonal Variants** | Substantively distinct analytical frameworks ("schools of thought") for each prompt. | **Standalone Completeness Invariant:** Must pass Gate 3 standalone *and* Gate 4 distinctiveness (majority distinct thesis and evidentiary spine). | [general_modern_history_period_iii_variants.md](../corpus/general_modern_history_period_iii_variants.md) |
| **3. Preserved Archive** | Specialist, narrow, or Pareto-dominated probes that add intellectual value but fail standalone/distinctiveness jointly. | Retired unmodified with archival rationale and score trajectory; never silently deleted, never polluting the active corpus. | [archive/archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) |
| **4. Meta-Analysis & Reading Layer** | Field map explaining *why* every active and archived line is valid, backed by audited authorities, plus a tiered reading guide. | Covers **100% of active + archived lines** with independently verified primary and secondary citations. | [historiography/index.md](../corpus/historiography/index.md), [READING_GUIDE.md](../corpus/READING_GUIDE.md) |

### The Standalone Completeness Invariant
In multi-perspective corpora, two competing philosophies exist: *(a)* treat variants as complementary supplements to a baseline, or *(b)* require every active answer to stand completely on its own. Requiring **(b) Standalone Completeness**—allowing enough shared core material to satisfy every clause of the prompt while preserving a majority distinct thesis—produces far more durable primary artifacts, while Layer 3 (`archive/`) and Layer 4 (`meta-analysis/`) preserve valuable narrow lenses that cannot survive standalone constraints.

---

## 5. Six-Phase Multi-Agent Production Lifecycle

1. **Phase 1 — Constraint Calibration & Canonical Baselines:** Define the Deliverable Constraint Envelope (length, time budget, required visual/structured artifacts). Draft baselines and pass them through independent review.
2. **Phase 2 — Divergent Variant Generation:** Enumerate orthogonal analytical lenses per prompt (e.g., institutional, material/economic, intellectual/cultural, comparative/structural) and draft standalone candidates.
3. **Phase 3 — Meta-Analytical Synthesis & Citation Grounding:** Map all lines to primary and secondary scholarship, audited by an independent, live-search-enabled verifier to eliminate hallucinated titles, years, editions, or attributions.
4. **Phase 4 — Literature Gap-Filling:** Compare the corpus against the Phase 3 literature map to spot omitted major schools and draft targeted additions.
   * *Empirical caution:* Phase 4 gap-fillers are the highest-risk cohort for narrow scope (in our reference run, **76.9%** of Phase 4 gap-fillers were ultimately retired to the Archive Layer, versus **0%** of baselines and **13.0%** of initial variants). Apply Gate 0 standalone triage rigorously here.
5. **Phase 5 — Blind Cross-Model Stress Testing (Gates 2 & 3):** Calibrate the cross-family judge via Canary Probe, then audit the full corpus under zero-leakage isolation.
6. **Phase 6 — Dual-Gate Refinement & Certification (Gates 3, 4 & 5):** Run bounded revision loops alternating between blind standalone grading (Stage A) and sibling-aware distinctiveness/consistency auditing (Stage B), routing irreconcilable probes cleanly to the Archive Layer and syncing Layers 3–4.

---

## 6. Anti-Contamination & Psychometric Calibration Standards

### Four Isolation Barriers (Gate 3)
1. **Process & Workspace Isolation:** Run judges as stateless, zero-persistence subprocesses (`--no-session-persistence`, read-only verification tools only) launched outside the repository tree (`/tmp`). Zero access to git history, author transcripts, filenames, or sibling files.
2. **Double-Blind Anonymization:** Strip cohort tags (`Baseline`, `Variant B`, `Phase 4`), thesis titles, prior scores, and telltale subheadings via deterministic packet generation ([build_blind_packets.py](../benchmark/build_blind_packets.py)), keeping ID mappings solely in `blind_key.json`.
3. **Cross-Question Sharding (`≤1` Script per Prompt per Call):** Never place multiple answers to the same prompt inside a single judge prompt; doing so induces listwise sibling-contrast bias and winner-take-all quotas.
4. **Cross-Family Diversity + External Verification Oracle:** Pair Model Family A authoring with Model Family B blind auditing equipped with live external verification (web search, statutory DB, compiler, or solver).

### Four Calibration Controls (Gate 2)
1. **Deterministic Decomposed Additive Rubric (`K × M`):** Replace holistic 0–100 marks (prone to scale collision and ceiling aversion) with `K` orthogonal integer components (e.g., `5 × 20 = 100`) summed deterministically, with explicit top-band anchors (`18–20 = solid-to-outstanding top tier`).
2. **Hard Categorical Verification Gate (`fact_gate`):** Enforce `CLEAN` / `MINOR_NUANCE` / `SUBSTANTIVE_ERROR` backed by `verified_errors`; any `SUBSTANTIVE_ERROR` fails automatically regardless of numeric total.
3. **Fair-Play `unconfirmed_by_search` Buffer:** Log esoteric claims that quick lookup neither confirms nor refutes neutrally without point deductions unless counter-evidence contradicts them.
4. **Stratified Canary Validation:** Verify that positive anchors break the old ceiling **while negative known-fail canaries remain decisively suppressed** before running a full corpus evaluation.

---

## 7. Domain Adaptation Matrix

Keep Gates 0–5, the Four-Layer Model, and the Content-CI verification layer intact; swap only four domain-specific slots:

| Knowledge Domain | Prompt Portfolio Unit | Orthogonal Variant Lenses (Examples) | External Verification Oracle | Domain-Specific Precision Artifacts |
| :--- | :--- | :--- | :--- | :--- |
| **History & Humanities** | Exam essays / historiography prompts | Institutional, economic/material, cultural/intellectual, social/bottom-up, comparative | Live web search over academic monographs & encyclopedias | Rough maps, chronologies, primary-source attributions |
| **Philosophy & Ethics** | Normative or conceptual prompts | Deontological, consequentialist, virtue-ethical, pragmatist, critical | Stanford Encyclopedia of Philosophy / primary-text lookup | Formal argument validity, textual citations, counterexample rigor |
| **Law & Constitutional Analysis** | Issue-spotter or appellate prompts | Originalist/textualist, doctrinal/precedential, purposivist, law-and-economics, comparative | Case-law / statutory lookup (exact holdings, citations, years) | Case holdings, statutory text accuracy, procedural posture |
| **Economics & Public Policy** | Policy evaluation / macro-micro prompts | Neoclassical/market, institutional/political-economy, Keynesian/fiscal, behavioral, empirical-causal | Economic data & peer-reviewed empirical literature search | Quantitative magnitudes, identification assumptions, counterfactuals |
| **Political Science / IR / Sociology** | Structural or explanatory essays | Realist, liberal-institutionalist, constructivist, world-systems, bureaucratic-politics | Treaties, historical events, empirical datasets | Causal mechanism clarity, case-selection validity |
| **Systems & Software Architecture** | Architecture Decision Records / RFCs | Consistency-first, availability/eventual-consistency, serverless/managed, edge-first, cost-optimized | Official technical docs, benchmarks, RFC specs, prototype tests | Topology diagrams, failure-mode tables, latency/throughput bounds |

---

## 8. Key Failure Modes & Anti-Patterns (Empirical Checklist)

1. **Same-Family Echo Chamber:** Relying solely on subagents from the authoring model family yields inflated pass rates and misses shared blind spots (`r = −0.305` against blind cross-family scores in our testbed).
2. **Sibling-Grouped Grading:** Placing multiple candidates for the same prompt in one judge call creates artificial spread and hidden-reference anchoring. Always shard cross-question (`≤1` per prompt/call).
3. **Rewriting Before Calibrating:** Editing content to overcome an uncalibrated grader's scale ceiling degrades strong artifacts. Always pass Gate 2 (Canary Suite) before Gate 3 re-scoring.
4. **The Over-Stuffing Reflex:** When patching missing scope under strict length limits, LLM rewriters pack dense parenthetical lists into cramped prose, dragging down craft/pacing (the lowest-scoring final component in our testbed at `17.43/20`).
5. **The Convergence Trap (Mode Collapse):** Optimizing variants solely against a blind standalone judge pulls them toward baseline paraphrases. Always pair Gate 3 (blind standalone) with Gate 4 (sibling-aware distinctiveness).
6. **Sunk-Cost Thrashing:** Forcing a narrow specialist lens through unbounded rewrites wastes compute and produces muddled hybrids. Enforce Gate 5 caps (`R_max`, `B_max`) and archive cleanly.
7. **Unverified Bibliography Drift:** Even frontier models subtly hallucinate publication years, subtitles, or translators when synthesizing reading lists. Ground every citation against live external lookup.
