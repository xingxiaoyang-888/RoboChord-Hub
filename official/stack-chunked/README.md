# Batch the same stack trajectory

The bundled `stack` layout matches the inline scene in
[Inspect a grasp one step at a time](../stack-stepwise/). Both use the same
demo waypoint policy and seed. This harness requests three actions at once.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements-sim.txt
robochord share check official/stack-chunked
robochord workflow official/stack-chunked/workflow.yaml --out runs/stack-chunked
```

| Seed | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 7 | 15 | 5 | `sim` |

## Inspect the reference run

Open `runs/stack-chunked/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

Compare the two `seed-7.json` files. The ordered `steps[].action` entries
match. Decision 2 here covers steps 4–6, including the first two-pad contact
and the start of the lift. The next call happens after that lift begins.

The result isolates how the harness groups actions. The demo replays a plan
from the initial state. Lower call counts alone say little about wall-clock
latency or robustness to errors during a group.
