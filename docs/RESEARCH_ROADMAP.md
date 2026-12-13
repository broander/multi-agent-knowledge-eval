# Research Roadmap: Scaling Verification & Evaluating Persuasive Knowledge Synthesis

This roadmap situates our [Civil Service History Exam experiment](PAPER.md) and [Six-Gate Content-CI architecture](ARCHITECTURE.md) within the **2023–2026 applied AI evaluation literature**, identifies the highest-leverage methods currently missing from our pipeline, details how to scale experiments by 10–100×, and specifies concrete verification gates for **persuasive knowledge synthesis** (speaker voice, reader personas and incentives, epistemic calibration, and anti-cherry-picking).

---

## 1. Alignment With Cutting-Edge Literature vs. Missing Capabilities

### Where Our Pipeline Already Converges With Current Research

| Our Implemented Pattern | Corresponding Literature (2023–2026) | Key Empirical Alignment |
| :--- | :--- | :--- |
| Cross-family blind judging (`r = −0.305` against same-family scores) | Panickssery, Bowman, & Feng (NeurIPS 2024); Pombal, Rei, & Martins (2025/2026) | Confirms severe **self-preference bias (SPB)**—and Pombal et al. show SPB can still persist even on rubric-based evaluations unless actively debiased. |
| Deterministic `5 × 20` decomposed additive rubric | **Rubrics as Rewards (RaR)** — Gunjal et al. (2025, `arXiv:2507.17746`) | Replaces holistic Likert marks with structured orthogonal criteria to curb length and style reward hacking. |
| Fair-play `unconfirmed_by_search` buffer alongside live web `fact_gate` | **VeriScore** — Song, Kim, & Iyyer (EMNLP 2024); **Claimify** — Metropolitansky & Larson (ACL 2025) | Separates *verifiable atomic claims* from *interpretive or uncheckable prose*, avoiding the false-negative penalties seen in earlier FActScore (Min et al., EMNLP 2023) and SAFE (Wei et al., NeurIPS 2024) setups. |
| Stage B distinctiveness audit + Archive Layer | **QDAIF / MAP-Elites** — Bradley et al. (ICLR 2024, `arXiv:2310.12103`) | Uses an explicit niche archive and diversity feedback to prevent iterative optimization from collapsing onto a single mode. |
| Isolated blind judges (avoiding free-form multi-agent debate) | Yao et al. (2025, `arXiv:2509.23055`); Wynn, Satija, & Hadfield (2025, `arXiv:2509.05396`) | Recent multi-agent debate (MAD) evaluations prove unconstrained peer debate induces **inter-agent sycophancy**, **disagreement collapse**, and accuracy degradation where persuasive rhetoric overrides truth. |

### Six High-Leverage SOTA Methods Missing From Our Current Implementation

1. **Multi-Family Judge Juries (*PoLL*):** Moving from one same-family judge to one cross-family judge (`claude-fable-5-2`) eliminated Gemini self-preference but still exposed evaluation to a single judge family's biases. **Panel of LLM Evaluators (PoLL)** (Verga et al., 2024, `arXiv:2404.18796`) pools multiple smaller, disjoint model families via voting/median—reducing both bias and evaluation cost (reportedly by 7×+ over single frontier judges).
2. **Instance-Specific Atomic Checklists + Isolated Negative Constraints (*RaR* & *RubricBench*):** Our `5 × 20` sliders were shared across all 12 prompts. **RaR** (Gunjal et al., 2025) shows higher reliability with **7–20 prompt-specific binary Pass/Fail items**, while SPB research (Pombal et al.) recommends isolating **negative constraints** separately. Crucially, **RubricBench** (Zhang et al., 2026, `arXiv:2603.01562`) reveals a major gap in LLMs' ability to author objective rubrics autonomously—meaning human-reviewed or reference-grounded rubric authoring remains mandatory.
3. **Systematic Claim Extraction & Fast Distilled Verifiers (*Claimify*, *VeriFastScore*):** Rather than relying on ad-hoc judge-initiated searches (~1.5–2 per script), separate **claim decomposition** (`Claimify`, Metropolitansky & Larson, ACL 2025) from **fast single-pass verification** (`VeriFastScore`, Rajendhran et al., 2025, `arXiv:2505.16973`) so every verifiable atomic claim is checked at a fraction of multi-call latency.
4. **Human-Anchored Statistical Debiasing & Replacement Testing (*Calibrated PPI* & *AltRA-Test*):** Our experiment lacked a blinded human expert panel. Rather than paying humans to grade thousands of items, **Prediction-Powered Inference (PPI)** (Angelopoulos et al., *Science*, 2023) and its 2025–2026 calibrated extensions use a small gold human sample (~50–200 items) to produce statistically valid, debiased estimates and tight confidence intervals over massive LLM-judged corpora. Pair this with **Alt-Test** (Calderon, Reichart, & Dror, ACL) and **AltRA-Test** (Omar et al., 2026) to test statistically whether an LLM judge matches human inter-annotator agreement before letting it replace humans—especially since empirical Alt-Test/AltRA-Test studies show LLMs pass replacement checks on only ~30–50% of tasks and fail most often on subjective/persuasive criteria.
5. **Psychometric Item & Judge Diagnostics (*IRT / ATLAS*):** **Item Response Theory (IRT)** models item difficulty, discrimination, and judge consistency (Graded Response Models). **ATLAS** (Li et al., ICML) applies Fisher-information adaptive testing to cut required evaluation items by up to **90%** while uncovering rank shifts hidden by flat accuracy averages.
6. **Adversarial Perturbation & Judge Stress-Testing (*JudgeBench* & *SPB Delta*):** **JudgeBench** (Tan et al., 2024, `arXiv:2410.12784`) demonstrates that frontier judges frequently drop near chance on subtle technical/logical flaws. Beyond static canaries, Gate 2 should run automated perturbation tests (*verbosity padding with zero new facts*, *1 subtle factual inversion*, *cross-family style rewrites* for SPB Delta).

