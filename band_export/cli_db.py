"""CLI for band-export-from-sandbox (Mi Fitness SQLite dump exporter)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .paths import DATA_COPY, DATA_EXPORT


def build_parser() -> argparse.ArgumentParser:
	p = argparse.ArgumentParser(
		prog="band-export-from-sandbox",
		description="Export fitness data from Mi Fitness iOS sandbox SQLite.",
	)
	p.add_argument(
		"--data",
		type=Path,
		default=DATA_COPY,
		help=f"Mi Fitness sandbox copy (default: {DATA_COPY})",
	)
	p.add_argument(
		"--db",
		type=Path,
		help="Explicit path to health DB (default: auto-detect under --data)",
	)
	p.add_argument(
		"--out",
		type=Path,
		default=DATA_EXPORT,
		help=f"Output directory (default: {DATA_EXPORT})",
	)
	p.add_argument(
		"--format",
		choices=("json", "csv", "both"),
		default="both",
		help="Export format",
	)
	p.add_argument("--sid", help="Device id filter (default: single device in DB)")
	p.add_argument("-v", "--verbose", action="store_true")
	return p


def main(argv: list[str] | None = None) -> int:
	from .db_export import export_mi_fitness_db, resolve_db_path

	args = build_parser().parse_args(argv)
	try:
		db_path = resolve_db_path(args.data, args.db)
	except FileNotFoundError as e:
		print(e, file=sys.stderr)
		return 1

	if args.verbose:
		print(f"Using DB: {db_path}", flush=True)

	print(f"Exporting to {args.out.resolve()} …", flush=True)
	result = export_mi_fitness_db(
		db_path,
		args.out,
		fmt=args.format,
		sid=args.sid,
	)

	print(
		f"Done: {result.daily_summaries} daily summary(s), "
		f"{sum(result.row_counts.values())} metric row(s) across "
		f"{len(result.row_counts)} table(s)",
		flush=True,
	)
	if args.verbose:
		for table, n in sorted(result.row_counts.items()):
			print(f"  {table}: {n}", flush=True)
	print(f"Manifest: {result.manifest_path}", flush=True)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
