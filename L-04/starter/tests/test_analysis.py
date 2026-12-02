"""Starter helper tests — add at least one test of YOUR OWN analytical code."""

import pandas as pd
import pytest

from analysis import require_columns


def test_require_columns_returns_copy():
    frame = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    result = require_columns(frame, ["a"])
    assert result.columns.tolist() == ["a"]
    assert result["a"].tolist() == [1, 2]
    result.loc[0, "a"] = 99
    assert frame.loc[0, "a"] == 1


def test_require_columns_rejects_missing_field():
    with pytest.raises(ValueError, match="Missing required columns"):
        require_columns(pd.DataFrame({"a": [1, 2]}), ["unknown"])


# TODO: Add a test for your OWN analysis (e.g. expected output, boundary
# condition, deterministic result, or behavior with missing observations).
