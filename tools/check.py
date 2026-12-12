"""Validate bundles as data. This script never runs a submitted workflow."""

import argparse
from pathlib import Path

from robochord.sharing import check_bundle


def validate(root: Path) -> dict[str, dict]:
    cards = {}
    for section in ("official", "community"):
        folder = root / section
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError(f"Expected a regular {section} directory")
        for directory in sorted(folder.iterdir()):
            if directory.name == "README.md" and section == "community":
                if directory.is_symlink() or not directory.is_file():
                    raise ValueError("Invalid community index")
                continue
            try:
                card = check_bundle(directory)
            except (ValueError, OSError) as error:
                raise ValueError(
                    f"Invalid {section} bundle {directory.name!a}: {error}"
                ) from None
            if card["id"] in cards:
                raise ValueError(f"Repeated workflow ID {card['id']}")
            cards[card["id"]] = card
    # Each workflow can have one parent. Trace each edge at most once.
    checked = set()
    for name in cards:
        seen = set()
        current = name
        while current not in checked:
            if current not in cards:
                raise ValueError(f"Missing parent {current} for {name}")
            if current in seen:
                raise ValueError(f"Workflow ancestry contains a cycle at {current}")
            seen.add(current)
            if "derived_from" not in cards[current]:
                break
            current = cards[current]["derived_from"]
        checked.update(seen)
    return cards


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    index = validate(parser.parse_args().root)
    for key, card in index.items():
        print(f"OK  {key}  [{card['profile']}]")
    print(f"{len(index)} workflow cards validated. No workflow was executed.")
