#!/usr/bin/env bash
set -euo pipefail

IMAGE="${1:?Usage: deploy.sh <container-image>}"
ENV_FILE="/etc/bpv/bpv.env"
DATA_DIR="/var/lib/bpv/data"

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Missing $ENV_FILE. Create the private runtime environment file first." >&2
  exit 1
fi
if [[ ! -d "$DATA_DIR" ]] || ! mountpoint -q "$DATA_DIR"; then
  echo "$DATA_DIR is not a mounted data disk. Refusing deployment." >&2
  exit 1
fi

docker pull "$IMAGE"
docker rm -f bpv-app >/dev/null 2>&1 || true
docker run -d \
  --name bpv-app \
  --restart unless-stopped \
  --env-file "$ENV_FILE" \
  --mount "type=bind,src=$DATA_DIR,dst=/var/lib/bpv/data" \
  --publish 127.0.0.1:8000:8000 \
  "$IMAGE"

for attempt in $(seq 1 30); do
  if curl --fail --silent http://127.0.0.1:8000/api/status >/dev/null; then
    echo "BPV container is healthy."
    exit 0
  fi
  sleep 5
done

docker logs --tail 100 bpv-app >&2 || true
echo "BPV did not become healthy." >&2
exit 1
