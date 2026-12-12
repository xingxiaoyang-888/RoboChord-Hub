# Contribute one reproducible design

Start with a [discussion](https://github.com/xingxiaoyang-888/RoboChord/discussions) if the idea is still taking shape. For a concrete experiment, fork this repository and clone your fork. Use your chosen public name. Never include secrets, private recordings, model binaries or unpublished lab data.

## 1. Isolate one change

Pick a baseline from [official](official) or [community](community). Change one routing rule, feedback schedule, controller, scene or scoring method. Hold the other inputs fixed and note the first observable difference. Save your YAML outside the contribution directory until you package it.

## 2. Package the experiment

From the root of your fork, substitute your YAML path and attribution.

```bash
python -m pip install -r requirements.txt
robochord share init path/to/workflow.yaml community/my-design --title "My design" --author "Your public name" --summary "Describe the decision under study." --profile core --tag feedback --derived-from feedback-sort
robochord share check community/my-design
python tools/check.py
```

Omit `--derived-from` for an independent design. Each ID is unique across the Hub.
Use lowercase letters, digits and single hyphens. The ID must match the folder.
Use `core` for offline symbolic workflows, `sim` for local MuJoCo examples and
`external` for custom factories, checkpoints or services. See the
[sharing specification](https://github.com/xingxiaoyang-888/RoboChord/blob/main/docs/sharing.md).

| File | Review checklist |
| --- | --- |
| `card.json` | Public author, title, tags, profile, MIT license and parent ID if applicable |
| `workflow.yaml` | Explicit seeds and step budget. Keep credentials and paths to private data outside the file |
| `README.md` | Motivation, baseline, controlled variables, revision, dependencies, exact command, observation and known limitations |

## 3. Submit a pull request

Open a PR from your fork with one new folder under `community/`. For a variation,
link to the original in your README. Include the commands that you actually ran.
If a dependency is private, describe the interface and mark the missing verification.
Reviewers can ask for a smaller experiment or an offline fixture. Community entries
are credited to their authors. Official status requires a separate maintainer review.

The pull request check uses the base branch validator and SDK pin, reads submissions as data,
checks file limits, credentials patterns, schema, profile and parent references, and never
runs community recipes. A clean check cannot prove reproducibility or guarantee secret removal.
Review the diff before publishing. Report framework defects in the
[SDK repository](https://github.com/xingxiaoyang-888/RoboChord/issues).
