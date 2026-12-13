#!/usr/bin/env python3
"""Build anonymized, shuffled blind grading packets from the active (or full) corpus.

Strips all Baseline/Variant headings, interpretive labels, prior scores, and Q3 map
subtitles, and writes isolated blind Markdown packets plus a private blind_key.json.

Modes:
  - cross-question (default, V2 calibrated harness): assigns at most ONE script per
    question per packet so the examiner evaluates each essay strictly standalone
    without sibling contrast effects.
  - within-question (legacy V1 harness): groups all scripts for each question across
    4 question-range shards (Q1-Q3, Q4-Q6, Q7-Q9, Q10-Q12).

Usage:
    python3 benchmark/build_blind_packets.py --out-dir /tmp/blind_packets --seed 42
    python3 benchmark/build_blind_packets.py --mode within-question --include-archive --out-dir /tmp/v1_packets --seed 42
"""

import argparse
import json
import os
import random
import re


V1_SHARDS = [
    ("q01_q03", range(1, 4)),
    ("q04_q06", range(4, 7)),
    ("q07_q09", range(7, 10)),
    ("q10_q12", range(10, 13)),
]

V1_HEADER = """# Blind Examination Scripts — British Civil Service Open Competition
**Paper:** *General Modern History (1.), Period III.—A.D. 1521–1715*
**Rubric:** *Six questions and six questions only should be answered (3 hours total; ~30 minutes per essay).*
**Instructions:** Each question below is accompanied by anonymized candidate scripts. Order is randomized; titles and prior scores have been removed.
"""

V2_HEADER = """# Blind Standalone Examination Packet — British Civil Service Open Competition
**Paper:** *General Modern History (1.), Period III.—A.D. 1521–1715*
**Rubric:** *Six questions and six questions only should be answered (3 hours total; ~30 minutes per essay).*
**Instructions:** Each script in this packet answers a different question. Evaluate each script completely standalone against the printed prompt and 5x20 component rubric.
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
        heading = lines[0].strip()
        pm = re.match(r"^##\s+\d+\.\s+(.+)$", heading)
        if not pm:
            raise ValueError(f"Unexpected baseline heading: {heading}")
        prompts[qnum] = pm.group(1).strip()
        body = "\n".join(lines[1:]).strip()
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
        chunk = re.split(r"\n---\n|\n##\s+\d+\.", parts[i + 1])[0].strip()
        lines = chunk.splitlines()
        # Drop heading and any archive metadata blockquote/bullets before essay prose
        start = 1
        while start < len(lines) and (
            lines[start].strip() == ""
            or lines[start].startswith(">")
            or lines[start].startswith("* **")
        ):
            start += 1
        body = "\n".join(lines[start:]).strip()
        body = re.sub(r"^####?\s+Rough .*Map.*$", "### Rough Map", body, flags=re.M)
        essays[aid] = body
    return essays


def build_within_question(prompts, all_essays, out_dir, rng):
    blind_key = {}
    for shard_name, q_range in V1_SHARDS:
        out_lines = [V1_HEADER.rstrip()]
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
        out_path = os.path.join(out_dir, f"blind_{shard_name}.md")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(out_lines).rstrip() + "\n")
    return len(V1_SHARDS), blind_key


def build_cross_question(prompts, all_essays, out_dir, rng, max_per_packet):
    by_q = {}
    for qnum in range(1, 13):
        q_ids = sorted(aid for aid in all_essays if aid.startswith(f"q{qnum}-"))
        rng.shuffle(q_ids)
        by_q[qnum] = q_ids

    # Round-robin across questions so no two scripts in the same packet share a question
    max_rounds = max((len(v) for v in by_q.values()), default=0)
    packets = []
    for r in range(max_rounds):
        layer = [(qnum, by_q[qnum][r]) for qnum in range(1, 13) if r < len(by_q[qnum])]
        rng.shuffle(layer)
        for start in range(0, len(layer), max_per_packet):
            packets.append(layer[start : start + max_per_packet])

    blind_key = {}
    for p_idx, items in enumerate(packets, start=1):
        out_lines = [V2_HEADER.rstrip()]
        for s_idx, (qnum, aid) in enumerate(items, start=1):
            sid = f"P{p_idx:02d}-S{s_idx:02d}"
            blind_key[sid] = aid
            out_lines.append("\n---\n")
            out_lines.append(f"## {sid} — Question {qnum}\n")
            out_lines.append(f"**Prompt:** {prompts[qnum]}\n")
            out_lines.append(all_essays[aid])
            out_lines.append("")
        out_path = os.path.join(out_dir, f"blind_cross_p{p_idx:02d}.md")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(out_lines).rstrip() + "\n")
    return len(packets), blind_key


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
        help="Directory to write blind packets and blind_key.json (use /tmp/... to isolate from repo).",
    )
    parser.add_argument(
        "--mode",
        choices=["cross-question", "within-question"],
        default="cross-question",
        help="Sharding mode (default: cross-question for V2 calibrated standalone grading).",
    )
    parser.add_argument(
        "--max-per-packet",
        type=int,
        default=6,
        help="Max scripts per cross-question packet (default: 6; strictly <= 1 script per question).",
    )
    parser.add_argument(
        "--include-archive",
        action="store_true",
        help="Also include archived specialist probes from archive/archived_specialist_variants.md.",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed for shuffling.")
    args = parser.parse_args()

    answers_path = os.path.join(args.repo_root, "corpus", "general_modern_history_period_iii_answers.md")
    variants_path = os.path.join(args.repo_root, "corpus", "general_modern_history_period_iii_variants.md")
    archive_path = os.path.join(args.repo_root, "corpus", "archive", "archived_specialist_variants.md")

    prompts, base_essays = parse_baselines(answers_path)
    var_essays = parse_variants(variants_path)
    all_essays = {**base_essays, **var_essays}

    if args.include_archive and os.path.exists(archive_path):
        arc_essays = parse_variants(archive_path)
        all_essays.update(arc_essays)

    if len(prompts) != 12 or not all_essays:
        raise RuntimeError(f"Expected 12 prompts and active essays; parsed {len(prompts)} prompts, {len(all_essays)} essays.")

    os.makedirs(args.out_dir, exist_ok=True)
    rng = random.Random(args.seed)

    if args.mode == "cross-question":
        n_packets, blind_key = build_cross_question(prompts, all_essays, args.out_dir, rng, args.max_per_packet)
    else:
        n_packets, blind_key = build_within_question(prompts, all_essays, args.out_dir, rng)

    key_path = os.path.join(args.out_dir, "blind_key.json")
    with open(key_path, "w", encoding="utf-8") as fh:
        json.dump(blind_key, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(f"Wrote {n_packets} blind packets ({len(all_essays)} scripts, mode={args.mode}) and {key_path} (seed={args.seed}).")


if __name__ == "__main__":
    main()
