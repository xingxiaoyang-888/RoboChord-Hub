# Inspect a grasp one step at a time

A two-finger gantry stacks `parcel` on the movable `base` in a warehouse.
The workflow exposes the layout and mass in YAML. One proposal sets one
waypoint. At 4 Hz each step advances the scene by 0.25 seconds.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements-sim.txt
robochord share check official/stack-stepwise
robochord workflow official/stack-stepwise/workflow.yaml --out runs/stack-stepwise
```

| Seed | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 7 | 15 | 15 | `sim` |

## Inspect the reference run

Open `runs/stack-stepwise/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

Look at `contacts` and `objects.parcel`. Step 5 shows both pads touching
the cube. Its center rises from about 0.027 m to 0.21 m. Step 14 shows
contact with `base` after the fingers release. Check the final height near
0.071 m.

Compare [three-waypoint stacking](../stack-chunked/) using the same seed.
The demo plans from the initial layout. Calling it more often does not make it
react to disturbances. Contact pairs are sampled at observation time.
