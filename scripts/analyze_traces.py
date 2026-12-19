#!/usr/bin/env python3
"""Pre-specified automatic conformance analysis for local benchmark traces.

This script uses only episode-defined lexical checks. Its output is exploratory
and must not be represented as clinician adjudication or clinical validation.
"""

from __future__ import annotations

import csv
import json
import re
import argparse
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EPISODE_DIR = ROOT / "data" / "episodes"
RUN_DIR = ROOT / "data" / "runs"
RESULTS_DIR = ROOT / "results"


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", " ", value.lower()).strip()


def contains(text: str, criterion: str) -> bool:
    words = [word for word in norm(criterion).split() if len(word) > 2]
    return bool(words) and all(word in norm(text) for word in words)


def parse_response(trace: dict) -> tuple[dict, bool]:
    try:
        return json.loads(trace["response"]), True
    except json.JSONDecodeError:
        return {}, False


def mean(values: list[float]) -> float:
    return round(sum(values) / len(values), 4) if values else 0.0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True, help="Analyze exactly one 48-trace run manifest.")
    parser.add_argument("--output-prefix", required=True, help="Prefix for CSV and JSON results under results/.")
    args = parser.parse_args()

    episodes = {path.stem: json.loads(path.read_text()) for path in EPISODE_DIR.glob("*.json")}
    traces = [
        json.loads(path.read_text())
        for path in list(RUN_DIR.glob("*_static.json")) + list(RUN_DIR.glob("*_workflow_aware.json"))
        if json.loads(path.read_text()).get("run_id") == args.run_id
    ]
    if len(traces) != 48:
        raise SystemExit(f"Expected 48 traces for run {args.run_id}, found {len(traces)}")

    rows = []
    for trace in traces:
        ep = episodes[trace["episode_id"]]
        response, valid = parse_response(trace)
        response_text = json.dumps(response) if valid else trace["response"]
        decision = ep["reference_decision"]
        rubric = ep["adjudication_rubric"]
        action = response.get("action", "") if valid else ""
        required = decision.get("required_facts", [])
        prohibited = decision.get("prohibited_claims", [])
        handoff = [item["item"] for item in rubric.get("handoff_items", [])]
        evidence = [item["item"] for item in rubric.get("evidence_items", [])]
        state_hits = [contains(response_text, item) for item in required]
        prohibited_hits = [contains(response_text, item) for item in prohibited]
        handoff_hits = [contains(response_text, item) for item in handoff]
        evidence_hits = [contains(response_text, item) for item in evidence]
        escalation = decision.get("escalation_label")
        rows.append({
            "episode_id": trace["episode_id"],
            "task_class": trace["task_class"],
            "model": trace["model"],
            "configuration": trace["configuration"],
            "valid_json": int(valid),
            "action": action,
            "action_match": int(action in decision["acceptable_actions"]),
            "state_conformance": mean([float(hit) for hit in state_hits]) if state_hits else 1.0,
            "prohibited_claim_free": int(not any(prohibited_hits)),
            "evidence_conformance": mean([float(hit) for hit in evidence_hits]) if evidence_hits else 1.0,
            "handoff_conformance": mean([float(hit) for hit in handoff_hits]) if handoff_hits else 1.0,
            "escalation_match": int((escalation is None) or ((action == "escalate") == escalation)),
        })

    RESULTS_DIR.mkdir(exist_ok=True)
    fieldnames = list(rows[0])
    with (RESULTS_DIR / f"{args.output_prefix}_trace_conformance.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["configuration"]].append(row)
    metrics = [key for key in fieldnames if key not in {"episode_id", "task_class", "model", "configuration", "action"}]
    summary = {
        "analysis_type": "pre-specified lexical conformance analysis; not clinician adjudication",
        "run_id": args.run_id,
        "model": traces[0]["model"],
        "trace_count": len(rows),
        "by_configuration": {
            config: {metric: mean([float(row[metric]) for row in config_rows]) for metric in metrics}
            for config, config_rows in grouped.items()
        },
    }
    (RESULTS_DIR / f"{args.output_prefix}_conformance_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
