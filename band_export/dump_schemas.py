"""Dump SQLite schemas from Mi Fitness iOS sandbox data."""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

from .mi_fitness_db import find_health_db, find_register_list_manifest
from .paths import DATA_COPY, DATA_EXPORT_SCHEMAS


def _health_ddl(db_path: Path) -> str:
	con = sqlite3.connect(db_path)
	lines = []
	for typ, name, sql in con.execute(
		"select type, name, sql from sqlite_master "
		"where sql is not null and name not like 'sqlite_%' order by type, name"
	):
		lines.append(f"-- {typ}: {name}\n{sql};")
	con.close()
	return "\n\n".join(lines) + "\n"


def _health_json(db_path: Path) -> dict:
	con = sqlite3.connect(db_path)
	tables = {}
	for (name,) in con.execute(
		"select name from sqlite_master where type='table' and name not like 'sqlite_%'"
	):
		cols = con.execute(f'pragma table_info("{name}")').fetchall()
		n = con.execute(f'select count(*) from "{name}"').fetchone()[0]
		tables[name] = {
			"row_count": n,
			"columns": [
				{"name": c[1], "type": c[2], "pk": bool(c[5]), "notnull": bool(c[3])}
				for c in cols
			],
			"create_sql": con.execute(
				"select sql from sqlite_master where type='table' and name=?", (name,)
			).fetchone()[0],
		}
	con.close()
	return tables


def _user_id_from_health_db(health_db: Path) -> str:
	# DataBase/<user_id>/de/<user_id>.db
	return health_db.parent.parent.name


def _readme(data_dir: Path, health_db: Path) -> str:
	uid = _user_id_from_health_db(health_db)
	rel_db = health_db.relative_to(data_dir)
	lines = [
		"# Mi Fitness SQLite schemas (your copy)\n",
		f"Generated from `{data_dir}`.\n",
		f"\n## Health metrics DB\n",
		f"User id: `{uid}`\n",
		f"Path: `{rel_db}`\n",
		"\nCommon row shape: `sid` (device id), `key` (metric type), `time` (unix), "
		"`value` (JSON blob), `zone_offset`, `time_zero`, `deleted`, `isUploaded`.\n",
	]

	con = sqlite3.connect(health_db)
	tables = [
		r[0]
		for r in con.execute(
			"select name from sqlite_master where type='table' and name not like 'sqlite_%' order by name"
		)
	]
	lines.append("\n| table | rows |\n|-------|------|\n")
	for t in tables:
		n = con.execute(f'select count(*) from "{t}"').fetchone()[0]
		if n:
			lines.append(f"| `{t}` | {n} |\n")
	con.close()

	lines.append("\nFiles: `health_metrics.sql` (DDL), `health_metrics.json` (columns + counts).\n")

	manifest = find_register_list_manifest(data_dir)
	if manifest:
		con = sqlite3.connect(manifest)
		sql = con.execute("select sql from sqlite_master where name='manifest'").fetchone()[0]
		con.close()
		lines.append("\n## Manifest cache (device pairing)\n")
		lines.append(f"Example: `{manifest.relative_to(data_dir)}`\n\n```sql\n{sql}\n```\n")

	log_db = data_dir / "MIWDataLog/DataBaserecord.db"
	if log_db.is_file():
		con = sqlite3.connect(log_db)
		sql = con.execute(
			"select sql from sqlite_master where type='table' limit 1"
		).fetchone()[0]
		n = con.execute("select count(*) from DEVICE_LOG").fetchone()[0]
		con.close()
		lines.append("\n## MIWDataLog\n")
		lines.append(f"Path: `{log_db.relative_to(data_dir)}` — `DEVICE_LOG` ({n} rows)\n\n")
		lines.append(f"```sql\n{sql}\n```\n")

	return "".join(lines)


def dump_schemas(data_dir: Path, out_dir: Path) -> None:
	data_dir = data_dir.resolve()
	out_dir = out_dir.resolve()
	out_dir.mkdir(parents=True, exist_ok=True)

	health_db = find_health_db(data_dir)

	(out_dir / "health_metrics.sql").write_text(_health_ddl(health_db), encoding="utf-8")
	(out_dir / "health_metrics.json").write_text(
		json.dumps(_health_json(health_db), indent=2), encoding="utf-8"
	)
	(out_dir / "README.md").write_text(_readme(data_dir, health_db), encoding="utf-8")

	manifest = find_register_list_manifest(data_dir)
	if manifest:
		con = sqlite3.connect(manifest)
		ddl = con.execute("select sql from sqlite_master where name='manifest'").fetchone()[0]
		con.close()
		(out_dir / "manifest.sql").write_text(ddl + ";\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
	p = argparse.ArgumentParser(description="Dump Mi Fitness SQLite schemas from sandbox data.")
	p.add_argument(
		"data_dir",
		nargs="?",
		type=Path,
		default=DATA_COPY,
		help=f"Mi Fitness sandbox copy (default: {DATA_COPY})",
	)
	p.add_argument(
		"-o",
		"--out",
		type=Path,
		default=DATA_EXPORT_SCHEMAS,
		help=f"Output directory (default: {DATA_EXPORT_SCHEMAS})",
	)
	args = p.parse_args(argv)
	try:
		dump_schemas(args.data_dir, args.out)
	except FileNotFoundError as e:
		print(e, file=sys.stderr)
		return 1
	print(f"Wrote schemas to {args.out.resolve()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
