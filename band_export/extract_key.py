"""Extract BLE auth keys from Mi Fitness iOS app sandbox data."""

from __future__ import annotations

import argparse
import json
import plistlib
import re
import sqlite3
import sys
from pathlib import Path

from .paths import DATA_COPY


def _resolve(val, objects):
	if isinstance(val, plistlib.UID):
		v = objects[val.data]
		if v == "$null":
			return None
		return _resolve(v, objects)
	if isinstance(val, dict):
		if "NS.objects" in val:
			return [_resolve(x, objects) for x in val["NS.objects"]]
		if "$class" in val:
			return {k: _resolve(v, objects) for k, v in val.items() if k != "$class"}
		return {k: _resolve(v, objects) for k, v in val.items()}
	if isinstance(val, list):
		return [_resolve(x, objects) for x in val]
	return val


def _unwrap_container(node):
	while isinstance(node, dict):
		if "NS.objects" in node:
			return node["NS.objects"]
		if "list" in node and len(node) == 1:
			node = node["list"]
			continue
		if "root" in node and len(node) == 1:
			node = node["root"]
			continue
		break
	return node


def _device_list(root: dict) -> list[dict]:
	top = _unwrap_container(_resolve(root["$top"], root["$objects"]))
	if not isinstance(top, list):
		return []
	return [d for d in top if isinstance(d, dict)]


def _load_register_list(manifest: Path) -> list[dict]:
	blob = sqlite3.connect(manifest).execute(
		"select inline_data from manifest where key='registerList_de'"
	).fetchone()
	if not blob or not blob[0]:
		return []
	if blob[0][:6] != b"bplist":
		return []
	root = plistlib.loads(blob[0])
	return _device_list(root)


def _normalize_device(raw: dict) -> dict:
	name = str(raw.get("name") or "").strip()
	key = raw.get("encryptKey") or raw.get("encrypt_key")
	if isinstance(key, str):
		key = key.strip().lower().removeprefix("0x")
	return {
		"name": name,
		"did": raw.get("did"),
		"model": raw.get("model"),
		"mac": raw.get("mac") or raw.get("randomMac"),
		"encrypt_key": key,
		"huami_ble_uuid": raw.get("huamiBleUUID"),
		"peripheral_id": raw.get("peripheralID"),
		"sn": raw.get("sn"),
		"version": raw.get("version"),
		"source": raw.get("_source"),
	}


def find_devices(data_dir: Path) -> list[dict]:
	devices: list[dict] = []
	seen: set[str] = set()
	for manifest in sorted(data_dir.rglob("VirtualDevice_registerList/manifest.sqlite")):
		for raw in _load_register_list(manifest):
			raw["_source"] = str(manifest.relative_to(data_dir))
			dev = _normalize_device(raw)
			key = dev.get("encrypt_key")
			if not key or not re.fullmatch(r"[0-9a-f]{32}", key):
				continue
			dedupe = f"{dev.get('did')}:{key}"
			if dedupe in seen:
				continue
			seen.add(dedupe)
			devices.append(dev)
	return devices


def build_parser() -> argparse.ArgumentParser:
	p = argparse.ArgumentParser(
		prog="band-extract-key",
		description=(
			"Extract Xiaomi band auth keys from Mi Fitness iOS sandbox data. "
			"The key is needed for Gadgetbridge and similar tools — not for sandbox export."
		),
	)
	p.add_argument(
		"data_dir",
		nargs="?",
		type=Path,
		default=DATA_COPY,
		help=f"Mi Fitness sandbox copy (default: {DATA_COPY})",
	)
	p.add_argument("--json", action="store_true", help="Print JSON instead of text")
	p.add_argument(
		"-o",
		"--out",
		type=Path,
		help="Write first matching auth key to a file (e.g. for Gadgetbridge)",
	)
	return p


def main(argv: list[str] | None = None) -> int:
	args = build_parser().parse_args(argv)
	data_dir = args.data_dir.expanduser().resolve()
	if not data_dir.is_dir():
		print(f"Not a directory: {data_dir}", file=sys.stderr)
		return 1

	devices = find_devices(data_dir)
	if not devices:
		print(f"No auth keys found under {data_dir}", file=sys.stderr)
		return 1

	if args.json:
		print(json.dumps(devices, indent=2))
	else:
		for i, dev in enumerate(devices):
			if i:
				print()
			print(f"Device: {dev['name'] or '(unnamed)'}")
			for label, key in (
				("DID", "did"),
				("Model", "model"),
				("MAC", "mac"),
				("Auth key", "encrypt_key"),
				("BLE UUID", "huami_ble_uuid"),
				("Source", "source"),
			):
				val = dev.get(key)
				if val:
					print(f"  {label}: {val}")

	if args.out:
		args.out.write_text(devices[0]["encrypt_key"] + "\n", encoding="utf-8")
		if not args.json:
			print(f"\nWrote key to {args.out.resolve()}")

	return 0


if __name__ == "__main__":
	raise SystemExit(main())
