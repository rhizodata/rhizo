"""Small compatibility helpers for third-party API changes."""

from __future__ import annotations

from typing import Any

import pyarrow as pa


def duckdb_arrow_table(result: Any) -> pa.Table:
    """Materialize a DuckDB result as a PyArrow Table.

    DuckDB 2.x renamed ``fetch_arrow_table()`` to ``to_arrow_table()``.
    Prefer the new name and fall back to the old one so both work.
    """
    to_table = getattr(result, "to_arrow_table", None)
    if to_table is not None:
        return to_table()
    return result.fetch_arrow_table()
