"""The build workflow's plan: the crate and version a release tag CRATE-VERSION names,
checked against tools.json, as GitHub output lines (tag, crate, version, bins, targets).

Exits non-zero, saying why, for a tag that names no crate tools.json lists, or no
version: nothing is built for it."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?")


def plan(tag: str, tools: dict) -> dict[str, str]:
    """The outputs for `tag`, or SystemExit naming what is wrong with it."""
    for crate, entry in sorted(tools["crates"].items(), key=lambda kv: -len(kv[0])):
        prefix = f"{crate}-"
        if tag.startswith(prefix) and VERSION.fullmatch(tag[len(prefix):]):
            return {"tag": tag, "crate": crate, "version": tag[len(prefix):],
                    "bins": " ".join(entry["bins"]), "targets": json.dumps(tools["targets"])}
    raise SystemExit(f"{tag} is no CRATE-VERSION tag of a crate tools.json lists "
                     f"({', '.join(sorted(tools['crates']))}): nothing is built")


def main() -> None:
    tools = json.loads((Path(__file__).parent / "tools.json").read_text(encoding="utf-8"))
    for key, value in plan(sys.argv[1], tools).items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()
