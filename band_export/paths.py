"""Default paths for local Mi Fitness data (not committed to git)."""

from __future__ import annotations

from pathlib import Path

# Raw iPhone app sandbox copy (Mi Fitness container).
DATA_COPY = Path("data/copy")

# Exported JSON/CSV, auth keys, per-user schema dumps.
DATA_EXPORT = Path("data/export")

# Schema dump from *your* copy (row counts, DDL snapshot).
DATA_EXPORT_SCHEMAS = DATA_EXPORT / "schemas"

# Committed generic schema reference (no personal data).
SCHEMAS_REF = Path("schemas")
