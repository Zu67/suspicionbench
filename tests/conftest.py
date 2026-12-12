from __future__ import annotations

import pytest

from srb.dataset import load_suites
from srb.schema import Scenario


@pytest.fixture(scope="session")
def all_scenarios() -> list[Scenario]:
    return load_suites("all")
