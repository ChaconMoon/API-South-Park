# Railway Production Environment Rules

Guidelines and safety protocols for managing the South Park API deployed on Railway.

---

## 1. Environment Configuration

- **Database Connection**: Railway injects `SOUTHPARK_DATABASE_URL` (or `DATABASE_URL` / `DATABASE_PUBLIC_URL`).
  - Production connection strings should enforce SSL: `?sslmode=require`.
  - In `src/controller/database_connection.py`, ensure connection pooling handles reconnections cleanly with `pool_pre_ping=True` and `pool_recycle=3600`.
- **Port Binding**: Railway dynamically assigns the HTTP port using the `$PORT` environment variable. The Docker container binds to `$PORT` (falling back to 8000).
- **Environment Variables**: Never commit secrets, tokens, or live production credentials into Git or log files. Use Railway's variable dashboard or CLI `railway variables`.

---

## 2. Production Database Safety Protocols

Operating on the Railway PostgreSQL database requires strict guardrails:

> [!CAUTION]
> **Zero Unverified DDL**: Never execute `DROP TABLE`, `DROP COLUMN`, or `TRUNCATE` directly against the Railway production database without:
> 1. An explicit pre-migration backup saved locally or in cloud storage.
> 2. Validating the SQL in a transaction block (`BEGIN ... COMMIT;`) on a staging or local database first.

### Safe Migration Workflow
1. **Pre-flight Backup**: Always execute a backup using `backup_db.sh` or `pg_dump` targeting the remote URL before applying any schema modification.
2. **Transaction Scoping**: Wrap all DDL / DML operations in explicit transactions:
   ```sql
   BEGIN;
   -- your migration DDL / INSERT statements here
   COMMIT;
   ```
3. **Rollback Plan**: Prepare and verify an inverse rollback script prior to running the migration.
4. **Post-Migration Verification**: Query `/api/` (at `https://api-south-park-production.up.railway.app/api/`) and sample affected endpoints to ensure the running API container functions without errors.

---

## 3. Server Monitoring & Logs

- When debugging server anomalies or deployment failures:
  - Check Railway build and deploy logs using `railway logs`.
  - Inspect health check endpoints:
    - `/api/` -> checks database connectivity and reports PostgreSQL version.
    - `/api/docs` -> verifies OpenAPI schema generation.
- If deployment fails due to container exit codes:
  - Verify that dependencies in `pyproject.toml` and `poetry.lock` build cleanly in Python 3.13-slim.
  - Verify that no hardcoded local IP addresses or localhost assumptions are present in production code.
