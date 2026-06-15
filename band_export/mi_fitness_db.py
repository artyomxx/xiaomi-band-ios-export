"""Read Mi Fitness health metrics from iOS sandbox SQLite."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


INTERVAL_TABLES = (
	"steps",
	"calories",
	"heart_rate",
	"sleep",
	"stress",
	"spo2",
	"intensity",
	"valid_stand",
	"vitality",
)

DAY_TABLES = (
	"steps_day",
	"calories_day",
	"heart_rate_day",
	"sleep_day",
	"stress_day",
	"spo2_day",
	"intensity_day",
	"valid_stand_day",
	"goal_day",
)


@dataclass
class MetricRow:
	sid: str
	key: str
	time: int
	value: dict[str, Any]
	zone_offset: int
	time_zero: int
	tag: str | None = None

	def time_iso(self) -> str:
		return datetime.fromtimestamp(self.time, tz=timezone.utc).isoformat()


def find_health_db(data_dir: Path) -> Path:
	data_dir = data_dir.resolve()
	candidates = list(data_dir.glob("DataBase/*/de/*.db"))
	if not candidates:
		raise FileNotFoundError(
			f"No health DB under {data_dir}/DataBase/<user_id>/de/*.db — "
			"copy your Mi Fitness sandbox into data/copy/"
		)

	best = max(candidates, key=_score_db)
	return best


def find_register_list_manifest(data_dir: Path) -> Path | None:
	data_dir = data_dir.resolve()
	matches = list(data_dir.glob("MHWCahe/*/VirtualDevice_registerList/manifest.sqlite"))
	if not matches:
		return None
	return max(matches, key=lambda p: p.stat().st_size)


def _score_db(path: Path) -> int:
	try:
		con = sqlite3.connect(path)
		n = con.execute(
			"select count(*) from sqlite_master where type='table' and name='steps'"
		).fetchone()[0]
		if not n:
			con.close()
			return 0
		rows = con.execute('select count(*) from steps').fetchone()[0]
		con.close()
		return rows
	except sqlite3.Error:
		return 0


class MiFitnessDb:
	def __init__(self, db_path: Path) -> None:
		self.db_path = db_path.resolve()
		self._con = sqlite3.connect(self.db_path)
		self._con.row_factory = sqlite3.Row

	def close(self) -> None:
		self._con.close()

	def __enter__(self) -> MiFitnessDb:
		return self

	def __exit__(self, *_) -> None:
		self.close()

	def list_sids(self) -> list[str]:
		rows = self._con.execute(
			"select distinct sid from steps order by sid"
		).fetchall()
		return [r[0] for r in rows]

	def iter_interval_rows(self, table: str, sid: str | None = None) -> Iterator[MetricRow]:
		has_tag = _table_has_column(self._con, table, "tag")
		cols = "sid, key, time, value, zone_offset, time_zero"
		if has_tag:
			cols += ", tag"
		query = f'select {cols} from "{table}" where deleted=0'
		params: tuple[Any, ...] = ()
		if sid:
			query += " and sid=?"
			params = (sid,)
		query += " order by time, key"
		for row in self._con.execute(query, params):
			yield _row_to_metric(row, has_tag)

	def iter_day_rows(self, table: str, sid: str | None = None) -> Iterator[MetricRow]:
		has_tag = _table_has_column(self._con, table, "tag")
		cols = "sid, key, time, value, zone_offset, time_zero"
		if has_tag:
			cols += ", tag"
		query = f'select {cols} from "{table}" where deleted=0'
		params: list[Any] = []
		if sid:
			query += " and (sid=? or sid='default')"
			params.append(sid)
		query += " order by time"
		for row in self._con.execute(query, params):
			yield _row_to_metric(row, has_tag)

	def table_row_count(self, table: str, sid: str | None = None) -> int:
		if table in DAY_TABLES and sid:
			return self._con.execute(
				f'select count(*) from "{table}" where deleted=0 and (sid=? or sid=\'default\')',
				(sid,),
			).fetchone()[0]
		if sid:
			return self._con.execute(
				f'select count(*) from "{table}" where sid=? and deleted=0', (sid,)
			).fetchone()[0]
		return self._con.execute(
			f'select count(*) from "{table}" where deleted=0'
		).fetchone()[0]

	def tables_with_data(self, sid: str | None = None) -> dict[str, int]:
		counts: dict[str, int] = {}
		for table in (*INTERVAL_TABLES, *DAY_TABLES):
			if not _table_exists(self._con, table):
				continue
			n = self.table_row_count(table, sid)
			if n:
				counts[table] = n
		return counts


def _table_exists(con: sqlite3.Connection, table: str) -> bool:
	return bool(
		con.execute(
			"select 1 from sqlite_master where type='table' and name=?",
			(table,),
		).fetchone()
	)


def _table_has_column(con: sqlite3.Connection, table: str, column: str) -> bool:
	rows = con.execute(f'pragma table_info("{table}")').fetchall()
	return any(r[1] == column for r in rows)


def _row_to_metric(row: sqlite3.Row, has_tag: bool) -> MetricRow:
	raw = row["value"]
	try:
		value = json.loads(raw) if isinstance(raw, str) else raw
	except json.JSONDecodeError:
		value = {"_raw": raw}
	if not isinstance(value, dict):
		value = {"_value": value}
	return MetricRow(
		sid=row["sid"],
		key=row["key"],
		time=row["time"],
		value=value,
		zone_offset=row["zone_offset"],
		time_zero=row["time_zero"],
		tag=row["tag"] if has_tag else None,
	)
