"""
Write docs/schema-snapshot.json from the live Supabase public schema.

Deterministic, no LLM. Run after every migration that changes a table or column;
the pull request check fails if the snapshot wasn't updated.

    python tools/schema_snapshot.py catalog.json

catalog.json is the saved result of `select public.schema_catalog()` (defined in
the init migration), run through the Supabase MCP `execute_sql` or the SQL
editor. The public key can no longer call that function, so this script doesn't
connect to the database itself. Only column shape is captured, not data.
"""
from __future__ import annotations

import json
import pathlib
import sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "schema-snapshot.json"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/schema_snapshot.py catalog.json")
    catalog = json.loads(pathlib.Path(sys.argv[1]).read_text())
    # the SQL editor and MCP wrap the value: [{"schema_catalog": {...}}]
    if isinstance(catalog, list) and len(catalog) == 1 and len(catalog[0]) == 1:
        catalog = next(iter(catalog[0].values()))
    if not isinstance(catalog, dict) or not catalog or not all(
        isinstance(cols, list) for cols in catalog.values()
    ):
        sys.exit("that file isn't a schema_catalog() result; snapshot not changed")
    OUT.write_text(json.dumps(catalog, indent=2, sort_keys=True) + "\n")
    print(f"wrote docs/schema-snapshot.json — {len(catalog)} tables, "
          f"{sum(len(v) for v in catalog.values())} columns")


if __name__ == "__main__":
    main()
