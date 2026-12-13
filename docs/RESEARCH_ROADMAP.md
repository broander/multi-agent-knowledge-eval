# Research Roadmap: Production Trade-Offs, Prioritized Scaling & Grounded Persuasive Synthesis

This roadmap connects our [History Exam report](PAPER.md), [Six-Gate Content-CI architecture](ARCHITECTURE.md), and [5-Stage Playbook](PLAYBOOK_CHECKLIST.md) to [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md). Operational filter: *would a real team run each step on both a public-knowledge corpus and a private-data or persuasive brief without boiling the ocean?*

> **Epistemic Hygiene:** **(a) Measured Here** ([results.json](../benchmark/results.json), [results_v2_calibrated.json](../benchmark/results_v2_calibrated.json)); **(b) External Research** (`preprint` if unreviewed); **(c) Unvalidated Extensions**.

---

## 1. Measured Alignment & Grounding Delta

### 1.1 Alignment With External Research

| Pattern Measured Here | External Literature | Scope & Caveat |
| :--- | :--- | :--- |
| Blind cross-family judging correlated negatively (`r = −0.305`, 95% CI `[−0.542, −0.023]`, `ρ = −0.338`) | Panickssery, Bowman, & Feng (NeurIPS 2024); Pombal, Rei, & Martins (preprint, 2026, `arXiv:2604.06996`) | Driven largely by Phase 4 shift (within-cohort `r`: `−0.323`, `+0.146`, `−0.101`). Pombal et al. find SPB heightens on negative rubrics (separate-pass isolation is a candidate test). |
| Live `fact_gate` + `unconfirmed_by_search`: **26 `CLEAN` / 9 `MINOR_NUANCE` / 0 `SUBSTANTIVE_ERROR`** on final 35 (`1.42` canary → `4.25` R4 searches/pass; `2.04` V2 mean) | **VeriScore** (Findings EMNLP 2024); **Claimify** (ACL 2025); building on **FActScore** (EMNLP 2023) & **SAFE** (NeurIPS 2024) | **Judge-reported, no human audit.** Avoided false alarms on niche accounting claims, yet judge-initiated search missed `q3-c`'s map inversion (Stage A false negative). |
| Stage B sibling audit + Archive Layer (`5` retired in V2/Stage B; plus `6` post-V1 & `2` negative canaries = `13` total) | None identified *(custom sibling audit)* | Flagged and retired convergent probes (`q9-c`), forced upgrades (`q5-c`, `q7-b`), caught `q3-c`'s map inversion; **no control arm**; ran on authoring family `gemini-4-neon` (xhigh), while blind Stage A ran on `claude-fable-5-2`. |
| Isolated blind judges (zero peer debate) | Yao et al. (preprint, 2025, `arXiv:2509.23055`); Wynn, Satija, & Hadfield (preprint, 2025, `arXiv:2509.05396`) | **Untested here** (no debate control arm); externally motivated by debate sycophancy and disagreement collapse. |

### 1.2 Repo Delta Against the Six Grounding Tensions

The table below maps [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md) to what this repo tested and left open:

| Tension | Tested / Observed Here | Open Gap |
| :--- | :--- | :--- |
| **1. Criteria Drift** | Act I critique reading (open/axial coding; Shankar et al., ACM UIST 2024; Shankar & Husain, 2026) caught scale collision and sibling contrast. | Shared `5 × 20` rubric across 12 prompts rather than task-specific floors. |
| **2. Corpus Geometry & Context Clutter** | Exercised *only* parametric drafting + post-hoc web search on public history. | Private/dynamic retrieval compression, SEO filters, context dilution untested. |
| **3. Goodhart's Law on Writing** | Revised against a craft-bearing `5 × 20` rubric; craft finished lowest (`17.43/20`: `17.50` unedited vs. `17.38` rewritten). | No human editing-friction measurement was run; craft was gated rather than diagnostic. |
| **4. Persuasion–Accuracy Trade-Off** | Not exercised (academic exposition only). | No persuasive brief or counter-evidence proportionality audit was run (§3). |
| **5. Synthetic Personas** | Not exercised. | No skeptical stakeholder red-teaming or target-reader validation was run (§3). |
| **6. Minimal Flows & `pass^k`** | Minimal 2-stage flow; **`15/40` candidates (`37.5%`) / `15/42` total (`35.7%`) cleared pre-fix; of 35 certified, 15 cleared Pass 1** (14 zero-rewrite + `q11-a` polish). | **Zero frozen `pass^k` sweeps** (`10/35` at `90`); Priority 1 below. |

*(Retry detail: 20 of the 35 certified scripts required 1–5 retries across four main rounds plus a 4-script Round-2b split and post-Stage-B rechecks; 24 V2 judge calls [~USD 6] ran on scripts later archived.)*

