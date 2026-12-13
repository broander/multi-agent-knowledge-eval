# Process Outline & Operational Checklist: AI Knowledge Synthesis & Persuasive Generation for Human Consumption

A practical, copy-paste-ready engineering playbook for building any new project where AI systems must **synthesize complex knowledge accurately** *and* **craft persuasive, high-trust outputs for real human decision-makers** (e.g., strategy memos, policy briefs, legal analyses, investment theses, op-eds, architecture RFCs, or educational corpora).

Grounded in the empirical lessons of this repository ([PAPER.md](PAPER.md), [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md)) and 2023–2026 evaluation research, every phase explicitly flags the **commonly missed failure modes** that silently break real-world pipelines.

---

## Quick Process Map (6 Phases)

```text
Phase 0: Scope, Personas, Voice Bank & Stop-Loss Rules
   ↓
Phase 1: Grounded Evidence Ledger & Adversarial Counter-Evidence (Separate from Writing)
   ↓
Phase 2: Baseline + Orthogonal Drafting, BLUF Structure & Fact-Preserving Voice Shaping
   ↓
Phase 3: Build & Unit-Test the Verification Layer (Linters + Canary-Calibrated Cross-Family Judges)
   ↓
Phase 4: Multi-Gate Verification (Facts, Proportionality, Voice, Skeptical Stakeholders, Diversity)
   ↓
Phase 5: Bounded Rewrites, Stop-Loss Archiving & Human Gold Calibration (PPI / AltRA-Test)
   ↓
Phase 6: Release Hygiene, Immutable Provenance & Real-World Feedback Back Into Canaries
```

---

## Phase 0: Problem Definition, Audience & Governance *(Before Writing Any Prompt)*

### Core Steps
* [ ] **Define the concrete decision objective:** State explicitly what belief update, choice, or action the output is meant to inform—and draw a hard line separating legitimate persuasion from manipulation.
* [ ] **Lock the Deliverable Constraint Envelope:** Specify target length/reading time, format, required structured artifacts (tables, diagrams, executive summary, citations), and explicit scope boundaries.
* [ ] **Build Incentive-Grounded Reader Personas (Not Demographic Stereotypes):** For every target stakeholder (e.g., *Sponsor*, *Skeptical CFO*, *Legal/Risk*, *Technical Reviewer*), specify:
  * Prior beliefs & mental models
  * Concrete KPIs, incentives & career/budget stakes
  * Veto criteria & loss-aversion triggers
  * Attention budget (e.g., 2 minutes vs. 20 minutes) & likely killer objections
* [ ] **Assemble a Golden Style & Voice Bank:** Collect 10–50 real human exemplars of the desired speaker voice, define register/authority (*ethos*), and compile an explicit **banned cliché / "AI slop" list**.
* [ ] **Set Portfolio & Stop-Loss Rules Up Front:** Define expected branch depth (`k_i`—allowing variable depth by topic pluralism rather than forced quotas), rewrite cap (`R_max`, typically 2–3 rounds), per-item budget cap (`B_max`), and clear retirement criteria (when to archive vs. rewrite).

### Commonly Missed in Phase 0
* [ ] **Isolating negative constraints:** Listing *only* what you want and forgetting to write explicit binary rules for what the output must **never** claim, imply, omit, or sound like.
* [ ] **Pre-committing falsification triggers:** Forgetting to require *"what evidence would change this recommendation?"*—without falsification criteria, persuasive writing reads like advocacy rather than decision support.
* [ ] **Designing for a single idealized reader:** Real persuasion usually fails because it convinces the friendly sponsor while triggering an avoidable veto from finance, legal, or technical reviewers.

---

## Phase 1: Grounded Knowledge Intake & Evidence Discipline *(Synthesis Layer)*

### Core Steps
* [ ] **Decouple research from persuasive drafting:** Build a structured **Evidence Ledger** first; never let a persuasive writer invent, remember, or cherry-pick its own supporting evidence on the fly.
* [ ] **Tag every factual item with an epistemic confidence tier:** Categorize claims as *Verified Fact / Primary Data*, *Strong Consensus*, *Contested Estimate*, or *Speculative Forecast*.
* [ ] **Run an Adversarial Counter-Evidence Search before drafting:** Actively retrieve base rates, failed precedents, and the strongest arguments *against* the emerging thesis so the draft addresses them honestly.
* [ ] **Verify every citation against live external sources:** Confirm exact author names, titles, publication years, editions, statutes, case holdings, or URLs before drafting begins.

### Commonly Missed in Phase 1
* [ ] **100%-true cherry-picking:** Every cited fact passes fact-checking cleanly, yet the synthesis misleads by omitting the base rate or ignoring 10 contrary studies.
* [ ] **Silent confidence inflation:** Allowing cautious source language (*"one pilot suggests…"*) to silently harden into unqualified certainty (*"evidence proves…"*) during summarization.
* [ ] **Unverified bibliography drift:** Trusting frontier LLMs to recall exact dates, page numbers, subtitles, or attributions from pretraining memory.

---

## Phase 2: Architecture, Drafting & Voice Shaping *(Generation Layer)*

