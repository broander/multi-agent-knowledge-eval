# Generalized Architecture: Six-Gate Content-CI

This blueprint abstracts our workflow, blind cross-model harness, and empirical lessons into a **domain-agnostic six-gate architecture** grounded in [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md). Companion docs: [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md), [CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md), [PAPER.md](PAPER.md), [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md).

> **Scope Note:** Only **Mode 4** (our 12-question, 48-essay history testbed; `1×1` pair `gemini-4-neon-xhigh` × `claude-fable-5-2`; no human panel or repeat-run `pass^k`) was executed here. The table in Section 1 clearly marks which gates actually ran, which are hindsight proposals motivated by failures here, and which are untested target-state extensions drawn from external literature.

---

## 1. Upstream Grounding Router & Six-Gate Control Plane

Route grounding upstream by **corpus geometry** rather than defaulting to upfront ingestion or mega-context dumps:

1. **Mode 1 — Direct Long Context (`<200k` tokens)** *(untested extension)*: Bounded packs (deal rooms, RFCs); pass files directly and verify key figures deterministically.
2. **Mode 2 — Search + Isolated Compression** *(untested extension)*: Private, dynamic, or huge corpora (STORM / Co-STORM; Anthropic multi-agent pattern, ~15× chat tokens). Sub-agents compress hits under **source-quality filters against SEO content farms**, state separation, and recursion/token caps against context clutter.
3. **Mode 3 — GraphRAG** *(untested extension)*: Static huge archives needing global themes (high indexing cost; smooths outlier detail).
4. **Mode 4 — Parametric-First + Post-Hoc Oracle** *(tested here)*: Broad public knowledge; focus live checks on dates, names, maps, and citations.

### End-to-End Gated Control Plane

```mermaid
flowchart TD
    PORT["Prompt Portfolio"] --> ROUTER["Grounding Router (Modes 1-4)"]
    ROUTER --> G0["Gate 0: Scope Triage"]
    G0 -->|"Drop"| DROP["Dropped"]
    G0 -->|"Defer"| META["Layer 4: Meta-Analysis"]
    G0 -->|"Admit"| GEN["Drafting (Family A)"]
    GEN --> PILOT["Pilot Coding (15-30; 3-5 Brief)"]
    PILOT -->|"Taxonomy"| G2["Gate 2: Canary Suite"]
    GEN --> G1["Gate 1: Linter (USD 0)"]
    G1 -->|"Fail"| GEN
    G1 -->|"Clean"| PACK["Blind Sharder"]
    G2 -->|"Calibrated"| G3
    G2 -->|"Drift"| FIXR["Recalibrate Rubric"] --> G2
    PACK --> G3["Gate 3 (Stage A): Blind Floor"]
    G3 -->|"Fail"| G5["Gate 5: Stop-Loss Router"]
    G3 -->|"Baseline or Brief"| SAMPLE{"Human Sample or Full Review?"}
    G3 -->|"Layer 2 Variant"| G4["Gate 4 (Stage B): Diversity Audit"]
    G4 -->|"Distinct"| SAMPLE
    G4 -->|"Defect"| G5
    SAMPLE -->|"Sampled / Single Brief"| HUMAN["Human Review and Friction"]
    SAMPLE -->|"Unsampled Corpus Remainder"| CERT["Certified (Layers 1-2)"]
    G5 -->|"Within Caps"| REWRITE["Defect-Only Revision"] --> G1
    G5 -->|"Cap or Conflict"| ARCH["Layer 3: Archive"]
    G5 -->|"Ambiguous"| HUMAN
    HUMAN -->|"Rejected (Capped)"| G5
    HUMAN -->|"Approved"| CERT
    CERT --> SYNC["Provenance and CI"]
    ARCH --> SYNC
    META --> SYNC
```

### Control Plane Gates & Verification Status

