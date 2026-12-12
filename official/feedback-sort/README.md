# Place from feedback

The `inspect` node reads `held` before every action. An empty gripper triggers the
`picker` model. When the gripper holds a block, the graph binds `held` directly to
the `bin` argument of `place`.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements.txt
robochord share check official/feedback-sort
robochord workflow official/feedback-sort/workflow.yaml --out runs/feedback-sort
```

| Seeds | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 2, 7 | 6 | 3 | `core` |

## Inspect the reference run

Open `runs/feedback-sort/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

On seed 7, decision 1 follows `inspect → choose` and picks mint. Decision 2
follows `inspect → release` with zero model calls. Check `calls_per_step` in the
summary. It is 0.5 on both seeds.

Compare [buffered sorting](../buffered-sort/) to see which decision boundaries
disappear when the model proposes actions in groups. The tabletop reports the
held color exactly. A physical gripper would need its own grasp observation.
