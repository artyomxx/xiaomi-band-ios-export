"""Export Mi Fitness SQLite health data to JSON/CSV."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .export_writers import append_manifest, write_records
from .mi_fitness_db import DAY_TABLES, INTERVAL_TABLES, MiFitnessDb, MetricRow, find_health_db
from .paths import DATA_COPY


@dataclass
class DbExportResult:
	out_dir: Path
	manifest_path: Path
	files: list[Path] = field(default_factory=list)
	daily_summaries: int = 0
	row_counts: dict[str, int] = field(default_factory=dict)


def export_mi_fitness_db(
	db_path: Path,
	out_dir: Path,
	fmt: str = "both",
	sid: str | None = None,
) -> DbExportResult:
	out_dir.mkdir(parents=True, exist_ok=True)
	manifest_path = out_dir / "manifest.jsonl"
	if manifest_path.exists():
		manifest_path.unlink()

	with MiFitnessDb(db_path) as db:
		if sid is None:
			sids = db.list_sids()
			if len(sids) == 1:
				sid = sids[0]
		summaries = build_daily_summaries(db, sid)
		result = DbExportResult(out_dir=out_dir, manifest_path=manifest_path)

		summary_path = _write_daily_summaries(out_dir, summaries, fmt)
		if summary_path:
			result.files.append(summary_path)
			if fmt in ("csv", "both"):
				csv_path = out_dir / "daily_summary.csv"
				if csv_path.exists():
					result.files.append(csv_path)
			result.daily_summaries = len(summaries)
			_log_manifest(
				manifest_path,
				"daily_summary",
				result.daily_summaries,
				str(db_path),
				sid,
			)

		for table in INTERVAL_TABLES:
			n = db.table_row_count(table, sid)
			if not n:
				continue
			rows = [_metric_to_record(r) for r in db.iter_interval_rows(table, sid)]
			paths = write_records(out_dir, table, rows, fmt)
			result.files.extend(paths)
			result.row_counts[table] = len(rows)
			_log_manifest(manifest_path, table, len(rows), str(db_path), sid)

		for table in DAY_TABLES:
			if table == "goal_day":
				continue
			n = db.table_row_count(table, sid)
			if not n:
				continue
			rows = [_metric_to_record(r) for r in db.iter_day_rows(table, sid)]
			paths = write_records(out_dir, f"{table}", rows, fmt)
			result.files.extend(paths)
			result.row_counts[table] = len(rows)
			_log_manifest(manifest_path, table, len(rows), str(db_path), sid)

		goals = [_metric_to_record(r) for r in db.iter_day_rows("goal_day", sid)]
		if goals:
			paths = write_records(out_dir, "goal_day", goals, fmt)
			result.files.extend(paths)
			result.row_counts["goal_day"] = len(goals)
			_log_manifest(manifest_path, "goal_day", len(goals), str(db_path), sid)

		sessions = build_sleep_sessions(db, sid)
		if sessions:
			paths = write_records(out_dir, "sleep_sessions", sessions, fmt)
			result.files.extend(paths)
			result.row_counts["sleep_sessions"] = len(sessions)
			_log_manifest(manifest_path, "sleep_sessions", len(sessions), str(db_path), sid)

		stages = build_sleep_stages(db, sid)
		if stages:
			paths = write_records(out_dir, "sleep_stages", stages, fmt)
			result.files.extend(paths)
			result.row_counts["sleep_stages"] = len(stages)
			_log_manifest(manifest_path, "sleep_stages", len(stages), str(db_path), sid)

		return result


def build_daily_summaries(db: MiFitnessDb, sid: str | None) -> list[dict[str, Any]]:
	by_date: dict[str, dict[str, Any]] = {}

	def ensure(date_key: str, time: int) -> dict[str, Any]:
		if date_key not in by_date:
			by_date[date_key] = {
				"source": "mi_fitness_db",
				"date": date_key,
				"timestamp": datetime.fromtimestamp(time, tz=timezone.utc).isoformat(),
				"sid": sid,
				"extra": {},
			}
		return by_date[date_key]

	for row in db.iter_day_rows("steps_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["steps"] = row.value.get("steps", 0)
		rec["calories"] = row.value.get("calories", 0)
		rec["distance"] = row.value.get("distance", 0)
		rec["steps_goal"] = row.value.get("goal")
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("calories_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["calories_active"] = row.value.get("calories")
		rec["calories_goal"] = row.value.get("goal")
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("heart_rate_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["hr_resting"] = row.value.get("avg_rhr", 0)
		rec["hr_max"] = row.value.get("max_hr", 0)
		rec["hr_min"] = row.value.get("min_hr", 0)
		rec["hr_avg"] = row.value.get("avg_hr", 0)
		rec["extra"]["heart_rate_zones"] = {
			k: row.value.get(k, 0)
			for k in (
				"warm_up_hr_zone_duration",
				"fat_burning_hr_zone_duration",
				"aerobic_hr_zone_duration",
				"anaerobic_hr_zone_duration",
				"extreme_hr_zone_duration",
			)
		}
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("stress_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["stress_avg"] = row.value.get("avg_stress", 0)
		rec["extra"]["stress_min"] = row.value.get("min_stress")
		rec["extra"]["stress_max"] = row.value.get("max_stress")
		rec["extra"]["stress_scale"] = row.value.get("stress_scale")
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("spo2_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["spo2_avg"] = row.value.get("avg_spo2", 0)
		rec["extra"]["spo2_min"] = row.value.get("min_spo2")
		rec["extra"]["spo2_max"] = row.value.get("max_spo2")
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("valid_stand_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["standing"] = row.value.get("count", 0)
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("intensity_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["extra"]["intensity_minutes"] = row.value.get("duration", 0)
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("sleep_day", sid):
		date_key = _sleep_day_date_key(row)
		rec = ensure(date_key, row.time)
		_apply_sleep_day(rec, row.value, row.zone_offset)
		if sid:
			rec["sid"] = sid

	# Fall back to per-session sleep rows when no daily rollup exists for that wake date.
	for row in db.iter_interval_rows("sleep", sid):
		session = _sleep_session_fields(row)
		date_key = session["wake_date"]
		if date_key not in by_date or by_date[date_key].get("sleep_minutes") is None:
			rec = ensure(date_key, row.time)
			_apply_sleep_session(rec, session)
		if sid:
			rec["sid"] = sid

	for row in db.iter_day_rows("goal_day", sid):
		date_key = _date_key(row.time, row.zone_offset)
		rec = ensure(date_key, row.time)
		rec["extra"]["goals"] = row.value.get("goal_items", [])

	_fill_defaults(by_date)
	return [by_date[k] for k in sorted(by_date)]


def _fill_defaults(by_date: dict[str, dict[str, Any]]) -> None:
	defaults = {
		"steps": 0,
		"calories": 0,
		"distance": 0,
		"hr_resting": 0,
		"hr_max": 0,
		"hr_min": 0,
		"hr_avg": 0,
		"stress_avg": 0,
		"spo2_avg": 0,
		"standing": 0,
		"sleep_minutes": None,
	}
	for rec in by_date.values():
		for k, v in defaults.items():
			rec.setdefault(k, v)


def _date_key(time: int, zone_offset: int) -> str:
	# Mi Fitness day buckets use local-midnight unix timestamps.
	local = datetime.fromtimestamp(time + zone_offset, tz=timezone.utc)
	return local.date().isoformat()


SLEEP_STATE_LABELS = {
	1: "awake",
	2: "light",
	3: "deep",
	4: "rem",
	5: "awake_in_bed",
}


def _ts_iso(ts: int | None, zone_offset: int = 0) -> str | None:
	if ts is None:
		return None
	# Day-bucket timestamps in Mi Fitness are stored with a zone shift; event
	# timestamps (bedtime, wake) are plain unix epochs — pass zone_offset=0.
	return datetime.fromtimestamp(ts + zone_offset, tz=timezone.utc).isoformat()


def _segment_zone_offset(segment: dict[str, Any], fallback: int = 0) -> int:
	tz = segment.get("timezone")
	if tz is not None:
		return int(tz) * 900
	return fallback


def _sleep_day_date_key(row: MetricRow) -> str:
	segments = row.value.get("segment_details") or []
	if segments:
		wake = segments[0].get("wake_up_time")
		if wake:
			zone = _segment_zone_offset(segments[0], row.zone_offset)
			return _date_key(wake, zone)
	return _date_key(row.time, row.zone_offset)


def _apply_sleep_day(rec: dict[str, Any], value: dict[str, Any], zone_offset: int) -> None:
	rec["sleep_minutes"] = value.get("total_duration")
	rec["sleep_deep_minutes"] = value.get("sleep_deep_duration")
	rec["sleep_light_minutes"] = value.get("sleep_light_duration")
	rec["sleep_rem_minutes"] = value.get("sleep_rem_duration")
	rec["sleep_awake_minutes"] = value.get("sleep_awake_duration")
	rec["sleep_score"] = value.get("sleep_score")
	rec["sleep_hr_avg"] = value.get("avg_hr")
	rec["sleep_hr_min"] = value.get("min_hr")
	rec["sleep_hr_max"] = value.get("max_hr")
	rec["sleep_awake_count"] = value.get("awake_count")
	segments = value.get("segment_details") or []
	if segments:
		seg = segments[0]
		rec["sleep_bedtime_iso"] = _ts_iso(seg.get("bedtime"))
		rec["sleep_wake_iso"] = _ts_iso(seg.get("wake_up_time"))
	rec["extra"]["sleep"] = {
		"total_duration": value.get("total_duration"),
		"sleep_deep_duration": value.get("sleep_deep_duration"),
		"sleep_light_duration": value.get("sleep_light_duration"),
		"sleep_rem_duration": value.get("sleep_rem_duration"),
		"sleep_awake_duration": value.get("sleep_awake_duration"),
		"sleep_score": value.get("sleep_score"),
		"segment_details": segments,
	}


def _sleep_session_fields(row: MetricRow) -> dict[str, Any]:
	v = row.value
	bedtime = v.get("bedtime") or v.get("device_bedtime") or v.get("bed_timestamp")
	wake = v.get("wake_up_time") or v.get("device_wake_up_time") or row.time
	zone = row.zone_offset
	return {
		"sid": row.sid,
		"wake_time": wake,
		"wake_time_iso": _ts_iso(wake),
		"wake_date": _date_key(wake, zone),
		"bedtime": bedtime,
		"bedtime_iso": _ts_iso(bedtime) if bedtime else None,
		"duration_minutes": v.get("duration"),
		"deep_minutes": v.get("sleep_deep_duration"),
		"light_minutes": v.get("sleep_light_duration"),
		"rem_minutes": v.get("sleep_rem_duration"),
		"awake_minutes": v.get("sleep_awake_duration"),
		"sleep_score": v.get("sleep_score"),
		"hr_avg": v.get("avg_hr"),
		"hr_min": v.get("min_hr"),
		"hr_max": v.get("max_hr"),
		"awake_count": v.get("awake_count"),
		"stage_count": len(v.get("items") or []),
		"zone_offset": zone,
	}


def _apply_sleep_session(rec: dict[str, Any], session: dict[str, Any]) -> None:
	rec.setdefault("sleep_minutes", session.get("duration_minutes"))
	rec.setdefault("sleep_deep_minutes", session.get("deep_minutes"))
	rec.setdefault("sleep_light_minutes", session.get("light_minutes"))
	rec.setdefault("sleep_rem_minutes", session.get("rem_minutes"))
	rec.setdefault("sleep_awake_minutes", session.get("awake_minutes"))
	rec.setdefault("sleep_score", session.get("sleep_score"))
	rec.setdefault("sleep_hr_avg", session.get("hr_avg"))
	rec.setdefault("sleep_hr_min", session.get("hr_min"))
	rec.setdefault("sleep_hr_max", session.get("hr_max"))
	rec.setdefault("sleep_awake_count", session.get("awake_count"))
	rec.setdefault("sleep_bedtime_iso", session.get("bedtime_iso"))
	rec.setdefault("sleep_wake_iso", session.get("wake_time_iso"))


def build_sleep_sessions(db: MiFitnessDb, sid: str | None) -> list[dict[str, Any]]:
	return [_sleep_session_fields(row) for row in db.iter_interval_rows("sleep", sid)]


def build_sleep_stages(db: MiFitnessDb, sid: str | None) -> list[dict[str, Any]]:
	stages: list[dict[str, Any]] = []
	for row in db.iter_interval_rows("sleep", sid):
		session = _sleep_session_fields(row)
		for i, item in enumerate(row.value.get("items") or []):
			start = item.get("start_time")
			end = item.get("end_time")
			state = item.get("state")
			duration = (end - start) // 60 if start and end else None
			stages.append({
				"sid": row.sid,
				"wake_time": session["wake_time"],
				"wake_date": session["wake_date"],
				"stage_index": i,
				"state": state,
				"state_label": SLEEP_STATE_LABELS.get(state, f"unknown_{state}"),
				"start_time": start,
				"end_time": end,
				"start_iso": _ts_iso(start),
				"end_iso": _ts_iso(end),
				"duration_minutes": duration,
			})
	return stages


def _metric_to_record(row: MetricRow) -> dict[str, Any]:
	rec: dict[str, Any] = {
		"sid": row.sid,
		"key": row.key,
		"time": row.time,
		"time_iso": row.time_iso(),
		"zone_offset": row.zone_offset,
		"time_zero": row.time_zero,
	}
	if row.tag:
		rec["tag"] = row.tag
	for k, v in row.value.items():
		if k in rec:
			rec[f"value_{k}"] = v
		else:
			rec[k] = _json_safe(v)
	return rec


def _json_safe(value: Any) -> Any:
	if isinstance(value, (dict, list)):
		return value
	return value


def _write_daily_summaries(
	out_dir: Path, summaries: list[dict[str, Any]], fmt: str
) -> Path | None:
	if not summaries:
		return None
	paths = write_records(out_dir, "daily_summary", summaries, fmt)
	return paths[0] if paths else None


def _log_manifest(
	manifest_path: Path,
	kind: str,
	row_count: int,
	db_path: str,
	sid: str | None,
) -> None:
	append_manifest(
		manifest_path,
		{
			"source": "mi_fitness_db",
			"kind": kind,
			"rows": row_count,
			"db": db_path,
			"sid": sid,
		},
	)


def resolve_db_path(data_dir: Path | None, db_path: Path | None) -> Path:
	if db_path:
		path = db_path.expanduser().resolve()
		if not path.is_file():
			raise FileNotFoundError(f"Database not found: {path}")
		return path
	if data_dir is None:
		data_dir = DATA_COPY
	data_dir = data_dir.expanduser().resolve()
	return find_health_db(data_dir)
