"""Small compatibility helpers for third-party API changes."""

from __future__ import annotations

from typing import Any, Optional, Sequence

import duckdb
import pyarrow as pa

try:
    _DUCKDB_MAJOR = int(duckdb.__version__.split(".")[0])
except (AttributeError, ValueError):  # pragma: no cover - unusual builds
    _DUCKDB_MAJOR = 0


def duckdb_query_arrow(
    conn: Any,
    sql: str,
    params: Optional[Sequence[Any]] = None,
) -> pa.Table:
    """Run ``sql`` on a DuckDB connection and return the result as a PyArrow Table.

    DuckDB 2.x removed ``fetch_arrow_table()`` from DB-API results and warns
    that Arrow output from ``execute()`` makes an extra copy of the rows. The
    relation API (``conn.sql(...).to_arrow_table()``) avoids both, so it is
    used there. DuckDB 1.x keeps the original ``execute()`` path, where
    ``conn.sql()`` runs statements without a result set eagerly.

    The statement is executed exactly once on either version.
    """
    if _DUCKDB_MAJOR >= 2:
        relation = conn.sql(sql, params=params) if params else conn.sql(sql)
        if relation is None:  # statement produced no result set
            return pa.table({})
        return relation.to_arrow_table()

    result = conn.execute(sql, params) if params else conn.execute(sql)
    to_table = getattr(result, "to_arrow_table", None)
    if to_table is not None:
        return to_table()
    return result.fetch_arrow_table()
