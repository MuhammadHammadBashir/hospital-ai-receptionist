"""Quick utility to run raw SQL against the appointments database."""

from __future__ import annotations

from sqlalchemy import text

from receptionist.database import engine


def run_sql(query: str):
    """Run a raw SQL query on the appointments database.

    Example:
        rows = run_sql("SELECT * FROM appointments")
        print(rows)
    """
    with engine.begin() as conn:
        result = conn.execute(text(query))
        return result.fetchall() if result.returns_rows else result.rowcount


if __name__ == "__main__":
    query = "SELECT * FROM appointments"
    rows = run_sql(query)
    for row in rows:
        print(row)
