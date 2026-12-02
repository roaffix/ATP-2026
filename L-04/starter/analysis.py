"""Pure data-processing functions live here, independently of the UI."""

import pandas as pd


def require_columns(frame: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Return selected columns, or explain why the input is unusable."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("Expected a pandas DataFrame.")
    if frame.empty:
        raise ValueError("The dataset is empty.")
    missing = [name for name in columns if name not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    return frame.loc[:, columns].copy()


# TODO: Add a function that answers your project's actual data question.
# Keep UI calls (such as st.write or st.pyplot) out of this module.
