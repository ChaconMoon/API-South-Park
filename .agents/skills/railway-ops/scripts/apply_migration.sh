#!/usr/bin/env bash
# Safely apply a SQL migration script to Railway PostgreSQL within a transaction
set -euo pipefail

MIGRATION_FILE="${1:-}"

if [[ -z "$MIGRATION_FILE" || ! -f "$MIGRATION_FILE" ]]; then
  echo "Usage: $0 <path_to_migration_file.sql>"
  exit 1
fi

# Load environment variable if present
if [[ -f .env ]]; then
  export $(grep -v '^#' .env | xargs -d '\n' 2>/dev/null || true)
fi

DB_URL="${SOUTHPARK_DATABASE_URL:-}"

if [[ -z "$DB_URL" || "$DB_URL" == *"YOUR POSTGRESQL DATABASE URL"* ]]; then
  echo "[ERROR] SOUTHPARK_DATABASE_URL is not configured with a valid connection string."
  echo "Please export SOUTHPARK_DATABASE_URL or set it in your .env file."
  exit 1
fi

echo "[INFO] Preparing to apply migration: $MIGRATION_FILE"
echo "[INFO] Running inside a transaction block (BEGIN ... COMMIT)..."

psql "$DB_URL" <<EOF
\set ON_ERROR_STOP on
BEGIN;
\i $MIGRATION_FILE
COMMIT;
EOF

echo "[OK] Migration applied successfully to database."
