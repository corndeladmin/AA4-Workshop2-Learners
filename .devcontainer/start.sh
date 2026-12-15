#!/usr/bin/env bash
# Starts the data browser inside the Codespace. Safe to run more than once.
set -e
cd "$(dirname "$0")/.."

# Load the spreadsheet into SQLite (picks up any edits to the xlsx)
python scripts/build_db.py > /tmp/build_db.log 2>&1

# Stop any previous instance, then start Datasette in the background
pkill -f "datasette serve" 2>/dev/null || true
nohup datasette serve \
  --host 0.0.0.0 --port 8001 \
  --metadata metadata.yml \
  --setting default_page_size 50 \
  --setting sql_time_limit_ms 5000 \
  --setting facet_time_limit_ms 1000 \
  --immutable workshop.db \
  > /tmp/datasette.log 2>&1 &

sleep 2
echo ""
echo "Data browser is running on port 8001."
echo "Open the PORTS tab and click the globe icon next to 'Data browser' if it hasn't opened automatically."
