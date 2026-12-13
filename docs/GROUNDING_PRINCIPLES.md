# Grounding Principles: Six Empirical Tensions for AI Synthesis, Persuasion & Verification Pipelines

This document records six cross-disciplinary tensions synthesizing **our own benchmark** ([CROSS_MODEL_BENCHMARK.md](CROSS_MODEL_BENCHMARK.md)) with **production AI engineering**, **large-corpus synthesis systems**, **human persuasion RCTs**, and **synthetic-persona critiques**. It serves as a permanent design-invariant anchor across all companion docs (`README.md`, `EXECUTIVE_SUMMARY.md`, `PAPER.md`, `ARCHITECTURE.md`, `PLAYBOOK_CHECKLIST.md`, and `RESEARCH_ROADMAP.md`) and future pipelines.

---

## The Six Core Empirical Tensions

### 1. Criteria Drift vs. Upfront Rubrics (*You Cannot Design Real Evals in a Vacuum*)
* **The trap:** Writing a 15-dimension scorecard before generating and reading real system outputs.
* **The evidence:** Shankar et al. (ACM UIST 2024) documented **criteria drift**—human evaluators discover and refine their real criteria while grading concrete outputs. Husain & Shankar (*Evals for AI Engineers*) similarly show generic upfront metrics ("coherence, fluency, helpfulness") mask application-specific failures (*"Good Score, Frustrated User"*).
* **Design invariant:** Build the simplest working workflow first, manually inspect **15–30 raw pilot outputs** (**open coding**; expand to 30–100 in high-volume production), cluster real failures into a localized taxonomy (**axial coding**), and build targeted checks *for those observed failures*. Treat criteria as living artifacts.

### 2. Corpus Geometry & Context Rot (*Search Is Compression, Not Exhaustion*)
* **The trap:** Requiring a complete upfront Evidence Ledger on every project—or stuffing giant raw document sets into one context window.
* **The evidence:**
  * Anthropic Engineering (June 13, 2025) frames multi-agent research as **compression**: parallel sub-agents distill wide search spaces into concise notes—at roughly **15× standard chat token cost**, justified only on breadth-first/deep-dive tasks, and prone to **SEO content-farm bias** without source-quality rules.
  * Long-horizon agent loops also degrade as working context fills—a family of failure modes commonly grouped under context clutter/poisoning, distraction loops, contradictory context clash, and citation-source disconnects during recursive summarization.
  * **STORM** (Shao et al., NAACL 2024) and **Co-STORM** (Jiang et al., EMNLP 2024) show that over large open corpora, **perspective-driven outline curation + targeted question-driven retrieval** (with optional human steering to prune dead ends) outperforms brute-force ingestion.
