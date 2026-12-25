"""Steps for plan.feature: plan.py, the build workflow's plan."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
from pytest_bdd import parsers, scenarios, then, when

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from plan import plan  # noqa: E402

scenarios("../features/plan.feature")


@pytest.fixture
def result():
    return {}


@when(parsers.parse('the build plans the tag "{tag}"'))
def plans(result, tag):
    tools = json.loads((ROOT / "tools.json").read_text(encoding="utf-8"))
    try:
        result["out"] = plan(tag, tools)
    except SystemExit as stop:
        result["stop"] = str(stop)


@then(parsers.parse('it builds "{crate}" version "{version}", binaries "{bins}", for "{target}"'))
def builds(result, crate, version, bins, target):
    out = result["out"]
    assert (out["crate"], out["version"], out["bins"], json.loads(out["targets"])) == (crate, version, bins, [target])


@then("it builds nothing")
def builds_nothing(result):
    assert "out" not in result and "nothing is built" in result["stop"], result
