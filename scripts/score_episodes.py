#!/usr/bin/env python3
"""Aggregate atomic annotations for the workflow-aware benchmark pilot."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


VALID_STATUS = {"correct", "revised", "supported", "present", "not_applicable"}
NEGATIVE_STATUS = {"incorrect", "omitted", "contradicted", "stale", "unsupported", "missing", "mismatched"}


def proportion(rows: list[dict[str, str]], positive: set[str], negative: set[str]) -> float | None:
    applicable = [row for row in rows if row["status"] != "not_applicable"]
    if not applicable:
        return None
    numerator = sum(row["status"] in positive for row in applicable)
    return numerator / len(applicable)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="CSV with episode_id, metric, status, and escalation columns")
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        groups[row["episode_id"]].append(row)

    report = {"episodes": {}, "aggregate": {}}
    all_metric_rows: dict[str, list[dict[str, str]]] = defaultdict(list)
    for episode_id, episode_rows in groups.items():
        episode_report: dict[str, float | None] = {}
        for metric in {row["metric"] for row in episode_rows}:
            metric_rows = [row for row in episode_rows if row["metric"] == metric]
            episode_report[metric] = proportion(metric_rows, VALID_STATUS, NEGATIVE_STATUS)
            all_metric_rows[metric].extend(metric_rows)
        report["episodes"][episode_id] = episode_report

    for metric, metric_rows in all_metric_rows.items():
        report["aggregate"][metric] = proportion(metric_rows, VALID_STATUS, NEGATIVE_STATUS)

    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
