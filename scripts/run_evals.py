#!/usr/bin/env python3
"""Evaluate skill trigger accuracy against evals/*.json using an LLM API.

Standard library only (no pip installs required). Uses any OpenAI-compatible
chat completions endpoint (OpenAI, OpenRouter, Ollama, vLLM, etc.).

Examples:
  # Inspect dataset & prompt without calling an API
  python3 scripts/run_evals.py --dry-run

  # Run full evaluation across all 19 skills (304 queries)
  OPENAI_API_KEY=sk-... python3 scripts/run_evals.py --model gpt-4o-mini

  # Evaluate selected skills against a local Ollama server
  OPENAI_BASE_URL=http://localhost:11434/v1 OPENAI_API_KEY=ollama \\
    python3 scripts/run_evals.py --model llama3.1 --skill second-order-thinking --skill probabilistic-thinking
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_repo import EVALS_DIR, SKILLS_DIR, frontmatter, skill_dirs  # noqa: E402


def load_catalog() -> dict[str, str]:
    catalog: dict[str, str] = {}
    for p in skill_dirs():
        skill_md = p / "SKILL.md"
        if not skill_md.is_file():
            continue
        fm = frontmatter(skill_md.read_text(encoding="utf-8"))
        catalog[p.name] = fm.get("description", "")
    return catalog


def build_system_prompt(catalog: dict[str, str]) -> str:
    lines = [
        "You are a skill router for an AI coding assistant.",
        "Given a user message and the available skills below, reply with ONLY valid JSON:",
        '{"skill": "<exact skill name or none>"}',
        "Pick a skill only if its description matches the user's request and does not match its Skip clause.",
        "If no skill applies (plain execution, factual lookup, etc.), return {\"skill\": \"none\"}.",
        "",
        "Available skills:",
    ]
    for name, desc in sorted(catalog.items()):
        lines.append(f"- {name}: {desc}")
    return "\n".join(lines)


def classify_query(base_url: str, api_key: str, model: str, system_prompt: str, query: str) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "temperature": 0,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"API error {e.code}: {e.read().decode('utf-8', errors='replace')}")
    except urllib.error.URLError as e:
        raise SystemExit(f"API unreachable ({url}): {e.reason}")

    content = body["choices"][0]["message"]["content"].strip()
    try:
        start = content.find("{")
        end = content.rfind("}")
        if start != -1 and end != -1:
            parsed = json.loads(content[start : end + 1])
            return str(parsed.get("skill", "none")).strip()
    except (json.JSONDecodeError, ValueError):
        pass
    return content.strip().strip('"').strip("'")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run trigger evaluations across evals/*.json.")
    parser.add_argument("--skill", action="append", dest="skills", help="Limit to specific skill(s)")
    parser.add_argument("--model", default=os.environ.get("EVAL_MODEL", "gpt-4o-mini"), help="Model name")
    parser.add_argument(
        "--base-url",
        default=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        help="OpenAI-compatible API base URL",
    )
    parser.add_argument("--dry-run", action="store_true", help="Summarize dataset without calling any API")
    parser.add_argument("--json-out", type=Path, help="Optional path to save detailed JSON results")
    args = parser.parse_args()

    catalog = load_catalog()
    targets = sorted(args.skills) if args.skills else sorted(catalog)
    for t in targets:
        if t not in catalog:
            raise SystemExit(f"Unknown skill: {t}")

    system_prompt = build_system_prompt(catalog)
    if args.dry_run:
        total_pos = 0
        total_neg = 0
        for name in targets:
            items = json.loads((EVALS_DIR / f"{name}.json").read_text(encoding="utf-8"))
            pos = sum(1 for q in items if q["should_trigger"])
            neg = sum(1 for q in items if not q["should_trigger"])
            total_pos += pos
            total_neg += neg
            print(f"{name:28s}  pos={pos:2d}  neg={neg:2d}  desc_len={len(catalog[name]):3d}")
        print(f"\nDry run ready: {len(targets)} skills, {total_pos + total_neg} queries ({total_pos} pos / {total_neg} neg)")
        print(f"Router prompt size: {len(system_prompt)} chars")
        return 0

    api_key = os.environ.get("OPENAI_API_KEY", "")
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY (or pass --dry-run to inspect the dataset offline).")

    results = []
    totals = Counter()
    confusions: Counter[tuple[str, str]] = Counter()

    for name in targets:
        items = json.loads((EVALS_DIR / f"{name}.json").read_text(encoding="utf-8"))
        tp = fp = tn = fn = 0
        for item in items:
            query = item["query"]
            expected = bool(item["should_trigger"])
            predicted = classify_query(args.base_url, api_key, args.model, system_prompt, query)
            triggered = predicted == name
            if expected and triggered:
                tp += 1
            elif expected and not triggered:
                fn += 1
                confusions[(name, predicted)] += 1
            elif not expected and triggered:
                fp += 1
            else:
                tn += 1
            results.append(
                {
                    "skill": name,
                    "query": query,
                    "should_trigger": expected,
                    "predicted": predicted,
                    "ok": (expected == triggered),
                }
            )
        prec = tp / (tp + fp) if (tp + fp) else 1.0
        rec = tp / (tp + fn) if (tp + fn) else 1.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        print(f"{name:28s}  TP={tp:2d} FN={fn:2d} FP={fp:2d} TN={tn:2d}  P={prec:.2f} R={rec:.2f} F1={f1:.2f}")
        totals.update({"tp": tp, "fp": fp, "tn": tn, "fn": fn})

    tp, fp, tn, fn = totals["tp"], totals["fp"], totals["tn"], totals["fn"]
    prec = tp / (tp + fp) if (tp + fp) else 1.0
    rec = tp / (tp + fn) if (tp + fn) else 1.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    print(f"\nOVERALL  TP={tp} FN={fn} FP={fp} TN={tn}  Precision={prec:.3f} Recall={rec:.3f} F1={f1:.3f}")
    if confusions:
        print("\nTop misses (expected -> predicted):")
        for (exp, pred), count in confusions.most_common(10):
            print(f"  {exp} -> {pred} ({count})")

    if args.json_out:
        args.json_out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        print(f"\nSaved detailed results to {args.json_out}")

    return 0 if (fn == 0 and fp == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
