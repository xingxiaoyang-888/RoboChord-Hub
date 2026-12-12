"""Check recorded decision counts on the reviewed official set only."""

import argparse
import json
from pathlib import Path

from robochord import load_workflow, run_workflow
from robochord.sharing import check_bundle

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = {
    "feedback-sort": ([2, 7], 6, 3),
    "buffered-sort": ([2, 7], 6, 2),
    "multirate-sort": ([2, 7], 6, 4),
    "stack-stepwise": ([7], 15, 15),
    "stack-chunked": ([7], 15, 5),
    "insert-peg": ([7], 15, 15),
    "sort-parts": ([7], 34, 34),
    "fetch-control": ([2], 15, 5),
}


def reproduce(profile: str, output: Path | None) -> list[dict]:
    root = ROOT / "official"
    if {p.name for p in root.iterdir()} != REFERENCE.keys():
        raise ValueError("The reviewed reference set has changed")
    results = []
    for name, (seeds, steps, calls) in REFERENCE.items():
        folder = root / name
        card = check_bundle(folder)
        if card["profile"] != profile:
            continue
        recipe = load_workflow(folder / "workflow.yaml")
        records = run_workflow(recipe, output=output / name if output else None)
        if [r["seed"] for r in records] != seeds:
            raise ValueError(f"Seed mismatch in {name}")
        for row in records:
            if not row["success"] or (row["steps"], row["model_calls"]) != (
                steps,
                calls,
            ):
                raise ValueError(f"Unexpected reference trace in {name}: {row}")
            results.append(
                {"id": name, "seed": row["seed"], "steps": steps, "calls": calls}
            )
    if not results:
        raise ValueError("No reference workflows selected")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=["core", "sim"])
    parser.add_argument(
        "--out", type=Path, help="Optional directory for per-workflow traces"
    )
    args = parser.parse_args()
    print(json.dumps(reproduce(args.profile, args.out), indent=2))