| Stage / Gate | Status | Mechanism & Guardrails | Routing |
| :--- | :--- | :--- | :--- |
| **Gate 0: Triage** | Proposed *(hindsight)* | Pre-draft screen on coverage, novelty, and standalone viability. | `ADMIT`, `DEFER`, `DROP` |
| **Pilot Coding** | Proposed *(external)* | Open/axial-code `15–30` corpus outputs (`30–100` high-volume) to curb criteria drift; single briefs use `3–5` prototypes. | Taxonomy → Gate 2 |
| **Gate 1: Linter (`USD 0`)** | Partially tested | Deterministic length, map, link, arithmetic, schema, and blank-line-before-`---` checks (word counts and schemas ran here; unified pre-flight linting was motivated after `4` late `---` traps). | `PASS` → Pack; `FAIL` → Author |
| **Gate 2: Canary Suite** | Tested here *(sizing rule untested)* | Positive + negative canaries verifying known-strong drafts clear the pass floor and known-flawed negatives fail. Our run probed `12/48` (`25%`; `USD 2.35`; `5/12` cleared `≥90` on composite, `q1-a` fell `91→89`, both negatives failed at `74` and `77`); `~10–15%` corpus sizing is an unvalidated rule of thumb. | `CALIBRATED` → Gate 3; `DRIFT` → Recalibrate |
| **Gate 3 (Stage A): Blind Floor** | Tested here *(composite)* / Proposed *(floor & private pack)* | Stateless cross-family judge (`/tmp`, zero repo access), double-blind, cross-question sharded (`≤1`/prompt/call), oracle `fact_gate` + neutral `unconfirmed_by_search`. **Recommended pass rule:** `fact_gate != SUBSTANTIVE_ERROR` AND **`prompt_coverage ≥ 18/20`** (failing off-prompt `q9-d` at `13/20` despite `MINOR_NUANCE`), with remaining components diagnostic *(our run gated on composite `≥90` + `fact_gate`)*. | Baselines/briefs → Sample/Human; Layer 2 → Gate 4; `FAIL` → Gate 5 |
| **Gate 4 (Stage B, Optional)** | Partially tested | Layer 2 multi-variant only (skip baselines/briefs). Read-only sibling audit catching cloning and cross-item defects. *Limitation:* ran on authoring family `gemini-4-neon`, not an independent vendor; target-state requires an independent family or canary calibration. | `PROMOTE` → Sample/Human; `DEFECT` → Gate 5 |
| **Gate 5: Stop-Loss Caps** | Proposed *(hindsight)* | Routes on failed Gate 3/4 checks, rounds, spend, and Stage A/B conflict against `R_max = 2–3` (unvalidated rule of thumb) and `B_max`. | `REVISE` (defects), `ARCHIVE`, `ESCALATE` |
| **Incremental CI Diff Re-Runs** | Proposed *(external)* | Versioned rubric scripts trigger Gate 1 + Gate 3 on edited files (plus Gate 4 on siblings), with capability/regression splits and `pass^k`. | `PASS` → Commit; `FAIL` → Block |

**Single-Brief Scale-Down (Untested Target-State):** One-off briefs replace `15–30` pilot outputs and corpus canaries with **`3–5` human-reviewed draft prototypes + `1–2` seeded error controls on a copy of the brief**, check `fact_gate` against the private source pack, skip Gate 4, apply `100%` human review, and skip CI regression/`pass^k`.

---

## 2. Pass Rule, Human Bottleneck & Persuasive Boundary

### Concrete Gate 3 Pass Rule & Anti-Goodhart Constraint
Gate 3 should pass strictly on **`fact_gate != SUBSTANTIVE_ERROR` plus `prompt_coverage ≥ 18/20`** (or an equivalent task-specific required-clause checklist), reporting the remaining components and craft diagnostically. Defining the coverage floor concretely matters: negative control `q9-d` (`77`) cleared `fact_gate` as `MINOR_NUANCE` and fails only on `prompt_coverage = 13/20`. Our repo *as run* gated on composite `≥90` + `fact_gate` over up to 4 recert rounds: `exam_craft_and_pacing` was already lowest pre-revision (`17.1` across the 10 active canaries) and finished at `17.43/20` (`17.50` unedited `n = 14` vs. `17.38` rewritten `n = 21`—a confounded `0.12` gap), while `10/35` certified scripts sat on `90` (`10/9/9/7` distribution)—consistent with, not proof of, threshold-chasing.

