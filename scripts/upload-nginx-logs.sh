#!/bin/bash
set -euo pipefail

BUCKET="logs-nginx-mumbai-sai"
HOSTNAME=$(hostname -s)
TS=$(date -u +"%Y%m%dT%H%M%SZ")
S3PREFIX="nginx-logs/${HOSTNAME}/${TS}"
LOGFILES=("/var/log/nginx/access.log" "/var/log/nginx/error.log")

for FILE in "${LOGFILES[@]}"; do
  if [ -f "$FILE" ]; then
    FILENAME=$(basename "$FILE")
    DEST="s3://${BUCKET}/${S3PREFIX}/${FILENAME}"
    echo "Uploading $FILE to $DEST"
    aws s3 cp "$FILE" "$DEST" --only-show-errors
  else
    echo "Log file $FILE not found"
  fi
done
