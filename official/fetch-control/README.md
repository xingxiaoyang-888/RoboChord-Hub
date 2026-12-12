# Track a held target on Fetch

In FetchReach, System 2 refreshes the goal at 2 Hz. System 1 supplies an
XYZ target at 5 Hz. System 0 reads the gripper state at 25 Hz and computes
a displacement with gain 0.1.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements-sim.txt
robochord share check official/fetch-control
robochord workflow official/fetch-control/workflow.yaml --out runs/fetch-control
```

| Seed | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 2 | 15 | 5 | `sim` |

## Inspect the reference run

Open `runs/fetch-control/seed-2.html`. The same directory contains the
JSON trace and `summary.json`.

Compare ticks 0 and 1. The target is unchanged while the X command moves
from about −0.143 to −0.134. The next policy request is at tick 5. The
reference trace has three policy calls and two planner calls.

Compare [symbolic scheduling](../multirate-sort/), where the controller
consumes buffered actions. Here repeated corrections come from feedback on a
held target. The tick rate is simulated time. Timing on a real robot is outside
the scope of this experiment.
