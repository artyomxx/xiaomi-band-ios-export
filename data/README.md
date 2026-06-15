# Your data (not committed)

Personal Mi Fitness files live here. Nothing under `copy/` or `export/` is tracked by git.

## Layout

```
data/
  copy/          ← Mi Fitness folder from iPhone Files app
  export/        ← JSON/CSV exports, auth keys, schema dumps
    schemas/     ← optional: band-dump-schemas output
```

## `data/copy/`

1. Files → Browse → **On My iPhone** → **Mi Fitness**
2. Compress → AirDrop to Mac → unzip into `data/copy/`

See [README](../README.md) for details.

## `data/export/`

| Tool | Output |
|------|--------|
| `./export-from-sandbox.sh` | `data/export/*.csv`, `*.json` |
| `band-extract-key -o …` | `data/export/auth.key` (for Gadgetbridge, etc.) |
| `band-dump-schemas` | `data/export/schemas/` |

Safe to delete and regenerate.