---

## 2. Prioritized, Costed Scaling Roadmap *(Unvalidated Extensions)*

At `N = 12` (`1 × 1` pair, USD 30.93 blind-judging spend), judge variance, human alignment, and family affinity remain confounded. Scaling proceeds in four cost-gated priorities.

### 2.1 Prioritized Execution Sequence

| Priority | Experiment & Scope | Est. Cost* | Success / Kill Criterion |
| :--- | :--- | :--- | :--- |
| **1 (Immediate)** | **Frozen `pass^k`:** Re-judge 35 frozen essays `k = 3–5` V2 trials (105–175 passes) for `90`-border flips (`10/35` at `90`). | **~USD 26–44** | If `pass^3` flips >15% active or >30% `90`-border scripts, widen margin or require jury voting. |
| **2 (Next)** | **Human Gold (`n = 50`):** **≥3 historians** (Calderon, Reichart, & Dror, ACL 2025 min.) grade 50 blinded essays (35 active + 13 archived + 2 controls) for **Alt-Test** *(AltRA-Test [Omar et al., preprint, `arXiv:2611.26073`] only if raters cannot all grade the same 50; PPI deferred to Priority 4 / Tier 3 where a large judge-only pool exists)*. | **USD 1,500–5,500** *(3 raters × 50 × 10–20 min ≈ 25–50 hrs @ USD 50–100/hr + ~USD 250–500 calibration overhead)* | Automate *only* axes passing replacement thresholds; keep human sign-off on failing axes (likely craft). |
| **3 (Cost/Bias)** | **3-Family PoLL + Verifier:** Benchmark cheaper non-frontier **PoLL** jury models (Verga et al., preprint, `arXiv:2404.18796`) + **Claimify** / **VeriFastScore** (Rajendhran et al., Findings EMNLP 2025, `arXiv:2505.16973`) on Priority 2 gold set + `30+` engineer-seeded defect essays (~4–6 hrs authoring). | **~USD 25–45** *(≥240 non-frontier jury calls @ ~USD 0.05–0.10/call + single-judge baseline on seeded set; excludes GPU hosting/search API)* | Promote to Tier 1 *only* if jury matches single-judge human agreement at ≥3× lower cost with **`0` false passes on `30+` seeded defects** *(Rule of Three bounds false-pass rate ≤10% at 95% confidence)*. |
| **4 (Multi-Domain)** | **Stratified `M × M` + PPI:** Across 500–5,000+ prompts, run `M ≥ 4` on a **100–300 prompt subsample** (full `4 × 4 × 5,000 = 80,000` passes ≈ USD 20,000 breaks budget) and compute **PPI** CIs (Angelopoulos et al., *Science*, 2023) using Tier 3 human gold labels. | **~USD 400–1,200** | Separate quality, SPB, and family affinity; drop judges exceeding SPB bounds. |

*\*Priority 1 & 4 judge estimates assume ~USD 0.25/pass frontier price (late recert passes ran USD 0.33–0.41); excludes `M ≥ 4` authoring cost, non-Priority-2 human time, VeriFastScore GPU hosting, and search API fees.*

### 2.2 Four-Tier Funnel for Scaling Verification

Because V2 blind judging (`claude-fable-5-2`) averaged **USD 0.245/pass** across 100 evals—rising from **`1.42` searches/pass** in the canary phase to **`4.25` searches/pass** in Round 4—large corpora can layer a **4-Tier Funnel** conditionally ahead of frontier search oracles (defaulting to minimal Tier 0 + Tier 2 until Priorities 2–3 justify Tiers 1 & 3):

| Tier | Cost | Checks & Models | Escalation Rule |
| :--- | :--- | :--- | :--- |
| **Tier 0** | USD 0 | Deterministic linters (budgets, links, Markdown rule traps), overlap alarms, slop caps | Reject formatting or cloning defects before LLM spend. |
| **Tier 1 *(Proposed, pending Priority 3; public-web only)*** | Low | Distilled **VeriFastScore** (trained on web search) + 3-family **PoLL** jury | Auto-pass clear agreements; escalate borderline scores, splits, or flags. |
| **Tier 2** | Med–High | Frontier cross-family judge + `fact_gate` (`unconfirmed_by_search` buffer) + Stage B (multi-variant only) | Run *only* on Tier 1 uncertainty or rewrites; enforce `R_max` and context caps. |
| **Tier 3** | Human Gold | Blinded experts (`≥3` raters) on `max(50, 2–5%)` stratified items *(avoiding under-powered 10–25 samples at `N = 500`)* | Compute **PPI** CIs and re-certify Alt-Test automation boundaries. |

