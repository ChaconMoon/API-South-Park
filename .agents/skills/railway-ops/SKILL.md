---
name: railway-ops
description: >-
  Manage the Railway server, check deployment status and logs, configure environment variables,
  and safely apply database updates and migrations to the cloud PostgreSQL database on Railway.
---

# Railway Operations & Cloud Database Management

This skill provides step-by-step procedures and scripts for managing the South Park API deployed on Railway.

---

## Workflow 1: Inspect Server Status & Health

1. **Check Railway CLI Link Status**:
   ```bash
   railway status
   ```
2. **Inspect Live Application Health**:
   ```bash
   bash .agents/skills/railway-ops/scripts/check_status.sh
   # Or explicitly passing the URL:
   bash .agents/skills/railway-ops/scripts/check_status.sh "https://api-south-park-production.up.railway.app"
   ```
   Or query database connection health:
   ```bash
   curl -s "https://api-south-park-production.up.railway.app/api/" | jq .
   ```
3. **Inspect Real-time Deployment Logs**:
   ```bash
   railway logs -n 50
   ```

---

## Workflow 2: Update Railway Environment Variables

1. View current variables:
   ```bash
   railway variables
   ```
2. Set or update a variable:
   ```bash
   railway variables --set "SOUTHPARK_DATABASE_URL=postgresql://..."
   ```

---

## Workflow 3: Safely Apply Cloud Database Updates

> [!CAUTION]
> Never run unverified SQL migrations directly on production without a pre-migration backup!

1. **Take a Pre-Migration Backup**:
   Run the backup script pointing to Railway's PostgreSQL URL:
   ```bash
   bash .agents/skills/database-backup-sync/scripts/backup_db.sh --source railway
   ```
2. **Execute Migration in a Transaction Block**:
   Use the migration runner script which wraps the SQL inside `BEGIN ... COMMIT`:
   ```bash
   bash .agents/skills/railway-ops/scripts/apply_migration.sh path/to/migration.sql
   ```
3. **Verify Deployment Post-Migration**:
   - Check `/api/` to ensure database connection and PostgreSQL version are healthy.
   - Verify sample records from updated tables.
