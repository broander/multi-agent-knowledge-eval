#!/usr/bin/env bash
# Run a single isolated blind grading shard via Claude CLI.
#
# Usage:
#   ./benchmark/run_blind_eval.sh /tmp/blind_packets/blind_q01_q03.md /tmp/claude_q01_q03.json [model]
#
# Defaults to model "fable" (claude-fable-5-2) at --effort high, running inside /tmp
# with --safe-mode, zero filesystem tools, strict MCP isolation, and WebSearch enabled.

set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <packet.md> <output.json> [model]" >&2
  exit 1
fi

PACKET="$(realpath "$1")"
OUTJSON="$(realpath -m "$2")"
MODEL="${3:-fable}"

SYS_PROMPT='You are a strict Senior Examiner for the British Civil Service Open Competitive Examination (Class I / Indian Civil Service) and the Oxford Final Honour School of Modern History, grading scripts for General Modern History (1.), Period III (A.D. 1521-1715).

You are performing a COMPLETELY BLIND evaluation of anonymized 30-minute examination scripts. You have zero knowledge of who wrote them or any prior marks. Do NOT be lenient or inflate scores. Grade strictly and honestly out of 100 on the authentic Class I / Oxford Honours standard:
- 90-100: First-Class Distinction (exceptional command, airtight factual/chronological precision, sharp analytical thesis, balanced handling of counter-evidence, zero substantive errors, realistic 30-minute exam length ~400-700 prose words or ~410-440 prose words + rough map for Question 3).
- 80-89: Solid First / High Upper Second (strong argument or coverage, but minor factual/chronological/cartographic flaw, slight imbalance, over-density, or minor omission).
- 70-79: Upper Second (competent narrative or argument with noticeable factual/chronological defects, structural weaknesses, or gaps).
- <70: Lower Second or below (serious factual errors, misread prompt, anachronisms, or inadequate depth).

RULES:
1. Evaluate EVERY single Script in the input packet independently on its own merits.
2. Check every date, name, treaty, institution, geographical boundary, and (for Question 3) every ASCII rough map adjacency ruthlessly. Use WebSearch if you have any doubt about a specific historical fact, date, or technical term.
3. Also note whether each script under the same question adopts a genuinely distinct substantive thesis/angle relative to sibling scripts for that question.
4. Return ONLY valid JSON conforming strictly to the provided JSON schema.'

SCHEMA='{
  "type": "object",
  "properties": {
    "evaluations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "script_id": {"type": "string"},
          "score": {"type": "integer", "minimum": 0, "maximum": 100},
          "verdict_90_gate": {"type": "string", "enum": ["PASS", "REJECT"]},
          "distinct_angle": {"type": "string"},
          "factual_or_map_issues": {
            "type": "array",
            "items": {"type": "string"}
          },
          "brief_critique": {"type": "string"}
        },
        "required": ["script_id", "score", "verdict_90_gate", "distinct_angle", "factual_or_map_issues", "brief_critique"]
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