### Core Steps
* [ ] **Draft the Canonical Baseline first:** Produce one balanced, complete standalone version covering every clause of the prompt before branching into alternative viewpoints or stakeholder framings.
* [ ] **Enforce the Standalone Completeness Invariant on variants:** If generating multiple angles, require every active variant to stand completely on its own while retaining a majority distinct thesis and evidentiary spine.
* [ ] **Design for Cognitive Load & Progressive Disclosure (BLUF):** Put the core recommendation, stakes, and bottom line unmistakably in the first 60 seconds; layer supporting depth progressively so busy readers can scan without losing nuance.
* [ ] **Steelman objections & deliver productive pushback:** Address the strongest version of counter-arguments, and preserve uncomfortable truths even when they challenge the stakeholder's initial preference.
* [ ] **Apply Fact-Preserving Voice Polishing (*Transsuasion*):** Refine cadence, diction, and authority against the Golden Style Bank as a separate pass—explicitly forbidding new unsupported facts or inflated certainty tags.

### Commonly Missed in Phase 2
* [ ] **The Over-Stuffing Reflex:** Under tight length caps, LLM editors cram parenthetical dates, caveats, and lists into dense sentences, wrecking readability and pacing.
* [ ] **Sycophantic framing:** Softening or burying inconvenient evidence to match an opinionated user or stakeholder prompt.
* [ ] **Strawmanning counter-arguments:** Dismissing weak caricatures in a throwaway sentence instead of honestly weighing the strongest counter-case.
* [ ] **Style edits mutating facts:** Letting a "make this punchier" polish pass quietly strip qualifiers or exaggerate causal claims.

---

## Phase 3: Build & Unit-Test Your Verification Layer *(Content CI — Before Judging Content)*

### Core Steps
* [ ] **Gate 1 — Deterministic Linter (USD 0):** Automate zero-cost checks before any LLM judge runs:
  * Word/token budgets & required artifact presence (tables, diagrams, falsification triggers)
  * Link, anchor, schema, and Markdown rendering hygiene (e.g., blank lines before `---` rules)
  * Embedding/N-gram overlap alarms (catching baseline drift early)
  * Stylometric anti-slop checks (banned phrases, sentence-length variance, parenthetical density)
* [ ] **Build Decomposed, Prompt-Specific Rubrics (Human-Reviewed):** Replace holistic 1–5 or 0–100 marks with explicit **additive components** or **atomic binary Pass/Fail checklists**, adding an explicit **length-neutrality clause** and **isolating negative constraints separately**. *Always have a human inspect LLM-drafted rubrics before deploying them.*
* [ ] **Enforce Zero-Leakage Judge Isolation:**
  * Run judges in stateless, sandboxed subprocesses outside the authoring context and repository tree.
  * Strip all cohort tags (`Baseline`, `Variant`, `Revision 3`), author names, and prior scores.
  * **Shard cross-question (`≤1` draft per prompt per judge call)** to eliminate sibling-contrast bias.
  * Use a **cross-family judge** or a **3+ family Jury (PoLL)**—never rely solely on the authoring model family.
* [ ] **Gate 2 — Canary Calibration & Perturbation Suite (Unit-Test the Judge First):** Before editing *any* content, validate the judge on a small mixed set containing:
  * Known-good positive anchors (must clear the top band without artificial ceiling compression)
  * Known-bad negative canaries (subtle factual error, cherry-picking, narrow scope, sycophancy—must decisively fail)
  * Controlled single-variable perturbations (*+30% verbosity padding*, *1 subtle factual inversion*, *cross-family style rewrite* to measure self-preference delta)

### Commonly Missed in Phase 3
* [ ] **Rewriting content before calibrating the judge:** Fixing essays to beat a broken scoring ceiling degrades strong work and wastes compute.
* [ ] **Grouping sibling drafts in one judge call:** Induces artificial relative ranking and winner-take-all bias.
* [ ] **Same-family echo chambers:** Same-family subagents can pass 100% of drafts while correlating negatively with blind cross-family ground truth.
* [ ] **Omitting an `unconfirmed_by_search` fair-play buffer:** Without it, strict search-grounded judges unfairly dock valid niche claims when quick lookup is inconclusive.
* [ ] **Forcing chain-of-thought *after* the verdict:** Always require step-by-step verification rationale *before* emitting the score or binary Pass/Fail token.

---

## Phase 4: Multi-Gate Content Verification *(Decoupled Quality-Check Middleware)*

### Core Steps
* [ ] **Gate 3A — Atomic Factuality & Epistemic Calibration Gate:**
  * Extract verifiable atomic claims separately from interpretive prose.
  * Verify against live external oracles (web search, databases, code/calculations); enforce a hard `fact_gate` where **any verified substantive error fails automatically** regardless of prose quality.
  * Audit **linguistic assertiveness vs. evidence strength**—penalize confident overclaiming on estimates and timid hedging on settled facts.