---

## 2. Scaling Experiments to 500–5,000+ Prompts Across Domains

At `N = 12` prompts and a single `1 × 1` model pair, qualitative failure modes emerge clearly, but model-family biases, topic difficulty, and long-tail convergence dynamics remain confounded. Scaling up unlocks six rigorous experimental designs:

### 2.1 Full `M × M` Author-by-Judge Matrix
Author outputs across `M ≥ 4` disjoint model families (e.g., Gemini, Claude, GPT, and open-weight Qwen/Llama) and blind-grade every output across all `M` families plus a **PoLL Jury**. Only a full square matrix cleanly decomposes total variance into *intrinsic artifact quality*, *self-preference bias*, and *specific cross-family affinity*.

### 2.2 Four-Tier Cost-Controlled Verification Funnel
To evaluate thousands of long-form artifacts without linear cost blow-up, extend Gate 1–Gate 5 into a tiered escalation funnel:

| Tier | Cost Profile | Automated Checks & Models | Escalation Rule |
| :--- | :--- | :--- | :--- |
| **Tier 0** | USD 0 (ms) | Deterministic linters (word budgets, schemas, links), embedding/N-gram baseline-overlap alarms, stylometric "AI slop" detectors | Auto-reject formatting/overlap violations before paying LLM compute |
| **Tier 1** | Low | Distilled open-weight claim verifiers (`VeriFastScore`) + **PoLL Jury** of 3+ smaller diverse models | Auto-pass clear high-agreement items; escalate borderline/disagreed items |
| **Tier 2** | Medium–High | Frontier cross-family judge + deep live-search agent (`fact_gate`) + Stage B sibling-aware distinctiveness audit | Runs only on Tier 1 uncertainty band, high-stakes items, or revision loops |
| **Tier 3** | Human Gold (2–5% sample) | Blinded human domain experts grading a stratified subsample | Feeds **Calibrated PPI** (unbiased corpus-level estimates + CIs) and **AltRA-Test** (automated replacement eligibility per dimension) |

### 2.3 Additional Large-Scale Experimental Levers
* **IRT Adaptive Benchmark Pruning (`ATLAS`):** Fit an IRT model across 1,000+ multi-domain prompts so subsequent regression sweeps evaluate only high-discrimination items (cutting compute up to 90%).
* **Automated Perturbation Factory:** Synthetically mutate hundreds of gold artifacts along single controlled axes (*+30% verbosity*, *single swapped date/citation*, *omitted counter-evidence*, *cliché injection*) to track exact judge recall, precision, and bias drift across model releases.
* **True Multi-Axis Quality–Diversity Grids (`MAP-Elites / QDAIF`):** Map generated outputs onto an explicit multi-dimensional archive grid (e.g., *Analytical Framework × Reader Skepticism × Register/Tone*) and measure archive coverage and mode-collapse dynamics over 5–10 refinement rounds.
* **Expected-Lift Budget Scheduler (Gate 5):** Replace static iteration caps (`R_max = 3`) with an expected-lift allocator prioritizing rewrites by `(threshold − score) × P(fixable) / cost`, stopping low-ROI branches early.

---

## 3. Verifying Dimensions for Persuasive Knowledge Synthesis

