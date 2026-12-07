---
name: database-backup-sync
description: >-
  Manage the PostgreSQL database lifecycle, synchronize the local backup file (init.sql),
  generate timestamped SQL snapshots, and restore or reset local Docker database containers.
---

# Database Backup & Synchronization

This skill provides step-by-step procedures and automated scripts to manage local/remote database dumps and synchronize `init.sql` and rolling backup archives.

---

## Workflow 1: Update the Local Backup (`init.sql`)

When changes or additions have been made to the database, update the root `init.sql` seed file so fresh instances have the latest data:

```bash
# Dump from local Docker database:
bash .agents/skills/database-backup-sync/scripts/backup_db.sh --source docker --target init

# Or dump from remote Railway database:
bash .agents/skills/database-backup-sync/scripts/backup_db.sh --source railway --target init
```

---

## Workflow 2: Create a Timestamped Milestone Snapshot

To keep historical snapshots before major migrations or version updates:

```bash
bash .agents/skills/database-backup-sync/scripts/backup_db.sh --source docker --snapshot
```
This saves a clean SQL file to `data/backups/backup_YYYYMMDD_HHMMSS.sql`.

---

## Workflow 3: Restore or Reset Local Docker Database

To reset the local Docker PostgreSQL database using `init.sql`:

```bash
bash .agents/skills/database-backup-sync/scripts/restore_db.sh --file init.sql
```

---

## Workflow 4: Verify Database Data Integrity

Run a row-count audit to confirm all core South Park tables are populated:

```bash
python3 -c '
from src.controller.database_connection import get_database_session
from sqlalchemy import text

session = get_database_session()
tables = ["characters", "episodes", "songs", "albums", "alter_ego", "families", "games", "specials", "chinpokomon"]
for t in tables:
    count = session.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar()
    print(f"Table {t:<15}: {count} records")
session.close()
'
```
