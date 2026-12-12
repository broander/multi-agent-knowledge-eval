#!/usr/bin/env python3
"""Build anonymized, shuffled blind grading packets from the 48-essay corpus.

Strips all Baseline/Variant headings, interpretive labels, prior scores, and Q3 map
subtitles, shuffles candidate scripts within each question using a fixed seed, and
writes 4 sharded Markdown packets plus a private blind_key.json mapping.

Usage:
    python3 benchmark/build_blind_packets.py --out-dir /tmp/blind_packets --seed 42
"""

import argparse
import json
import os
import random
import re


SHARDS = [
    ("q01_q03", range(1, 4)),
    ("q04_q06", range(4, 7)),
    ("q07_q09", range(7, 10)),
    ("q10_q12", range(10, 13)),
]

PACKET_HEADER = """# Blind Examination Scripts — British Civil Service Open Competition
**Paper:** *General Modern History (1.), Period III.—A.D. 1521–1715*
**Rubric:** *Six questions and six questions only should be answered (3 hours total; ~30 minutes per essay).*
**Instructions:** Each question below is accompanied by 3 to 5 anonymized candidate scripts. Order is randomized; titles and prior scores have been removed.
"""


def parse_baselines(path):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    parts = re.split(r'(<a id="question-\d+"></a>)', text)
    prompts = {}
    essays = {}
    for i in range(1, len(parts), 2):
        qnum = int(re.search(r"question-(\d+)", parts[i]).group(1))
        chunk = parts[i + 1].split("\n---\n")[0].strip()
        lines = chunk.splitlines()
        # Extract verbatim prompt from heading line: "## N. <prompt>"
        heading = lines[0].strip()
        pm = re.match(r"^##\s+\d+\.\s+(.+)$", heading)
        if not pm:
            raise ValueError(f"Unexpected baseline heading: {heading}")
        prompts[qnum] = pm.group(1).strip()
        body = "\n".join(lines[1:]).strip()
        # Neutralize any map subheading so baseline vs. variant cannot be distinguished
        body = re.sub(r"^###\s+Rough .*Map.*$", "### Rough Map", body, flags=re.M)
        essays[f"q{qnum}-a"] = body
    return prompts, essays


def parse_variants(path):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    parts = re.split(r'(<a id="q\d+-[b-e]"></a>)', text)
    essays = {}
    for i in range(1, len(parts), 2):
        aid = re.search(r'id="(q\d+-[b-e])"', parts[i]).group(1)
        # Stop at the next horizontal rule or next numbered question heading
        chunk = re.split(r"\n---\n|\n##\s+\d+\.", parts[i + 1])[0].strip()
        lines = chunk.splitlines()
        # Drop the variant title heading line ("### Variant B — ...")
        body = "\n".join(lines[1:]).strip()
        # Neutralize Q3 map subheadings
        body = re.sub(r"^####?\s+Rough .*Map.*$", "### Rough Map", body, flags=re.M)
        essays[aid] = body
    return essays


def main():
    parser = argparse.ArgumentParser(description="Build blind grading packets.")
    parser.add_argument(
        "--repo-root",
        default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        help="Path to the repository root (defaults to parent of benchmark/).",
    )
    parser.add_argument(
        "--out-dir",
        required=True,
        help="Directory to write blind_*.md packets and blind_key.json (use /tmp/... to isolate from repo).",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed for within-question shuffling.")
    args = parser.parse_args()

    answers_path = os.path.join(args.repo_root, "general_modern_history_period_iii_answers.md")
    variants_path = os.path.join(args.repo_root, "general_modern_history_period_iii_variants.md")

    prompts, base_essays = parse_baselines(answers_path)
    var_essays = parse_variants(variants_path)
    all_essays = {**base_essays, **var_essays}

    if len(all_essays) != 48:
        raise RuntimeError(f"Expected 48 essays, parsed {len(all_essays)}")

    os.makedirs(args.out_dir, exist_ok=True)
    rng = random.Random(args.seed)
    blind_key = {}

    for shard_name, q_range in SHARDS:
        out_lines = [PACKET_HEADER.rstrip()]
        for qnum in q_range:
            q_ids = sorted(aid for aid in all_essays if aid.startswith(f"q{qnum}-"))
            rng.shuffle(q_ids)
            out_lines.append("\n---\n")
            out_lines.append(f"## Question {qnum}. {prompts[qnum]}\n")
            for idx, aid in enumerate(q_ids, start=1):
                sid = f"Script {qnum}.{idx}"
                blind_key[sid] = aid
                out_lines.append(f"### {sid}\n")
                out_lines.append(all_essays[aid])
                out_lines.append("")
        out_path = os.path.join(args.out_dir, f"blind_{shard_name}.md")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(out_lines).rstrip() + "\n")

    key_path = os.path.join(args.out_dir, "blind_key.json")
    with open(key_path, "w", encoding="utf-8") as fh:
        json.dump(blind_key, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(f"Wrote 4 blind packets (48 scripts) and {key_path} (seed={args.seed}).")


if __name__ == "__main__":
    main()
