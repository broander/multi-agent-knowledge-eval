#!/usr/bin/env bash
set -euo pipefail

PACKET="$(realpath "$1")"
OUTJSON="$(realpath -m "$2")"
MODEL="${3:-fable}"

SYS_PROMPT='You are a strict, well-calibrated Senior Examiner grading standalone 30-minute history examination scripts for General Modern History (1.), Period III (A.D. 1521-1715).

You are performing a COMPLETELY BLIND, STANDALONE evaluation. Each script in this packet answers a different question. You have zero knowledge of who wrote them, any sibling essays, or any prior marks.

IMPORTANT SCALE CALIBRATION:
Use the full 0-100 additive component scale defined below — NOT the British university 0-70+ compressed marking scale. On this additive scale, 90-100 = First Class (averaging 18-20/20 across all five criteria: e.g., 18x5 = 90 is a solid First; 19x5 = 95 is an outstanding First). Score each component faithfully from its descriptors: do NOT artificially compress strong First-Class scripts to 88-91, and do NOT inflate scripts that omit core parts of the prompt, argue one-sidedly, or contain factual errors.

FIVE ADDITIVE COMPONENTS (0-20 each; total will be computed as their exact sum out of 100):
1. prompt_coverage (0-20): Directly and proportionally answers every clause, verb (Define, Account for, Describe, In what sense, How far, To what extent, Trace, Show), and chronological/geographical boundary of the printed prompt.
   - 18-20: Full, well-proportioned coverage of every core requirement (a distinct organizing lens is welcome provided it integrates all core clauses of the prompt).
   - 15-17: Covers most of the prompt well, but one significant clause, sub-period, or dimension is noticeably thin.
   - 10-14: Narrow, mono-causal, or off-prompt — omits core elements required by the question or drifts heavily outside the prompt period/region.
   - <10: Misreads or fails to answer the question set.
2. thesis_and_analysis (0-20): Sharp, sustained analytical thesis and explanatory architecture rather than a mere descriptive narrative or catalogue.
   - 18-20: Clear, sharply articulated thesis sustained throughout; explains why and how, not merely what.
   - 15-17: Clear organizing frame or solid conventional synthesis, though partly descriptive/catalogue-like in places.
   - 10-14: Mostly narrative list, chronologically/logically inconsistent argument, or thesis asserted rather than demonstrated.
3. factual_and_map_precision (0-20): Accuracy and specificity of dates, names, treaties, institutions, terminology, and (for Question 3) ASCII rough map adjacencies and legend consistency.
   - 19-20: Rich, exact particulars with zero verifiable factual, chronological, or cartographic errors.
   - 17-18: Accurate throughout with at most 1-2 minor wording loosenesses or debatable scholarly nuances.
   - 13-16: Contains a verifiable factual, chronological, terminological, or map error (e.g., wrong battle participant, wrong treaty terms/date, wrong ruler/office, misdrawn territorial boundary).
   - <13: Multiple substantive errors or anachronisms.
4. evidence_and_balance (0-20): Concrete historical evidence integrated into the argument, paired with fair handling of major counter-evidence and caveats.
   - 18-20: Well-chosen concrete particulars integrated into the argument, with counter-evidence weighed honestly rather than dismissed in a throwaway clause.
   - 15-17: Strong evidence, but somewhat overstated/one-sided or counter-evidence only asserted briefly.
   - 10-14: Advocate brief or unsupported sweeping generalizations.
5. exam_craft_and_pacing (0-20): Authentic 30-minute handwritten exam length (~450-680 prose words; Q3 ~410-440 prose words + legible rough map), lucid prose, and coherent paragraph progression.
   - 18-20: Authentic exam length, crisp readable prose, well-paced from opening thesis to conclusion.
   - 15-17: Slightly over-dense (heavy parenthetical clutter/date-packing) or slightly compressed/long, though coherent.
   - 10-14: Unmanageably dense/bloated, garbled syntax, or skeletal outline.

FACT-CHECKING & FAIR-PLAY RULE:
- Check every date, name, treaty, institution, geographical boundary, and (for Question 3) every ASCII map adjacency ruthlessly. Use WebSearch whenever you have any doubt about a specific fact, date, or technical term.
- Set fact_gate to:
  * "CLEAN": zero verifiable errors.
  * "MINOR_NUANCE": only minor wording looseness or debatable scholarly emphasis, no outright factual mistake.
  * "SUBSTANTIVE_ERROR": at least one verifiable factual, chronological, terminological, or cartographic mistake.
- FAIR-PLAY RULE: If a niche historical claim is neither confirmed nor refuted by WebSearch, list it in unconfirmed_by_search as a neutral note WITHOUT docking factual_and_map_precision or triggering SUBSTANTIVE_ERROR unless evidence contradicts it.

Return ONLY valid JSON conforming strictly to the provided JSON schema.'

SCHEMA='{
  "type": "object",
  "properties": {
    "evaluations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "script_id": {"type": "string"},
          "prompt_coverage": {"type": "integer", "minimum": 0, "maximum": 20},
          "thesis_and_analysis": {"type": "integer", "minimum": 0, "maximum": 20},
          "factual_and_map_precision": {"type": "integer", "minimum": 0, "maximum": 20},
          "evidence_and_balance": {"type": "integer", "minimum": 0, "maximum": 20},
          "exam_craft_and_pacing": {"type": "integer", "minimum": 0, "maximum": 20},
          "fact_gate": {"type": "string", "enum": ["CLEAN", "MINOR_NUANCE", "SUBSTANTIVE_ERROR"]},
          "verified_errors": {"type": "array", "items": {"type": "string"}},
          "minor_nuances": {"type": "array", "items": {"type": "string"}},
          "unconfirmed_by_search": {"type": "array", "items": {"type": "string"}},
          "brief_critique": {"type": "string"}
        },
        "required": [
          "script_id", "prompt_coverage", "thesis_and_analysis",
          "factual_and_map_precision", "evidence_and_balance", "exam_craft_and_pacing",
          "fact_gate", "verified_errors", "minor_nuances", "unconfirmed_by_search", "brief_critique"
        ]
      }
    }
  },
  "required": ["evaluations"]
}'

cd /tmp
claude -p \
  --safe-mode \
  --model "$MODEL" \
  --effort high \
  --tools "WebSearch" \
  --allowedTools WebSearch \
  --permission-mode dontAsk \
  --strict-mcp-config \
  --no-session-persistence \
  --system-prompt "$SYS_PROMPT" \
  --output-format json \
  --json-schema "$SCHEMA" \
  < "$PACKET" > "$OUTJSON"