### Human Bottleneck, Editing Friction & Corpus Sampling *(Untested Extension)*
Define **editing friction** concretely (*minutes to publishable* or *`%` tokens edited* on floor-passing drafts); heavy cuts signal drafting or Goodharting flaws, not a missing LLM style judge. Scale human review by corpus size: **`100%` review on single high-stakes briefs** and small corpora (`<50` items), a **stratified `50`-item calibration sample on mid-size corpora (`50–500` items)**, and **`max(50, 2–5%)` on large corpora (`>500`)**—with unsampled items certified conditionally once the sampled gold set passes replacement thresholds. Rejected drafts return to Gate 5 (capped at `R_max`); recurring cuts become Gate 2 negative canaries.

### Persuasive-Synthesis Boundary *(Untested Extension)*
* **Decouple factuality from framing:** Hackenburg et al. (*Science*, 2025) showed methods boosting persuasiveness systematically lower factual accuracy. Audit atomic claims, counter-evidence, and claim-to-evidence certainty separately; forbid framing passes from adding unverified claims.
* **Red-team vs. oracle split:** Use skeptical LLM personas strictly as objection brainstormers—**never** pass/fail oracles (social sycophancy in ELEPHANT; LLM human-replacement eligibility must be validated per task via Alt-Test [Calderon et al., ACL 2025], where passing is task- and model-dependent). Validate persuasion on target humans (editing friction, panels, or decisions; optionally scaled via PPI).

---

## 3. Lifecycle, Four-Layer Model & Archive Reconciliation

Ship the simplest deterministic workflow first; **reject unconstrained Multi-Agent Debate (MAD)**, which degrades under inter-agent sycophancy.

1. **Baselines → Variants → Meta-Analysis:** Lock bounds, draft Layer 1 baselines, add orthogonal Layer 2 variants only where pluralism warrants (`k = 2–4` here), and audit Layer 4 citations.
2. **Expansion Variants (Skip Without Gate 0):** Unscreened expansion additions fell from `93.85` same-family to `83.23` blind cross-family with a **`10/13` (`76.9%`) archive rate** (vs. `0/12` baselines and `3/23 = 13.0%` initial variants).
3. **Stop-Loss & Archive Timeline (`13` Archived = `6 + 2 + 5`):** We propose capping retries at `R_max = 2–3` in hindsight—our run took `4` recert rounds, including `6` V2 passes each on archived `q1-c`, `q9-c`, and `q10-b`.

| Archive Wave | Count | Scripts | Context |
| :--- | :---: | :--- | :--- |
| Post-V1 (no V2 eval) | 6 | `q5-d`, `q6-d`, `q7-d`, `q7-e`, `q10-d`, `q12-d` | Retired after V1 uncalibrated audit |
| V2 negative canaries | 2 | `q2-d` (74 `SUBSTANTIVE_ERROR`), `q9-d` (77) | Pre-archived; scored in 42-script pre-fix pass (`15/42` total; `15/40` remaining) |
| Post-Round 1 | 2 | `q1-d`, `q8-d` | Retired after 2 V2 evals |
| Late recert / Stage B | 3 | `q1-c`, `q9-c`, `q10-b` | Retired after 6 V2 evals each (leaving `35/35` certified) |

| Layer | Role | Inclusion Invariant | Reference Artifact |
| :--- | :--- | :--- | :--- |
| **1. Canonical Baselines** | Authoritative answer | Gate 1 + Gate 3 + **Target-State: Human review** *(linked repo baselines cleared partial Gate 1 checks + Gate 3 only, no human panel; skips Gate 4)*. | [general_modern_history_period_iii_answers.md](../corpus/general_modern_history_period_iii_answers.md) |
| **2. Orthogonal Variants** | Distinct frameworks | **Standalone Completeness:** Gate 3 standalone + optional Gate 4 (+ Target-State Human review). | [general_modern_history_period_iii_variants.md](../corpus/general_modern_history_period_iii_variants.md) |
| **3. Preserved Archive** | Narrow/dominated probes | Retired verbatim with rationale and trajectory; never deleted. | [archived_specialist_variants.md](../corpus/archive/archived_specialist_variants.md) |
| **4. Meta-Analysis & Guide** | Field map + bibliography | Covers 100% of active and archived lines with audited citations (logged to CI sync). | [historiography/index.md](../corpus/historiography/index.md), [READING_GUIDE.md](../corpus/READING_GUIDE.md) |

