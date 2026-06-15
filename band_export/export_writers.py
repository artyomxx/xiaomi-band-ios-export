"""Write exported JSON/CSV files."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


def append_manifest(manifest_path: Path, entry: dict[str, Any]) -> None:
	with manifest_path.open("a", encoding="utf-8") as f:
		f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def write_records(
	out_dir: Path, name: str, rows: list[dict[str, Any]], fmt: str
) -> list[Path]:
	if not rows:
		return []
	written: list[Path] = []
	if fmt in ("json", "both"):
		path = out_dir / f"{name}.json"
		path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
		written.append(path)
	if fmt in ("csv", "both"):
		path = out_dir / f"{name}.csv"
		_flat_write_csv(path, rows)
		written.append(path)
	return written


def _flat_write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
	flat_keys: list[str] = []
	for row in rows:
		for k in row:
			if k not in flat_keys:
				flat_keys.append(k)
	with path.open("w", newline="", encoding="utf-8") as f:
		writer = csv.DictWriter(f, fieldnames=flat_keys, extrasaction="ignore")
		writer.writeheader()
		for row in rows:
			flat = {
				k: (
					row[k]
					if k in row and not isinstance(row[k], (dict, list))
					else json.dumps(row[k]) if k in row else ""
				)
				for k in flat_keys
			}
			writer.writerow(flat)