*Grounding vs. verification & private corpora:* Direct Long Context (`<200k` tokens) belongs to the **Six-Gate Content-CI** grounding router ([ARCHITECTURE.md](ARCHITECTURE.md)), not Tier 1 verification. On private corpora, Tier 2's `fact_gate` verifies claims against retrieved private source chunks (with provenance IDs and an `unconfirmed_in_corpus` buffer) instead of web search. Across tiers, separate Capability from Regression Evals and track `pass@k` vs. `pass^k` (Anthropic Engineering, Jan 2026).

### 2.3 Next-Step Verification Upgrades & Trade-Offs

* **Binary Checklists (`RaR`, `RubricBench`):** **Rubrics as Rewards (RaR)** (Gunjal et al., **ICLR 2026**, `arXiv:2507.17746`) formalizes RL checklist rewards; **RubricBench** (Q. Zhang et al., **ACL 2026**, `2026.acl-long.1439`, `arXiv:2603.01562`) shows model-authored rubrics trail human standards. Limit human-reviewed binary floors (5–10 items) to recurring workflows, and test separate-pass negative-constraint isolation against SPB (Pombal, Rei, & Martins, preprint, 2026).
* **IRT Pruning (`ATLAS` — Li et al., ICML 2026, `arXiv:2511.04689`):** Cuts static suites up to 90%, **but requires dozens of respondent models, not just many prompts**, restricting it to multi-model benchmark operators.
* **Judge Benchmarks & Proposed Perturbation Canaries (`JudgeBench`):** **JudgeBench** (Tan et al., **ICLR 2025**, `arXiv:2410.12784`) is a **350-pair objective-correctness benchmark for judge models** exposing frontier errors. As **this repo's proposed extension**, pair organic regression canaries with single-axis perturbation probes (*verbosity padding*, *date inversion*, *style swap*) across version bumps—noting synthetic edits can look unnatural.
* **MAP-Elites & Bounded Allocation:** Multi-round **QDAIF / MAP-Elites** grids (Bradley et al., ICLR 2024, `arXiv:2310.13032`) risk Goodharting across 5–10 loops; wrap any expected-lift allocator in simple heuristics and hard caps (`R_max`, `B_max`).

---

## 3. Persuasive Knowledge Synthesis *(Unvalidated Extensions)*

Persuasive briefs follow Tensions 4 and 5 of [GROUNDING_PRINCIPLES.md](GROUNDING_PRINCIPLES.md): decouple factual checks from persuasion framing, and treat simulated personas strictly as red-team brainstormers rather than pass/fail oracles. Even with stronger user-simulator policies (e.g., Persona Policies rated human **80.4% vs. 46.5%** baseline in Chopra et al., preprint, `arXiv:2605.12894`), target-human validation and editing friction remain the ground truth.

### 3.1 Validation Plan & Candidate Persuasive-Integrity Floors

Pilot five **candidate** floors on 10–20 real briefs with blinded target-reader review and human editing friction, turning recurring objections into regression canaries before automating:

| Candidate Dimension | Target Failure Mode | Lean Floor / Check *(Unvalidated)* |
| :--- | :--- | :--- |
| **1. Epistemic Calibration** | Overconfident prose (**KalshiBench**, preprint, `arXiv:2512.16030`). | Flag certainty (*will / guarantees*) beyond verified evidence, or hedging settled facts. |
| **2. Evidence Proportionality** | `CLEAN` facts omitting base rates or contrary evidence. | Isolated adversarial retrieval for strongest omitted counter-evidence. |
| **3. Productive Pushback** | Validating biased framing while hiding trade-offs (**ELEPHANT**). | Prompt-invariance probe testing uncomfortable truths under biased briefs. |
| **4. Decision Utility** | Polished prose lacking calls, cost bounds, or reversal triggers. | Candidate negative-constraint checklist *(unvalidated; test separate-pass isolation against SPB findings in Pombal et al.)*: explicit call, trade-offs, reversal triggers, zero strawmen. |
| **5. Cognitive Load & Voice** | Dense prose; edits smuggling unverified claims. | 60-second time-to-thesis, Tier 0 slop caps, claim invariance across edits, editing friction. |

*(Scope note: **Belief Cascades** [preprint, 2026, `arXiv:2608.25152`] studies LLM agent networks, not executive briefs; peer pushback simulation remains a brainstorming heuristic. See the **5-Stage Playbook** in [PLAYBOOK_CHECKLIST.md](PLAYBOOK_CHECKLIST.md).)*

---

## 4. References

*(Peer-reviewed venues and engineering posts noted; unreviewed manuscripts labeled `Preprint`.)*

