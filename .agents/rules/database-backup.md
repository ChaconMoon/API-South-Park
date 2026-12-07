# Database & Backup Synchronization Rules

Guidelines for maintaining database integrity, local Docker instances, and synchronization with `init.sql` and snapshot backups.

---

## 1. Single Source of Truth

- **`init.sql`** is the baseline seed and schema file for this repository. It is mounted into the local Docker PostgreSQL container at `/docker-entrypoint-initdb.d/init.sql`.
- When new entities, tables, or seed data are added to the application, **`init.sql` MUST be updated** so that new developer environments or fresh Docker instances spin up with complete data.
- Milestone backups and pre-migration snapshots should be stored in `data/backups/` using the format `backup_YYYYMMDD_HHMMSS.sql`.

---

## 2. Standard Dump Flags for Portability

When taking backups via `pg_dump`, always use clean, portable flags so the generated SQL can be loaded seamlessly across different PostgreSQL environments (Docker, Railway, Local):

```bash
pg_dump \
  --clean \
  --if-exists \
  --no-owner \
  --no-acl \
  --quote-all-identifiers \
  --dbname="$DATABASE_URL" \
  > "$BACKUP_FILE"
```

- `--clean --if-exists`: Generates DROP statements with safety checks before CREATE statements.
- `--no-owner --no-acl`: Prevents role permission errors when restoring to different database users (e.g. `southpark` vs Railway generated user).

---

## 3. Data Integrity & Verification Checklist

After taking a backup or applying an update, verify the following core table row counts:

| Table Name | Minimum Expected Records | Notes |
| :--- | :--- | :--- |
| `characters` | >= 540 | Main and minor characters |
| `episodes` | >= 328 | TV show episodes |
| `songs` | >= 85 | Show & concert songs |
| `albums` | >= 6 | Music releases |
| `alter_ego` | >= 100 | Character superhero/villain alter egos |
| `families` | >= 67 | Family groupings |
| `games` | >= 33 | Video games & releases |
| `specials` | >= 7 | Paramount+ specials |
| `chinpokomon` | >= 30 | Chinpokomon collection |

Ensure foreign keys and secondary junction tables (such as `characters_group`) maintain referential integrity.
