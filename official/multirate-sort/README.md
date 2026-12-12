# Trace a three-rate decision loop

System 2 checks the goal at 2 Hz. System 1 can supply a three-action proposal
at 10 Hz. System 0 consumes one action per 10 Hz tick. The tabletop uses a
logical clock.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements.txt
robochord share check official/multirate-sort
robochord workflow official/multirate-sort/workflow.yaml --out runs/multirate-sort
```

| Seeds | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 2, 7 | 6 | 4 | `core` |

## Inspect the reference run

Open `runs/multirate-sort/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

On tick 0, the planner and policy both run. Ticks 1 and 2 consume the buffer.
The policy refills it on tick 3. Tick 5 records `goal unchanged` when the
planner runs again. The remaining action can still execute.

Compare [buffered sorting](../buffered-sort/). Both take two policy calls.
The two extra calls here belong to the planner. The fixed task leaves its goal
unchanged, so this run cannot show how a new goal would interrupt execution.
