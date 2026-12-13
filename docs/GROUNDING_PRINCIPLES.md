# Grounding Principles: Six Empirical Tensions for AI Synthesis, Persuasion & Verification Pipelines

This document preserves the core cross-disciplinary synthesis that emerged when we reconciled **our own empirical benchmark** ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)) with **production AI engineering**, **large-corpus synthesis architectures**, **human persuasion RCTs**, and **synthetic persona critiques**.

It serves two permanent purposes:
1. **Grounding anchor** for rewriting our conclusion documents (`EXECUTIVE_SUMMARY.md`, `PAPER.md`, `RESEARCH_ROADMAP.md`, and `PLAYBOOK_CHECKLIST.md`) so they reflect real trade-offs rather than cherry-picked paper buzzwords.
2. **Verification invariant set** for auditing *any* future AI knowledge-synthesis or persuasive-generation pipeline before shipping it.

---

## The Six Core Empirical Tensions

### 1. Criteria Drift vs. Upfront Rubrics (*You Cannot Design Real Evals in a Vacuum*)
* **The naive trap:** Writing a 15-dimension scorecard or exhaustive checklist before generating and reading real system outputs.
* **The empirical reality:** Shankar et al. (ACM UIST 2024) documented **criteria drift**—human evaluators literally discover and refine what their criteria *should* be by grading concrete model outputs. Similarly, Husain & Shankar (*Evals for AI Engineers*) show that generic upfront metrics ("coherence, fluency, helpfulness") create the *"Good Score, Frustrated User"* paradox by masking application-specific failures.
* **Pipeline invariant:** Build the **simplest working pipeline first**, inspect 20–50 raw traces manually (**open coding**), cluster the failures that *actually occurred* into a localized taxonomy (**axial coding**), and build targeted assertions/judges *for those observed failure modes*. Treat evaluation criteria as living artifacts that co-evolve with observed outputs.

### 2. Corpus Geometry & Context Rot (*Search Is Compression, Not Exhaustion*)
* **The naive trap:** Treating "build a complete verified Evidence Ledger before writing" as a universal rule—or dumping giant raw document sets into one mega-context window.
* **The empirical reality:**
  * Anthropic's engineering postmortem (*How we built our multi-agent research system*, June 13, 2025) frames large-corpus research as **compression**: parallel sub-agents distill vast search spaces down to concise, high-signal notes—at roughly **15× standard chat token cost**, justified only on breadth-first/deep-dive work, and vulnerable to **SEO content-farm bias** without explicit source-quality rules.
  * Long-horizon research loops suffer from **Context Rot** (context poisoning, distraction loops, context clash, self-conditioning, and citation-source disconnect during recursive summarization).
  * Stanford's **STORM** (Shao et al., NAACL 2024) and **Co-STORM** (Jiang et al., EMNLP 2024) show that over large open corpora, **perspective-driven outline curation + targeted question-driven retrieval** (ideally with early human steering to prune dead ends) outperforms brute-force ingestion.
* **Pipeline invariant:** Match grounding architecture to **corpus geometry** instead of dogma:
  1. *Small bounded source set (<200k tokens, a few active files):* Direct **Long Context** (skip retrieval complexity).
  2. *Private, dynamic, or massive external data:* **Question-driven retrieval / hybrid search + isolated sub-agent compression**, with source-quality filters, structured state separation, and hard recursion/token caps.
  3. *Static massive archives needing global themes:* **GraphRAG** (accepting high upfront indexing cost and loss of outlier detail).
  4. *Broad public knowledge well-represented in frontier models (like our history testbed):* **Parametric-first drafting + targeted post-hoc oracle verification** on high-risk specifics (dates, niche names, spatial/map facts, exact citations).

### 3. Goodhart’s Law on Writing Rubrics (*Automated Optimization Destroys Voice*)
* **The naive trap:** Converting writing craft, voice, and persuasion into a multi-point LLM scorecard and iteratively optimizing drafts until scores hit 95+.
* **The empirical reality:** Heavy optimization against prose rubrics triggers **reward hacking**: padded verbosity, rigid paragraph templates (*topic sentence → elaboration → micro-conclusion*), sterile "AI-speak" clichés, and cramped over-stuffing. Our own testbed measured this directly: `exam_craft_and_pacing` was our lowest final component (`17.43/20`) specifically because rewriting to satisfy coverage checks triggered an over-stuffing reflex.
* **Pipeline invariant:** Use automated gates strictly as **floors against hard defects** (factual errors, broken citations, missing required clauses, baseline cloning, banned slop)—**never as optimization targets for style, voice, or persuasion**. Evaluate voice and publishability via minimalist human review and real **editing friction** (how heavily a human editor must cut or rewrite a draft before shipping it).

