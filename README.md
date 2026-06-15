# band-export

Export fitness data from **Xiaomi Smart Band** by reading the **Mi Fitness iOS app sandbox** — no band connection required.

Tested with Smart Band 10 on macOS, Python 3.11+. Stdlib only.

## What it does

1. **Sandbox export** — copy the Mi Fitness folder from iPhone → JSON/CSV (steps, sleep, HR, SpO₂, stress, daily summaries, …)
2. **Auth key extraction** — pull the 32-hex `encryptKey` from the same sandbox for use in **Gadgetbridge** and other companion tools

Sandbox export does **not** need the auth key. Key extraction is optional, for when you want to pair elsewhere.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

# Zip Mi Fitness from iPhone Files app → unzip into data/copy/  (see below)
./export-from-sandbox.sh
```

Output: **`data/export/`** (`daily_summary.csv`, `sleep_sessions.csv`, `steps.csv`, …).

## iOS: get your Mi Fitness data

### On iPhone

1. Open **Files**
2. Tap **Browse** (bottom-right)
3. Under **On My iPhone**, open **Mi Fitness**
4. Long-press the folder → **Compress**
5. Transfer the zip file to any computer however you like (e.g. AirDrop it to your Mac)

### On your computer

1. Unzip
2. Copy the **contents** into `data/copy/`

You should see paths like:

```
data/copy/
  DataBase/<your_user_id>/de/<your_user_id>.db
  MHWCahe/<your_user_id>/...
```

`<your_user_id>` is your Xiaomi account id (numeric) — everyone’s differs. Tools auto-detect the health DB; no renaming needed.

### Verify

```bash
band-dump-schemas
band-export-from-sandbox -v
```

## Auth key (for Gadgetbridge & co.)

Xiaomi bands use a **16-byte pairing secret** (32 hex chars), created when you activate the band in Mi Fitness. Gadgetbridge calls this the *auth key*; Mi Fitness stores it as `encryptKey` in local caches.

**On iOS, this sandbox copy is the practical way to recover that key** after pairing — it is not shown in the app UI and cannot be read from the watch without already knowing it.

```bash
band-extract-key
band-extract-key -o data/export/auth.key
```

Example output:

```
Device: Xiaomi Smart Band 10
  MAC: 04:34:C3:A6:56:30
  Auth key: ef913ad0b5231169a619676093966c3d
```

Use with **Gadgetbridge** (Android), **BlueGadgetbridge**, or any tool that accepts a Xiaomi auth key. Band 10 on Gadgetbridge uses **Bluetooth Classic (SPP)** on Android — not something this project implements.

**Security:** treat `auth.key` like a password. Never commit or share it. **Unpairing in Mi Fitness invalidates the key** — you would need to pair again and copy a fresh sandbox.

## Commands

| Command | Purpose |
|---------|---------|
| `band-export-from-sandbox` | SQLite → JSON/CSV in `data/export/` |
| `band-extract-key` | Read `encryptKey` from manifest caches |
| `band-dump-schemas` | Dump table DDL + row counts → `data/export/schemas/` |

Shell wrapper: `./export-from-sandbox.sh`

```bash
band-export-from-sandbox
band-export-from-sandbox --format json
band-extract-key -o data/export/auth.key
band-dump-schemas
```

## Export files

| File | Contents |
|------|----------|
| `daily_summary.csv` | Per-day steps, calories, HR, sleep, stress, SpO₂ |
| `sleep_sessions.csv` | One row per night |
| `sleep_stages.csv` | Hypnogram segments |
| `steps.csv`, `heart_rate.csv`, … | Interval data from SQLite |
| `manifest.jsonl` | Export metadata |

Sleep is keyed to **wake-up date** (Mi Fitness convention).

## Repo layout

```
band-export/
  band_export/              Python package
  schemas/                  Generic SQL reference (no personal data)
  data/
    README.md
    copy/                   ← iPhone dump (gitignored)
    export/                 ← generated output (gitignored)
  export-from-sandbox.sh
```

## How it works

Mi Fitness stores synced metrics in `DataBase/<user_id>/de/<user_id>.db` with JSON `value` columns. This project reads those directly.

Pairing secrets live in `MHWCahe/*/VirtualDevice_registerList/manifest.sqlite` as binary plists (`registerList_de` → `encryptKey`).

## License — MIT

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
