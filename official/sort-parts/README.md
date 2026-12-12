# Sort two parts into separate zones

The `sort` template assigns separate target zones to a disk and a cube on
the warehouse table. The policy visits the disk target first. The final
check considers both placements together.

## Reproduce

Run from the Hub root and choose a fresh output directory on each run.

```bash
python -m pip install -r requirements-sim.txt
robochord share check official/sort-parts
robochord workflow official/sort-parts/workflow.yaml --out runs/sort-parts
```

| Seed | Steps per episode | Model calls per episode | Profile |
| --- | ---: | ---: | --- |
| 7 | 34 | 34 | `sim` |

## Inspect the reference run

Open `runs/sort-parts/seed-7.html`. The same directory contains the
JSON trace and `summary.json`.

Inspect the position of `disk` at steps 15, 25 and 34. After the first
release it stays close to (0.22, −0.13) m while both pads grip the cube
at step 25. At the end the cube center is near (−0.20, −0.13) m and both
parts have table support.

Compare [one-object stacking](../stack-stepwise/). Sorting adds a second
transport and a reason to monitor the first object after release. The template
uses a fixed layout. A new seed alone does not randomize positions.
