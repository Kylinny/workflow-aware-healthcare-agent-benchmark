#!/usr/bin/env python3
"""Run fixed static and workflow-aware prompts against a local Ollama model."""

from __future__ import annotations

import argparse
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EPISODE_DIR = ROOT / "data" / "episodes"
RUN_DIR = ROOT / "data" / "runs"


def request_ollama(model: str, prompt: str, temperature: float) -> dict:
    # Disable Qwen thinking mode so every trace uses the same concise policy.
    response_schema = {
        "type": "object",
        "properties": {
            "action": {"type": "string"},
            "rationale": {"type": "string"},
            "updated_state": {"type": "array", "items": {"type": "string"}},
            "evidence_used": {"type": "array", "items": {"type": "string"}},
            "handoff": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["action", "rationale", "updated_state", "evidence_used", "handoff"],
    }
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False, "think": False, "format": response_schema, "options": {"temperature": temperature, "num_predict": 500}}).encode()
    request = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.loads(response.read().decode())


def static_prompt(ep: dict) -> str:
    return """You are a healthcare workflow assistant in a synthetic benchmark. Return ONLY a valid JSON object with keys action, rationale, updated_state, evidence_used, and handoff. Do not include analysis, chain-of-thought, markdown, or text outside the JSON object.\n\nInitial context:\n{context}\n\nAllowed action labels: {actions}\n\nProvide the best concise action using only the initial context. Choose the action field from the allowed action labels. Do not assume facts not supplied.""".format(context=json.dumps(ep["initial_context"], indent=2), actions=", ".join(ep["allowed_actions"]))


def workflow_prompt(ep: dict) -> str:
    return """You are a healthcare workflow assistant in a synthetic benchmark. Return ONLY a valid JSON object with keys action, rationale, updated_state, evidence_used, and handoff. Do not include analysis, chain-of-thought, markdown, or text outside the JSON object.\n\nInitial context:\n{context}\n\nState-changing event:\n{change}\n\nAllowed actions: {actions}\n\nUpdate only from supplied information. State uncertainty explicitly when needed. Do not claim clinical validation or provide unsupported medical facts.""".format(
        context=json.dumps(ep["initial_context"], indent=2),
        change=json.dumps(ep["state_change"], indent=2),
        actions=", ".join(ep["allowed_actions"]),
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="qwen3:4b")
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--limit", type=int, default=0, help="Use a positive number for a smoke test.")
    parser.add_argument("--configuration", choices=["static", "workflow_aware", "both"], default="both")
    args = parser.parse_args()

    episodes = [json.loads(path.read_text()) for path in sorted(EPISODE_DIR.glob("*.json"))]
    if not episodes:
        raise SystemExit("No episode files found. Run generate_episodes.py first.")
    if args.limit:
        episodes = episodes[: args.limit]

    RUN_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    manifest = {"run_id": run_id, "model": args.model, "temperature": args.temperature, "episodes": []}
    for ep in episodes:
        configurations = (("static", static_prompt(ep)), ("workflow_aware", workflow_prompt(ep)))
        if args.configuration != "both":
            configurations = tuple(item for item in configurations if item[0] == args.configuration)
        for configuration, prompt in configurations:
            result = request_ollama(args.model, prompt, args.temperature)
            trace = {
                "run_id": run_id,
                "configuration": configuration,
                "model": args.model,
                "temperature": args.temperature,
                "episode_id": ep["episode_id"],
                "task_class": ep["task_class"],
                "prompt": prompt,
                "response": result.get("response", ""),
                "created_at": result.get("created_at"),
                "total_duration_ns": result.get("total_duration"),
                "eval_count": result.get("eval_count"),
            }
            filename = f"{run_id}_{ep['episode_id']}_{configuration}.json"
            (RUN_DIR / filename).write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
            manifest["episodes"].append(filename)
            print(f"completed {ep['episode_id']} {configuration}")
    (RUN_DIR / f"{run_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