---

## 4. Content-CI, Reliability Evals & Isolation Controls

* **Rubric-as-Code & Incremental Diff Re-Runs *(proposed CI target-state)*:** Rules, `fact_gate`, and schemas live in versioned scripts ([run_calibrated_eval.sh](../benchmark/run_calibrated_eval.sh)); target-state CI re-runs Gate 1 + Gate 3 on edited files (and Gate 4 on siblings).
* **Capability vs. Regression & `pass@k` / `pass^k` *(untested extension)*:** Split Capability Evals from ~100%-pass Regression Evals; track `pass@k` for drafting and `pass^k` for verification gates (single-pass ran here; one-off briefs skip CI regression).
* **Immutable End-State Provenance *(tested here)*:** Grade committed files on disk, never self-reports, logging JSON (`model_id`, components, `fact_gate`, searches, cost) to [results.json](../benchmark/results.json) and [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json).
* **Isolation & Calibration *(tested here; private-pack oracle untested)*:** Stateless `/tmp` judges (zero repo access), metadata stripping ([build_blind_packets.py](../benchmark/build_blind_packets.py)), and cross-question sharding (`≤1`/prompt/call). On composite `≥90`, `5/12` canaries cleared (`90–93`, `q1-a` fell `91→89`) while negatives failed (`74`, `77`). Private corpora additionally require vendor privacy approval and source-chunk `fact_gate` checks.

---

## 5. Domain Adaptation Matrix & Risk Register

| Domain | Portfolio Unit | Orthogonal Lenses | External Oracle | Precision Artifacts |
| :--- | :--- | :--- | :--- | :--- |
| **History & Humanities *(Tested Here)*** | Exam / historiography prompts | Institutional, material, cultural, social, comparative | Monographs & encyclopedias | Rough maps, chronologies, attributions |
| **Law & Policy *(Illustrative — Untested)*** | Appellate / policy briefs | Textualist, doctrinal, purposivist, law-and-economics | Case-law, statutes, datasets | Holdings, citations, base rates |
| **Systems / RFCs *(Illustrative — Untested)*** | ADRs / design reviews | Consistency-first, availability-first, managed, edge | Specs, benchmarks, tests | Topologies, SLAs, failure tables |

### Observed in This Repo
1. **Cross-Family Disagreement & Miscalibration:** Same-family passed `48/48` vs. blind V1 `11/48` (`r = −0.305`, `ρ = −0.338`); calibrated pre-fix (`42` scripts, `USD 9.03`) passed `15/42` (`15/40` remaining): baselines jumped `4/12 → 10/12`, initial variants stayed flat (`5/23 → 4/23`). One `1×1` pair cannot separate self-preference from severity/blinding.
2. **Unscreened Expansion & Uncapped Retries:** `10/13` (`76.9%`) expansion archival and `6` V2 passes each on `q1-c`/`q9-c`/`q10-b` (Section 3).
3. **Stage A False Negative & Anecdotal Convergence:** Blind Stage A missed `q3-c`'s map inversion (caught by Stage B), and Stage B flagged 3 baseline-overlap variants (`q5-c`, `q7-b`, `q9-c`; anecdotal, uncontrolled, authoring-family auditor).
4. **Possible Craft Threshold-Chasing:** Lowest craft mean (`17.43`, though already lowest at `17.1` pre-revision in the 10 active canaries) and `10/35` scripts on `90`—consistent with, not proof of, Goodharting (Section 2).

### Literature-Derived / Unvalidated Risks
1. **Unconstrained MAD & Synthetic Persona Oracles *(Untested)*:** Peer debate collapses via sycophancy; simulated personas fail as persuasion graders (Section 2).
2. **Persuasion–Accuracy Erosion & Context Clutter *(Untested)*:** Persuasive optimization erodes factuality and multi-agent search runs ~15× chat tokens—decouple fact checks and cap tokens/state.
