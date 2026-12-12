# Seat a peg in a socket

The `insert` template places a 40 mm diameter peg on a felt workbench.
The gantry carries it to a square opening 52 mm wide. A centered peg has
6 mm of clearance on each side.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements-sim.txt
robochord share check official/insert-peg
robochord workflow official/insert-peg/workflow.yaml --out runs/insert-peg
```

| Seed | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 7 | 15 | 15 | `sim` |

## Inspect the reference run

Open `runs/insert-peg/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

Compare steps 11 and 14. At step 11 the peg is already near the target
XY of (0.16, −0.06) m, but its center is roughly 0.21 m above the table.
At step 14 the center is near 0.05 m, and `contacts` shows the table
(`world`) supporting the peg. Check that the gripper then withdraws.

Unlike [stacking](../stack-stepwise/), the final support is the table inside
the socket. The policy assumes vertical alignment. This run does not test
search or recovery from a jam.