### 4. The Persuasion–Accuracy Trade-Off (*Evidence Beats Microtargeting—and Persuasion Pressure Erodes Truth*)
* **The naive trap:** Assuming demographic microtargeting is the main lever of persuasion, or letting a single persuasive rewrite loop freely adjust facts and rhetoric together.
* **The empirical reality:**
  * In a massive randomized human study (~77,000 participants across 707 issues and 19 LLMs), **Hackenburg et al.** (*Science*, Dec 2025; `arXiv:2507.13919`) found that **post-training (+51%) and specialized prompting (+27%)**—operating primarily via rapid deployment of concrete information and arguments—far outweighed model scale or user-data personalization. Crucially, **methods that increased persuasiveness systematically decreased factual accuracy.**
  * **Salvi et al.** (*Nature Human Behaviour*, 2025; N = 900) demonstrated that GPT-4 with sociodemographic personalization outperformed human debaters in multi-round debates (+81.2% relative odds), while subsequent caution noted tighter power when isolating personalization vs. unpersonalized AI directly.
* **Pipeline invariant:** **Structurally decouple factual grounding from persuasive framing.** Verify atomic factual claims and counter-evidence proportionality independently of persuasive polish, and forbid voice/persuasion passes from introducing unverified claims or inflating epistemic certainty (**KalshiBench**, `arXiv:2512.16030`).

### 5. The Synthetic Persona Fallacy (*LLM Personas Are Brainstormers, Not Evaluators*)
* **The naive trap:** Using a simulated panel of LLM reader personas ("skeptical CFO," "voter from Ohio") as an automated pass/fail gate to certify whether a document will persuade real humans.
* **The empirical reality:**
  * Empirical validations of "silicon sampling" against human survey and conjoint ground truth show **preference heterogeneity collapse** (compressing real variance, status-quo bias, and tail objections into stereotypical averages) and near-zero alignment on demographic-only prompts.
  * **ELEPHANT** (Cheng et al.) documents **social sycophancy**—LLMs preserving user "face" and validating *both* opposing sides of a dispute depending on minor framing cues.
  * Cross-method benchmarking across 15 LLMs (*LLM Persuasion Is in the Eye of the Evaluation*, `arXiv:2610.10232`) found weak agreement across automated persuasion metrics (mean Spearman `ρ = 0.25`), confounded by refusal guardrails; and **Alt-Test / AltRA-Test** (Calderon et al.; Omar et al., 2026) show LLM judges fail human-replacement checks most frequently on subjective/persuasive tasks.
* **Pipeline invariant:** Use skeptical LLM personas strictly as **cheap red-team brainstorming tools** to surface missed objections and blind spots—**never as a ground-truth pass/fail oracle for persuasion.** Real persuasion requires real target-human validation (small blinded human panels, editing-friction logs, or downstream A/B decisions), optionally scaled via **Calibrated PPI** (Angelopoulos et al., *Science*, 2023).

### 6. Minimal Composable Workflows Over Agent Sprawl (*Complexity Multiplies Failure*)
* **The naive trap:** Adding specialized agents for every subtask (planner, researcher, writer, multi-agent debaters, persona jury, style polisher) and trusting a single lucky run.
* **The empirical reality:**
  * **Anthropic** (*Building Effective Agents*, Dec 2024; *Demystifying Evals for AI Agents*, Jan 2026) emphasizes starting with simple deterministic workflows, only adding multi-agent concurrency when sub-tasks are cleanly independent, grading **actual end-state artifacts/outcomes** rather than agent self-reports, separating **Capability Evals** from **Regression Evals**, and measuring multi-trial stochasticity (`pass@k` vs. `pass^k`).
  * Unconstrained **Multi-Agent Debate (MAD)** actively degrades factual accuracy through inter-agent sycophancy, premature disagreement collapse (Yao et al., `arXiv:2509.23055`), and stronger models yielding to persuasive weaker peers (Wynn, Satija, & Hadfield, `arXiv:2509.05396`).
