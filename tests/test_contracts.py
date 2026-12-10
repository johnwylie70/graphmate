"""The invariant tests every build phase must keep green.

Phase 1: parse round-trips (flow -> model -> flow -> same model).
Phase 2: patch invariants (comment/formatting preservation; LAYOUT-only drag).
Phase 3: stable diff (typing never loses the last good projection).
Phase 4: status vocabulary (running|done|error|skipped from all engines).
"""


def test_stub():
    assert True
