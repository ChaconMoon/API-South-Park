#!/usr/bin/env bash
# Check deployment and database status for South Park API on Railway
set -euo pipefail

TARGET_URL="${1:-https://api-south-park-production.up.railway.app}"
# Strip trailing slash if present
TARGET_URL="${TARGET_URL%/}"

echo "[INFO] Testing API & Database health at ${TARGET_URL}/api/..."
STATUS_CODE=$(curl -s --max-time 30 -o /tmp/health_response.json -w "%{http_code}" "${TARGET_URL}/api/" || echo "000")
# In case curl wrote 000 and subshell also appended
STATUS_CODE=$(echo "$STATUS_CODE" | grep -oE '[0-9]{3}' | tail -n 1)

if [[ "$STATUS_CODE" == "200" ]]; then
  echo "[OK] API and Database status check passed (HTTP 200):"
  cat /tmp/health_response.json
  echo ""
else
  echo "[ERROR] Health check failed with status code: $STATUS_CODE"
  cat /tmp/health_response.json 2>/dev/null || true
  echo ""
  exit 1
fi

echo "[INFO] Probing sample data endpoint at ${TARGET_URL}/api/characters/random..."
CHAR_STATUS=$(curl -s --max-time 30 -o /tmp/char_response.json -w "%{http_code}" "${TARGET_URL}/api/characters/random" || echo "000")
CHAR_STATUS=$(echo "$CHAR_STATUS" | grep -oE '[0-9]{3}' | tail -n 1)

if [[ "$CHAR_STATUS" == "200" ]]; then
  echo "[OK] Characters API is serving data successfully:"
  python3 -m json.tool /tmp/char_response.json | head -n 15
else
  echo "[WARN] Characters API returned status code: $CHAR_STATUS"
fi