* **Pipeline invariant:** Keep execution topologies minimal and deterministic; isolate cross-family judges (canary-calibrated via positive + negative controls before mass rewrites); pair blind standalone verification (**Stage A**) with read-only sibling-aware diversity auditing (**Stage B**) only when producing multiple variants; and enforce hard rewrite/spend stop-loss caps (`R_max`, `B_max`) with clean archiving of non-viable branches.

---

## Distilled Five-Stage Empirical Process (Grounded Synthesis)

1. **Scope & Route by Corpus Geometry:** Lock the target human decision, hard constraints, and stop-loss budget (`R_max`, `B_max`). Pick *one* grounding mode matched to your data (Long Context vs. Question-Driven Search/Compression vs. GraphRAG vs. Parametric-First + Post-Hoc Verification).
2. **Pilot & Code Real Failures First:** Generate 15–30 real pilot outputs, read them manually (**open coding**), cluster actual failures (**axial coding**), and only then design targeted checks for failures that actually happen.
3. **Deploy Narrow Automated Floor Gates (Never Prose-Optimizing Scorecards):**
   * Zero-cost deterministic linters (format, length, links, overlap alarms, slop filters).
   * Canary-calibrated, cross-question sharded, cross-family verification gate (`fact_gate` + fair-play `unconfirmed` buffer) decoupled from persuasion framing.
   * Read-only sibling-aware diversity/consistency gate (for multi-variant corpora) + bounded routing/clean archiving.
4. **Separate Red-Teaming From Human Judgment:** Use skeptical AI personas only to brainstorm counter-evidence and missed objections; judge actual **voice, naturalness, and persuasive impact** with real humans via editing friction and real decision feedback.
5. **Maintain CI Regression & Reliability Loops:** Separate capability evals from ~100% regression evals, track `pass^k` stability, pin model IDs, and convert every real editorial cut or meeting objection into a permanent canary test case.

---

## Verified References

* Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). *Prediction-powered inference*. **Science**, 382(6671), 669–674.
* Anthropic Engineering (Dec 2024). *Building Effective Agents*.
* Anthropic Engineering (June 13, 2025). *How we built our multi-agent research system*.
* Anthropic Engineering (Jan 2026). *Demystifying Evals for AI Agents*.
* Calderon, N., Reichart, R., & Dror, R. *The Alternative Annotator Test for LLM-as-a-Judge* (Alt-Test). **ACL**.
* Cheng, M., et al. *ELEPHANT: Measuring and Understanding Social Sycophancy in LLMs*. arXiv.
* *Do Large Language Models Know What They Don't Know? Kalshibench* (2025). [arXiv:2512.16030](https://arxiv.org/abs/2512.16030).
* Hackenburg, K., Tappin, B. M., Hewitt, L., Saunders, E., Black, S., Lin, H., Fist, C., Margetts, H., Rand, D. G., & Summerfield, C. (2025). *The levers of political persuasion with conversational AI*. **Science**, 390(6777) (Dec 4, 2025); [arXiv:2507.13919](https://arxiv.org/abs/2507.13919).
* Husain, H., & Shankar, S. *Evals for AI Engineers* (O'Reilly) / Data-First Error Analysis (Open & Axial Coding).
* Jiang, Y., et al. (2024). *Into the Unknown Unknowns: Engaged Human Learning through Participation in Language Model Agent Conversations* (Co-STORM). **EMNLP 2024**.
* *LLM Persuasion Is in the Eye of the Evaluation* (2026). [arXiv:2610.10232](https://arxiv.org/abs/2610.10232).
* Omar, N., Dror, R., Gueta, A., Gal, A., Reichart, R., & Calderon, N. (2026). *AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators*. arXiv.
* Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). *On the conversational persuasiveness of GPT-4*. **Nature Human Behaviour**, 9(8), 1645–1653.
* Shankar, S., Zamfirescu-Pereira, J. D., Hartmann, B., Parameswaran, A. G., & Arawjo, I. (2024). *Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences*. **ACM UIST 2024**.
* Shao, Y., et al. (2024). *Assisting in Writing Wikipedia-like Articles From Scratch* (STORM). **NAACL 2024**.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
