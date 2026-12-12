# Queue three actions

This variation of [Place from feedback](../feedback-sort/) keeps the tabletop,
policy implementation and seeds. The graph is replaced with a three-action
harness, so the policy now supplies placement as well as picking.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements.txt
robochord share check official/buffered-sort
robochord workflow official/buffered-sort/workflow.yaml --out runs/buffered-sort
```

| Seeds | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 2, 7 | 6 | 2 | `core` |

## Inspect the reference run

Open `runs/buffered-sort/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

Step through seed 7. Decision 1 picks mint, places it and picks coral.
Decision 2 begins while coral is held. Its first action places coral. Check that
the six environment actions match the parent on both seeds.

The policy gets another observation at the start of the second group. The first
placement is already queued when the first pick returns. This deterministic task
does not measure recovery from a missed grasp.