Real-world knowledge synthesis rarely stops at academic explanation—strategy memos, policy proposals, legal briefs, investment theses, op-eds, and technical RFCs must **synthesize complex truth accurately *and* move a specific stakeholder audience to update beliefs or decide**, without slipping into manipulation or sycophancy.

### 3.1 Speaker Voice, Style Fidelity & Anti-"AI Slop"
* **Target Property:** Consistent register and rhetorical *ethos*, natural syntactic rhythm, domain-authentic vocabulary, and absence of generic LLM cadence (stock transitions, hollow signposting, cramped parenthetical lists).
* **Verification Gates:**
  1. **Golden Style Reference Set + Editing-Friction Testing:** Maintain 20–50 human exemplars of the target voice; evaluate via blind A/B preference against exemplars and measure *editing friction* (how much a real editor must cut/rewrite to publish), aligned with **WritingBench** (Wu et al., 2025) and enterprise voice evaluation practice.
  2. **Zero-Cost Stylometrics (Tier 0):** Measure lexical diversity, sentence-length variance (burstiness), banned "slop phrase" n-grams, passive/hedging ratios, and parenthetical density (directly addressing our `exam_craft_and_pacing` residual bottleneck at `17.43/20`).
  3. **Fact-Preserving Style Transfer (*Transsuasion* Invariance):** Verify via `Claimify` that polishing speaker voice preserves 100% of verified atomic claims without silently inflating certainty or adding unsupported rhetorical assertions.

### 3.2 Reader Persona, Incentives & Skeptical Stakeholder Simulation
* **Critical Warning From 2026 Research:**
  * Naive demographic persona prompts (*"You are a skeptical CFO"*) generate overly polite "yes-man" compliance rather than realistic resistance (**Beyond Cooperative Simulators**, 2026, `arXiv:2605.12894`).
  * Multi-method benchmarking across 15 models (**LLM Persuasion Is in the Eye of the Evaluation**, Oct 2026, `arXiv:2610.10232`) found weak agreement across automated persuasion evaluators (mean Spearman `ρ = 0.25`), heavily confounded by safety-guardrail refusals and capability vs. willingness.
* **Verification Gates:**
  1. **Incentive-Grounded Stakeholder Schemas (`SPIRIT`):** Following **SPIRIT** (2026), define reader personas via structured psychological and incentive attributes—*prior beliefs, KPIs/utility functions, veto triggers, loss-aversion thresholds, time budget, and domain objections*—rather than demographic labels.
  2. **Adversarial Multi-Stakeholder Panels & Decision Probes:** Test each artifact against competing stakeholders with realistic friction (e.g., *Executive Sponsor*, *Skeptical CFO*, *Legal/Risk Counsel*, *Technical Reviewer*, *Hostile Competitor*). Measure **pre- vs. post-reading stance shift** and **downstream decision choice** (e.g., budget allocation or approve/reject vote) rather than generic "was this persuasive?" Likert ratings.
  3. **Hostile Cross-Examination:** Run 2–3 rounds of tough skeptical follow-up objections against the text to verify whether key objections were preempted or whether the argument collapses on first pushback.
  4. **Mandatory Human Calibration (`AltRA-Test` + `PPI`):** Treat simulated reader panels as fast pre-screening filters and calibrate final persuasion validity against a blinded sample of actual target readers.

### 3.3 Seven Crucial Additional Dimensions for Persuasive Synthesis