* **Design invariant:** Route grounding by **corpus geometry**:
  1. *Small bounded source set (<200k tokens, a few active files):* Direct **Long Context**.
  2. *Private, dynamic, or massive external data:* **Question-driven / hybrid search + isolated sub-agent compression**, with source-quality filters, structured state separation, and hard recursion/token caps.
  3. *Static massive archives needing global cross-document themes:* **GraphRAG** (high upfront indexing cost; smooths over outlier detail).
  4. *Broad public knowledge well-represented in frontier models (this repo's path):* **Parametric-first drafting + targeted post-hoc oracle verification** on high-risk specifics (dates, niche names, spatial/map facts, exact citations).

### 3. Goodhart’s Law on Writing Rubrics (*Automated Optimization Erodes Voice*)
* **The trap:** Turning writing craft, voice, and persuasion into a multi-point LLM scorecard and looping rewrites until scores clear a high threshold.
* **The evidence:** Optimizing prose against automated rubrics triggers reward hacking—padded length, rigid paragraph templates, sterile clichés, and cramped density. Our own experiment illustrates the caution: we *did* run up to four rewrite rounds against a `5 × 20` rubric containing `exam_craft_and_pacing`, and craft finished lowest of all five components (`17.43/20` overall: `17.50` on unedited pass-1 scripts vs. `17.38` on rewritten scripts), with 10 of 35 passing scripts sitting right on the `90` boundary.
* **Design invariant:** Use automated gates strictly as **floors against hard defects** (verified factual errors, broken citations, missing required clauses, baseline cloning, banned slop)—**report prose craft diagnostically rather than optimizing drafts against it**. Judge voice and publishability with humans via real **editing friction**.

### 4. The Persuasion–Accuracy Trade-Off (*Evidence Beats Microtargeting—and Persuasion Pressure Erodes Truth*)
* **The trap:** Assuming demographic microtargeting is the main lever of persuasion, or letting a single rewrite loop tune facts and rhetoric simultaneously.
* **The evidence:**
  * In large-scale human experiments (~77,000 participants, 707 political issues, 19 LLMs), **Hackenburg et al.** (*Science*, Dec 4, 2025; `arXiv:2507.13919`) found **post-training (up to 51%)** and **prompting strategies (up to 27%)**—driven primarily by deploying dense concrete information and arguments—far outweighed model scale or user-data personalization. Critically, **methods that increased persuasiveness systematically decreased factual accuracy.**
  * In multi-round interactive debates (N = 900), **Salvi et al.** (*Nature Human Behaviour*, 2025) found GPT-4 with sociodemographic personalization achieved an 81.2% relative odds increase over human debaters, though directly isolating personalized vs. unpersonalized AI had tighter statistical power.
* **Design invariant:** **Structurally decouple factual grounding from persuasive framing.** Verify atomic factual claims and counter-evidence proportionality independently, and forbid voice/persuasion passes from adding unverified claims or inflating epistemic certainty (**KalshiBench**, preprint `arXiv:2512.16030`).

### 5. Limits of Synthetic Reader Personas (*Brainstormers, Not Evaluators*)
* **The trap:** Using simulated LLM stakeholder personas ("skeptical CFO") as an automated pass/fail gate for real-world human persuasiveness.
* **The evidence:**
  * Empirical studies of LLM user/opinion simulation show **social sycophancy**—**ELEPHANT** (Cheng et al., ICLR 2026, `arXiv:2505.13995`) documents models preserving user "face" and validating opposing sides of a dispute depending on framing—and unrealistic agreeableness in task-agent simulators (**Beyond Cooperative Simulators**, preprint `arXiv:2605.12894`, which proposes Persona Policies to improve simulator realism). While richer inferred personas improve survey alignment over demographic-only prompts (**SPIRIT**, preprint `arXiv:2603.27056`), synthetic panels remain unvalidated as pass/fail persuasion oracles.
  * Cross-method persuasion benchmarking (**LLM Persuasion Is in the Eye of the Evaluation**, preprint `arXiv:2610.10232`) found weak cross-evaluator agreement confounded by refusal guardrails; **Alt-Test** (Calderon et al., ACL 2025) and **AltRA-Test** (Omar et al., preprint `arXiv:2611.26073`) show LLM judges frequently fail human-replacement thresholds on subjective tasks.
* **Design invariant:** Use skeptical LLM personas strictly as **cheap red-team brainstormers** to surface missed objections—**never as a ground-truth pass/fail persuasion oracle.** Validate real persuasion on target humans (editing friction, blind human panels, or downstream A/B decisions), optionally scaled via **Prediction-Powered Inference (PPI)** (Angelopoulos et al., *Science*, 2023).

### 6. Minimal Composable Workflows Over Agent Sprawl (*Complexity Multiplies Failure*)
* **The trap:** Spawning specialized agents for every subtask, running unconstrained peer debate, and trusting a single trial.
* **The evidence:**
  * **Anthropic Engineering** (*Building Effective Agents*, Dec 2024; *Demystifying Evals for AI Agents*, Jan 2026) recommends simple deterministic workflows first, multi-agent concurrency only for cleanly independent subtasks, grading **actual end-state artifacts/outcomes** rather than agent self-reports, separating **Capability Evals** from **Regression Evals**, and measuring multi-trial stability (`pass@k` vs. `pass^k`).
  * Unconstrained **Multi-Agent Debate (MAD)** degrades accuracy via inter-agent sycophancy and disagreement collapse (Yao et al., preprint `arXiv:2509.23055`) and stronger models yielding to persuasive weaker peers (Wynn, Satija, & Hadfield, preprint `arXiv:2509.05396`).
* **Design invariant:** Keep execution topologies minimal; isolate cross-family judges (canary-calibrated with positive + negative controls before mass rewrites); pair blind standalone verification (**Stage A**) with read-only sibling-aware diversity auditing (**Stage B**) *only* for multi-variant corpora; and enforce explicit rewrite/spend stop-loss caps (`R_max`, `B_max`) with clean archiving.

*(For the concrete 5-stage operational workflow built on these invariants, see [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md).)*

---

## References

*(Published peer-reviewed venues and engineering posts are noted explicitly; unreviewed arXiv preprints are labeled `preprint`.)*

* Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). *Prediction-powered inference*. **Science**, 382(6671), 669–674.
* Anthropic Engineering (Dec 2024). *Building Effective Agents*.
* Anthropic Engineering (June 13, 2025). *How we built our multi-agent research system*.
* Anthropic Engineering (Jan 2026). *Demystifying Evals for AI Agents*.
* *Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents* (2026). Preprint, [arXiv:2605.12894](https://arxiv.org/abs/2605.12894).
* Calderon, N., Reichart, R., & Dror, R. (2025). *The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs* (Alt-Test). **ACL 2025**.
* Cheng, M., et al. (2026). *ELEPHANT: Measuring and Understanding Social Sycophancy in LLMs*. **ICLR 2026**, [arXiv:2505.13995](https://arxiv.org/abs/2505.13995).
* *Do Large Language Models Know What They Don't Know? Kalshibench: A New Benchmark for Evaluating Epistemic Calibration via Prediction Markets* (2025). Preprint, [arXiv:2512.16030](https://arxiv.org/abs/2512.16030).
* Hackenburg, K., Tappin, B. M., Hewitt, L., Saunders, E., Black, S., Lin, H., Fist, C., Margetts, H., Rand, D. G., & Summerfield, C. (2025). *The levers of political persuasion with conversational AI*. **Science**, 390(6777) (Dec 4, 2025); [arXiv:2507.13919](https://arxiv.org/abs/2507.13919).
* Shankar, S., & Husain, H. (2026). *Evals for AI Engineers* (O'Reilly) / Data-First Error Analysis (Open & Axial Coding).
* Jiang, Y., et al. (2024). *Into the Unknown Unknowns: Engaged Human Learning through Participation in Language Model Agent Conversations* (Co-STORM). **EMNLP 2024**.
* Li, & Conrad (2026). *Persona-Based Simulation of Human Opinion at Population Scale* (SPIRIT). Preprint, [arXiv:2603.27056](https://arxiv.org/abs/2603.27056).
* *LLM Persuasion Is in the Eye of the Evaluation* (2026). Preprint, [arXiv:2610.10232](https://arxiv.org/abs/2610.10232).
* Omar, N., Dror, R., Gueta, A., Gal, A., Reichart, R., & Calderon, N. (2026). *AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators*. Preprint, [arXiv:2611.26073](https://arxiv.org/abs/2611.26073).
* Pombal, J., Rei, R., & Martins, A. F. T. (2026). *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*. Preprint, [arXiv:2604.06996](https://arxiv.org/abs/2604.06996).
* Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). *On the conversational persuasiveness of GPT-4*. **Nature Human Behaviour**, 9(8), 1645–1653.
* Shankar, S., Zamfirescu-Pereira, J. D., Hartmann, B., Parameswaran, A. G., & Arawjo, I. (2024). *Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences*. **ACM UIST 2024**.
* Shao, Y., et al. (2024). *Assisting in Writing Wikipedia-like Articles From Scratch* (STORM). **NAACL 2024**.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. Preprint, [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. Preprint, [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
