#!/usr/bin/env bash
# Database restore script for South Park API
# Restores a SQL dump file into the local Docker PostgreSQL container.
set -euo pipefail

BACKUP_FILE="${1:-init.sql}"
CONTAINER_NAME="southpark_api-db-1"
DB_USER="southpark"
DB_NAME="southpark_api"

if [[ ! -f "$BACKUP_FILE" ]]; then
  echo "[ERROR] Backup file '$BACKUP_FILE' not found."
  exit 1
fi

echo "[INFO] Restoring database from '$BACKUP_FILE' into container '$CONTAINER_NAME'..."

if ! docker ps --format '{{.Names}}' | grep -q "$CONTAINER_NAME"; then
  ALT_CONTAINER=$(docker ps --format '{{.Names}}' | grep -E "db.*southpark|southpark.*db" | head -n 1 || true)
  if [[ -n "$ALT_CONTAINER" ]]; then
    CONTAINER_NAME="$ALT_CONTAINER"
  else
    echo "[ERROR] Docker container '$CONTAINER_NAME' is not running."
    echo "Start it with: docker-compose up -d db"
    exit 1
  fi
fi

docker exec -i "$CONTAINER_NAME" psql -U "$DB_USER" -d "$DB_NAME" < "$BACKUP_FILE"

echo "[SUCCESS] Database restored successfully from '$BACKUP_FILE'."
