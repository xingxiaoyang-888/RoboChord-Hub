# RoboChord Hub

**Share the design of an embodied agent. Give other researchers a way to reproduce it, change one decision and compare the traces.**

[简体中文](README.zh-CN.md) · [RoboChord SDK](https://github.com/xingxiaoyang-888/RoboChord) · [Contribute](CONTRIBUTING.md) · [Discussions](https://github.com/xingxiaoyang-888/RoboChord/discussions) · [Workflow checks](https://github.com/xingxiaoyang-888/RoboChord-Hub/actions/workflows/workflows.yml)

## Run your first comparison

Use Python 3.10+ and Git. These two designs run on CPU with no weights or external services after installation.

```bash
git clone https://github.com/xingxiaoyang-888/RoboChord-Hub.git
cd RoboChord-Hub
python -m pip install -r requirements.txt
robochord workflow official/feedback-sort/workflow.yaml --out runs/feedback
robochord workflow official/buffered-sort/workflow.yaml --out runs/buffered
```

Open both `seed-7.html` files. At the first pick, compare the queued actions.
The graph waits for the observation before choosing a placement. The buffered
harness has already committed to placement. Both traces contain the same six
actions. Their decision boundaries differ.

## Official workflows

The [reference dataset](https://huggingface.co/datasets/RoboChord/robochord-traces) contains 11 traces from these eight workflows, six on a symbolic tabletop and five in MuJoCo.
For a visual walkthrough, [Replay Lab](https://huggingface.co/spaces/RoboChord/RoboChord-Showcase) lets you step through four recorded MuJoCo episodes in your browser.

| Workflow | ID | Inspect | Profile | Seeds | Steps | Calls |
| --- | --- | --- | --- | --- | ---: | ---: |
| [Place from feedback](official/feedback-sort/) | `feedback-sort` | Follow a rule from observation to placement | `core` | 2, 7 | 6 | 3 |
| [Queue three actions](official/buffered-sort/) | `buffered-sort` | Split a six-step sort into two proposals | `core` | 2, 7 | 6 | 2 |
| [Trace a three-rate decision loop](official/multirate-sort/) | `multirate-sort` | Inspect goal refresh and buffer reuse on tick 5 | `core` | 2, 7 | 6 | 4 |
| [Inspect a grasp one step at a time](official/stack-stepwise/) | `stack-stepwise` | Inspect the transfer from pad contact to support | `sim` | 7 | 15 | 15 |
| [Batch the same stack trajectory](official/stack-chunked/) | `stack-chunked` | Keep all 15 actions and replace 15 calls with 5 | `sim` | 7 | 15 | 5 |
| [Seat a peg in a socket](official/insert-peg/) | `insert-peg` | Check alignment before lowering and seating | `sim` | 7 | 15 | 15 |
| [Track a held target on Fetch](official/fetch-control/) | `fetch-control` | Follow 25 Hz feedback between 5 Hz target updates | `sim` | 2 | 15 | 5 |
| [Sort two parts into separate zones](official/sort-parts/) | `sort-parts` | Check the first placement during the second grasp | `sim` | 7 | 34 | 34 |

Steps and calls are per episode on the [pinned SDK](requirements.txt).
The columns describe these specific deterministic reference runs.
For the physics set, install `python -m pip install -r requirements-sim.txt` instead.
Consult each workflow's README for units, assumptions and the event to inspect.
Use a new output directory for each experiment.

## Reproduce the reference set

```bash
python tools/check.py
python tools/reproduce.py core --out runs/core
python -m pip install -r requirements-sim.txt
python tools/reproduce.py sim --out runs/sim
```

`check.py` validates cards and parent links without running any recipe.
`reproduce.py` runs only the reviewed [official set](official) and compares seeds, steps
and calls to the reference values. The base and simulation installers pin the same
RoboChord revision. Exact wall-clock time and cross-machine floating-point identity
are outside these checks.

## Community contributions

[Browse community workflows](community) · [Submit a workflow](CONTRIBUTING.md) · [Show early work](https://github.com/xingxiaoyang-888/RoboChord/discussions/categories/show-and-tell) · [Suggest a direction](https://github.com/xingxiaoyang-888/RoboChord/discussions/categories/ideas)

A useful contribution isolates one decision another lab can question or change.
Tell us when the design breaks. A reproducible counterexample is welcome.
Explore our [model and dataset collections](https://huggingface.co/RoboChord) for ideas to try in your harness.
Only reviewed entries are labeled official. External profiles may require local
models and extra dependencies. Read each card before running a workflow.

Code and workflow definitions use the [MIT license](LICENSE). Referenced assets,
models and datasets keep their respective licenses.