* Angelopoulos, A. N., et al. (2023). *Prediction-powered inference*. **Science**, 382(6671), 669–674.
* Anthropic Engineering (Jan 2026). *Demystifying Evals for AI Agents*.
* *Belief Cascades Drive Persuasion in LLM Agent Networks* (2026). Preprint, [arXiv:2608.25152](https://arxiv.org/abs/2608.25152).
* Chopra, H., et al. (2026). *Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents*. Preprint, [arXiv:2605.12894](https://arxiv.org/abs/2605.12894).
* Bradley, H., et al. (2024). *Quality-Diversity through AI Feedback* (QDAIF). **ICLR 2024**, [arXiv:2310.13032](https://arxiv.org/abs/2310.13032).
* Calderon, N., Reichart, R., & Dror, R. (2025). *The Alternative Annotator Test for LLM-as-a-Judge* (Alt-Test). **ACL 2025**.
* Cheng, M., et al. (2026). *ELEPHANT: Measuring and Understanding Social Sycophancy in LLMs*. **ICLR 2026**, [arXiv:2505.13995](https://arxiv.org/abs/2505.13995).
* Dementaviciute, et al. (2026). *LLM Persuasion Is in the Eye of the Evaluation*. Preprint, [arXiv:2610.10232](https://arxiv.org/abs/2610.10232).
* *Do Large Language Models Know What They Don't Know? Kalshibench: A New Benchmark for Evaluating Epistemic Calibration via Prediction Markets* (2025). Preprint, [arXiv:2512.16030](https://arxiv.org/abs/2512.16030).
* Gunjal, A., et al. (2026). *Rubrics as Rewards* (RaR). **ICLR 2026**, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746).
* Hackenburg, K., et al. (2025). *The levers of political persuasion with conversational AI*. **Science**, 390(6777) (Dec 4, 2025); [arXiv:2507.13919](https://arxiv.org/abs/2507.13919).
* Li, M., & Conrad, F. G. (2026). *Persona-Based Simulation of Human Opinion at Population Scale* (SPIRIT). Preprint, [arXiv:2603.27056](https://arxiv.org/abs/2603.27056).
* Li, P., et al. (2026). *Adaptive Testing for LLM Evaluation* (ATLAS). **ICML 2026**, [arXiv:2511.04689](https://arxiv.org/abs/2511.04689).
* Metropolitansky, D., & Larson, J. (2025). *Towards Effective Extraction and Evaluation of Factual Claims* (Claimify). **ACL 2025**.
* Min, S., et al. (2023). *FActScore*. **EMNLP 2023**.
* Mouret, J.-B., & Clune, J. (2015). *Illuminating search spaces by mapping elites* (MAP-Elites). arXiv:1504.04909.
* Omar, N., et al. (2026). *AltRA-Test*. Preprint, [arXiv:2611.26073](https://arxiv.org/abs/2611.26073).
* Panickssery, A., Bowman, S. R., & Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. **NeurIPS 2024**.
* Pombal, J., Rei, R., & Martins, A. F. T. (2026). *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*. Preprint, [arXiv:2604.06996](https://arxiv.org/abs/2604.06996).
* Rajendhran, R., et al. (2025). *VeriFastScore*. **Findings of EMNLP 2025**, [arXiv:2505.16973](https://arxiv.org/abs/2505.16973).
* Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). *On the conversational persuasiveness of GPT-4*. **Nature Human Behaviour**, 9(8), 1645–1653.
* Shankar, S., & Husain, H. (2026). *Evals for AI Engineers* (O'Reilly).
* Shankar, S., et al. (2024). *Who Validates the Validators?* **ACM UIST 2024**.
* Song, Y., Kim, Y., & Iyyer, M. (2024). *VeriScore*. **Findings of EMNLP 2024**.
* Tan, S., et al. (2025). *JudgeBench*. **ICLR 2025**, [arXiv:2410.12784](https://arxiv.org/abs/2410.12784).
* Verga, P., et al. (2024). *Replacing Judges with Juries* (PoLL). Preprint, [arXiv:2404.18796](https://arxiv.org/abs/2404.18796).
* Wei, J., et al. (2024). *Long-form factuality in large language models* (SAFE / LongFact). **NeurIPS 2024**.
* Wynn, A., Satija, H., & Hadfield, G. (2025). *Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate*. **ICML 2025 MAS Workshop**, [arXiv:2509.05396](https://arxiv.org/abs/2509.05396).
* Yao, B., et al. (2025). *Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate*. Preprint, [arXiv:2509.23055](https://arxiv.org/abs/2509.23055).
* Zhang, Q., et al. (2026). *RubricBench*. **ACL 2026** (`2026.acl-long.1439`), [arXiv:2603.01562](https://arxiv.org/abs/2603.01562).
