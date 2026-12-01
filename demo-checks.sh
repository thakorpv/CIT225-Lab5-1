#!/usr/bin/env bash
set -euo pipefail
service="$1"
port="$2"
url="http://127.0.0.1:$port"
for i in $(seq 1 30); do
  if curl --fail --silent "$url/health" >/dev/null; then break; fi
  sleep 2
done
curl --fail --silent "$url/health"
curl --fail --silent -d 'issue=Pipeline test ticket' "$url/tickets" >/dev/null
curl --fail --silent "$url/" | grep -F 'Pipeline test ticket'
docker compose rm -sf "$service"
docker compose up -d "$service"
for i in $(seq 1 30); do
  if curl --fail --silent "$url/health" >/dev/null; then break; fi
  sleep 2
done
curl --fail --silent "$url/" | grep -F 'Pipeline test ticket'
echo "HTTP and persistence checks passed: $service"
