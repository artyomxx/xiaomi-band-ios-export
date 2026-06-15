# Mi Fitness SQLite schemas (reference)

Generic structure of Mi Fitness iOS sandbox databases. **No personal data** — for your row counts and DDL snapshot, run:

```bash
band-dump-schemas data/copy -o data/export/schemas
```

## Health metrics database

Path in your copy:

```
data/copy/DataBase/<user_id>/de/<user_id>.db
```

`<user_id>` is your Xiaomi account id (numeric string). The filename matches the parent folder name.

### Typical metric table

Most tables share this shape:

```sql
CREATE TABLE steps(
  sid TEXT NOT NULL,
  key TEXT NOT NULL,
  time INTEGER NOT NULL,
  value TEXT NOT NULL,          -- JSON payload
  zone_offset INTEGER NOT NULL,
  time_zero INTEGER NOT NULL,
  zone_name TEXT,
  deleted INTEGER DEFAULT 0,
  isUploaded INTEGER DEFAULT 0,
  PRIMARY KEY (sid, key, time) ON CONFLICT REPLACE
);
```

- `sid` — device id for interval tables (e.g. band serial id), or `default` for some `*_day` rollups
- `key` — metric subtype (`steps`, `single_heart_rate`, `sleep`, …)
- `time` — Unix timestamp (day buckets use local-midnight encoding)
- `value` — JSON blob with the actual readings

### Tables with data (varies by usage)

| Table | Typical content |
|-------|-----------------|
| `steps`, `calories` | Per-interval activity |
| `heart_rate` | BPM readings |
| `sleep` | Full nights + hypnogram `items[]` |
| `stress`, `spo2`, `intensity`, `valid_stand` | Wellness metrics |
| `*_day` | Daily rollups (`tag` = `daily_report`) |
| `MIWDBSportTable` | Workouts (often empty) |

See `health_metrics.sql` for full DDL of all tables (from a reference schema).

## Manifest cache (NSCache)

Path pattern:

```
data/copy/MHWCahe/<user_id>/VirtualDevice_registerList/manifest.sqlite
```

```sql
CREATE TABLE manifest (
  key text,
  filename text,
  size integer,
  inline_data blob,
  modification_time integer,
  last_access_time integer,
  extended_data blob,
  primary key(key)
);
```

The `registerList_de` blob is a binary plist containing `encryptKey` (32 hex chars) for BLE pairing.

## MIWDataLog

```
data/copy/MIWDataLog/DataBaserecord.db
```

Table `DEVICE_LOG` — app/device event log (optional).