* [ ] **Gate 3B — Evidence Proportionality, Rhetorical Integrity & Decision Utility Gate:**
  * Run an **Adversarial Evidence-Completeness check** searching for omitted base rates or stronger counter-evidence.
  * Run the isolated negative-constraint checklist for strawmanning, buried downsides, and logical fallacies.
  * Verify concrete decision utility: clear recommendation, bounded costs/risks, reversibility, and explicit falsification triggers.
* [ ] **Gate 3C — Voice Fidelity & Transsuasion Gate:** Check alignment with the Golden Style Bank, confirm zero slop regressions, and confirm 100% factual claim preservation after voice editing.
* [ ] **Gate 3D — Skeptical Stakeholder & Two-Hop Durability Gate:**
  * Run drafts past **incentive-grounded, skeptical stakeholder personas** (measuring actual *decision/vote shifts*, not polite praise).
  * Run 2–3 rounds of hostile cross-examination to see if killer objections were preempted.
  * Run a **Two-Hop Durability Test:** check whether a reader convinced by the brief can defend its logic against a skeptical peer one turn later.
* [ ] **Gate 4 — Sibling-Aware Distinctiveness & Cross-Corpus Consistency Gate (Read-Only):** Inspect all active drafts for the same prompt *side by side* to catch **baseline convergence (mode collapse)**, cross-document factual contradictions, and diagram/formatting mismatches.

### Commonly Missed in Phase 4
* [ ] **Unconstrained Multi-Agent Debate (MAD):** Letting agents freely debate drafts causes **inter-agent sycophancy** and **consensus collapse**, where smooth rhetoric overrides truth. Keep judges isolated and evidence-gated.
* [ ] **Cooperative "yes-man" persona simulators:** Generic persona prompts politely agree with almost anything unless explicitly engineered with realistic friction, veto criteria, and skepticism.
* [ ] **Trusting blind standalone grading to preserve diversity:** Optimizing solely for a blind single-draft judge pulls every variant into a paraphrase of the baseline unless paired with Stage B side-by-side audits.
* [ ] **Checking truth without checking durability:** Flashy pitches that persuade on first read but collapse under one colleague's question fail in real organizations.

---

## Phase 5: Adaptive Routing, Stop-Loss & Human Calibration

### Core Steps
* [ ] **Gate 5 — Deterministic Routing (`PROMOTE` / `REVISE` / `ARCHIVE` / `ESCALATE`):**
  * Pass rewriters *only* the specific verified defect list (never vague *"make this better"* prompts).
  * Enforce hard rewrite (`R_max`) and spend (`B_max`) caps.
  * **Clean Retirement Rule:** Immediately archive any candidate that fails core scope, fails to improve across consecutive passes, or hits an irreconcilable quality-vs.-distinctiveness trade-off; preserve its text in an Archive Layer and distill its core insight into a synthesis guide.
* [ ] **Run Blinded Human Gold Calibration (2–5% Stratified Sample):** Have real target readers or domain experts blindly grade a small stratified sample—**mandatory for persuasion, voice, and editing friction**, where automated LLM evaluators still fail human-replacement tests far more often than on factual accuracy.
* [ ] **Statistically Debias Corpus Metrics:** Use **Calibrated Prediction-Powered Inference (PPI)** on the human gold sample to compute unbiased corpus-level confidence intervals, and run an **Alt-Test / AltRA-Test** to certify which evaluation dimensions can safely run without human review.

### Commonly Missed in Phase 5
* [ ] **Sunk-cost thrashing:** Burning 5+ rewrite rounds trying to rescue a narrow angle that should have been archived after Round 2.
* [ ] **Trusting automated persuasion scores blindly:** Automated persuasion evaluators correlate weakly across methods and conflate persuasion capability with model safety refusals—never skip human target-reader checks on persuasive deliverables.
* [ ] **Silently deleting failed drafts:** Losing provenance, failure diagnostics, and valuable specialist threads instead of archiving them cleanly.

---

## Phase 6: Release Hygiene, Provenance & Continuous Learning

### Core Steps
* [ ] **Run Final Automated Release Audits:** Verify 100% link/anchor integrity, component-sum arithmetic, schema validity, zero leaked local paths/prompts, and consistent metadata across every file.
* [ ] **Persist Immutable Provenance Logs:** Save structured JSON evaluation histories (`model_id`, pinned model versions, component scores, `fact_gate`, search counts, costs, human calibration scores). **Never silently mix model tiers inside a single benchmark table.**
* [ ] **Measure Real-World Downstream Outcomes:** Track actual human **editing friction** before publication, reader comprehension/time-to-decision, real objections raised in meetings, and downstream decision outcomes.
* [ ] **Close the Loop Into Gate 2 Canaries:** Convert every real-world mistake, editorial rewrite, or unexpected stakeholder objection into a new **Canary Test Case** so the verification layer gets sharper on every future project.

### Commonly Missed in Phase 6
* [ ] **Silently changing judge models or prompts mid-run** without re-running Gate 2 Canary Calibration.
* [ ] **Forgetting to log editing friction:** How heavily a human editor rewrites an "AI-approved" draft is the single clearest real-world ground truth for voice and persuasion quality.
* [ ] **Static canary suites:** Never updating your Gate 2 canary tests with real production failures lets old blind spots creep back in on the next project.
