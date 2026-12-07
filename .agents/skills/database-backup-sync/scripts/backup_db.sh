#!/usr/bin/env bash
# Database backup script for South Park API
# Dumps PostgreSQL from Docker or Railway to init.sql and/or timestamped snapshots.
set -euo pipefail

SOURCE="docker"
TARGET="init"
CONTAINER_NAME="southpark_api-db-1"
DB_USER="southpark"
DB_NAME="southpark_api"
OUTPUT_DIR="data/backups"

while [[ $# -gt 0 ]]; do
  case $1 in
    --source)
      SOURCE="$2"
      shift 2
      ;;
    --target)
      TARGET="$2"
      shift 2
      ;;
    --snapshot)
      TARGET="snapshot"
      shift
      ;;
    --container)
      CONTAINER_NAME="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: $0 [--source docker|railway] [--target init|snapshot|both]"
      echo "  --source docker     Dump from local Docker container (default: southpark_api-db-1)"
      echo "  --source railway    Dump from remote PostgreSQL via SOUTHPARK_DATABASE_URL"
      echo "  --target init       Update ./init.sql (default)"
      echo "  --target snapshot   Save to data/backups/backup_YYYYMMDD_HHMMSS.sql"
      echo "  --target both       Update ./init.sql AND save a timestamped snapshot"
      exit 0
      ;;
    *)
      echo "Unknown argument: $1"
      exit 1
      ;;
  esac
done

mkdir -p "$OUTPUT_DIR"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
TEMP_DUMP="/tmp/sp_dump_${TIMESTAMP}.sql"

echo "[INFO] Dumping database from source: $SOURCE..."

if [[ "$SOURCE" == "docker" ]]; then
  # Check if container is running
  if ! docker ps --format '{{.Names}}' | grep -q "$CONTAINER_NAME"; then
    # Try alternative compose container name format
    ALT_CONTAINER=$(docker ps --format '{{.Names}}' | grep -E "db.*southpark|southpark.*db" | head -n 1 || true)
    if [[ -n "$ALT_CONTAINER" ]]; then
      CONTAINER_NAME="$ALT_CONTAINER"
    else
      echo "[ERROR] Docker container '$CONTAINER_NAME' is not running."
      echo "Start it with: docker-compose up -d db"
      exit 1
    fi
  fi
  docker exec -t "$CONTAINER_NAME" pg_dump -U "$DB_USER" "$DB_NAME" \
    --clean --if-exists --no-owner --no-acl > "$TEMP_DUMP"
elif [[ "$SOURCE" == "railway" || "$SOURCE" == "url" ]]; then
  if [[ -f .env ]]; then
    export $(grep -v '^#' .env | xargs -d '\n' 2>/dev/null || true)
  fi
  DB_URL="${SOUTHPARK_DATABASE_URL:-}"
  if [[ -z "$DB_URL" || "$DB_URL" == *"YOUR POSTGRESQL DATABASE URL"* ]]; then
    echo "[ERROR] SOUTHPARK_DATABASE_URL is not set or contains placeholder text."
    exit 1
  fi
  pg_dump "$DB_URL" --clean --if-exists --no-owner --no-acl > "$TEMP_DUMP"
else
  echo "[ERROR] Invalid source: $SOURCE. Use 'docker' or 'railway'."
  exit 1
fi

# Verify dump file is non-empty
if [[ ! -s "$TEMP_DUMP" ]]; then
  echo "[ERROR] Dump resulted in an empty file."
  rm -f "$TEMP_DUMP"
  exit 1
fi

DUMP_SIZE=$(du -h "$TEMP_DUMP" | cut -f1)
echo "[INFO] Backup successfully captured (Size: $DUMP_SIZE)."

if [[ "$TARGET" == "init" || "$TARGET" == "both" ]]; then
  cp "$TEMP_DUMP" "./init.sql"
  echo "[OK] Updated ./init.sql"
fi

if [[ "$TARGET" == "snapshot" || "$TARGET" == "both" ]]; then
  SNAPSHOT_PATH="${OUTPUT_DIR}/backup_${TIMESTAMP}.sql"
  cp "$TEMP_DUMP" "$SNAPSHOT_PATH"
  echo "[OK] Created snapshot at $SNAPSHOT_PATH"
fi

rm -f "$TEMP_DUMP"
echo "[SUCCESS] Backup operation completed."