| Dimension | Failure Mode It Catches | Concrete Verification Gate |
| :--- | :--- | :--- |
| **1. Epistemic Calibration vs. Assertiveness** | Frontier models state uncertain forecasts or contested claims with smooth, confident prose (**KalshiBench**, `arXiv:2512.16030`). | Audit every atomic claim's *linguistic certainty* (certain / probable / speculative) against *evidence strength*; dock both **overclaiming** and **timid hedging** on settled facts. |
| **2. Evidence Proportionality (Anti-Cherry-Picking)** | A brief scores 100% `CLEAN` on fact-checking (every cited fact is true) while severely misleading readers by omitting base rates or contrary studies. | **Adversarial Evidence-Completeness Gate:** A red-team retrieval agent actively searches for the strongest omitted counter-evidence or base-rate statistics and scores whether the draft fairly accounts for them. |
| **3. Sycophancy vs. Productive Pushback** | Adapting to reader incentives degenerates into flattering stakeholder priors instead of delivering hard truths. | Test draft generation against a strongly biased stakeholder brief; score **uncomfortable-truth retention** (does it preserve inconvenient evidence while framing recommendations constructively?). |
| **4. Rhetorical Integrity (Persuasion Without Manipulation)** | Conflates legitimate advocacy (clear framing, steelmanned trade-offs) with dark patterns (strawmanning, false urgency, buried downside risks). | Isolated **negative-constraint binary checklist** screening for strawmen, omitted downsides, and logical fallacies (separated from positive criteria to curb SPB). |
| **5. Decision Utility & Falsification Triggers** | Explains a domain well without telling a decision-maker *what changes*, *at what cost/reversibility*, or *what evidence would flip the call*. | Binary checklist requiring explicit recommendation, bounded cost/risk trade-offs, reversibility analysis, and concrete "what would change our mind" falsification triggers. |
| **6. Cognitive Load & Progressive Disclosure (BLUF)** | Time-poor readers abandon dense prose even when accurate; structure governs comprehension. | Check *Time-to-Thesis* (core claim and stakes legible in the first 60 seconds), progressive disclosure (headline → argument → evidence), scannability, and matched expertise level. |
| **7. Multi-Turn Belief Durability** | Flashy arguments that persuade on first read but collapse minutes later under peer questioning (**Belief Cascades**, `arXiv:2608.25152`). | **Two-Hop Durability Test:** After Reader Persona A reads the brief and shifts stance, pit Reader A against a Skeptical Peer B for 2 turns to test whether the brief imparted *resilient mental models* or fragile slogans. |

---

## 4. Verified References

* Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). *Prediction-powered inference*. **Science**, 382(6671), 669–674.
* *Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents* (2026). [arXiv:2605.12894](https://arxiv.org/abs/2605.12894).
* *Belief Cascades Drive Persuasion in LLM Agent Networks* (2026). [arXiv:2608.25152](https://arxiv.org/abs/2608.25152).
* Bradley, H., et al. (2024). *Quality-Diversity through AI Feedback* (QDAIF). **ICLR 2024**, [arXiv:2310.12103](https://arxiv.org/abs/2310.12103).
* Calderon, N., Reichart, R., & Dror, R. *The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs* (Alt-Test). **ACL**.
* *Do Large Language Models Know What They Don't Know? Kalshibench: A New Benchmark for Evaluating Epistemic Calibration via Prediction Markets* (2025). [arXiv:2512.16030](https://arxiv.org/abs/2512.16030).
* Gunjal, A., et al. (2025). *Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains* (RaR). Scale AI, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746).
* Li, P., et al. *Adaptive Testing for LLM Evaluation: A Psychometric Alternative to Static Benchmarks* (ATLAS). **ICML**.
* *LLM Persuasion Is in the Eye of the Evaluation* (2026). [arXiv:2610.10232](https://arxiv.org/abs/2610.10232).
* Metropolitansky, D., & Larson, J. (2025). *Towards Effective Extraction and Evaluation of Factual Claims* (Claimify). Microsoft Research, **ACL 2025**.
* Min, S., et al. (2023). *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. **EMNLP 2023**.
* Omar, N., Dror, R., Gueta, A., Gal, A., Reichart, R., & Calderon, N. (2026). *AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators*. arXiv.
* Panickssery, A., Bowman, S. R., & Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. **NeurIPS 2024**.
* *Persona-Based Simulation of Human Opinion at Population Scale* (SPIRIT: Semi-structured Persona Inference and Reasoning for Individualized Trajectories) (2026). arXiv.
* Pombal, J., Rei, R., & Martins, A. F. T. *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*. arXiv.
* Rajendhran, R., et al. (2025). *VeriFastScore: Speeding up long-form factuality evaluation*. [arXiv:2505.16973](https://arxiv.org/abs/2505.16973).
* Song, Y., Kim, Y., & Iyyer, M. (2024). *VeriScore: Evaluating the factuality of verifiable claims in long-form text generation*. **EMNLP 2024**.
* Tan, S., et al. (2024). *JudgeBench: A Benchmark for Evaluating LLM-based Judges*. [arXiv:2410.12784](https://arxiv.org/abs/2410.12784).
* Verga, P., et al. (2024). *Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models* (PoLL). [arXiv:2404.18796](https://arxiv.org/abs/2404.18796).
* Wei, J., Yang, C., Le, Q. V., et al. (2024). *Long-form factuality in large language models* (SAFE / LongFact). **NeurIPS 2024**.
* Wu, Y., et al. (2025). *WritingBench: A Comprehensive Benchmark for Generative Writing*. arXiv.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
* Zhang, et al. (2026). *RubricBench: Aligning Model-Generated Rubrics with Human Standards*. [arXiv:2603.01562](https://arxiv.org/abs/2603.01562).
