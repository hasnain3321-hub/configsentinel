#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

TARGET=$(realpath "${1:-configs}")

TRIVY_REF=$(cat .trivy-image)

for file in docker/Dockerfile \
            kubernetes/deployment.yaml \
            terraform/main.tf
do
    if [ ! -s "$TARGET/$file" ]; then
        echo "SCANNER ERROR: Missing $file"
        exit 1
    fi
done

STATUS=0

docker run --rm \
  -v "$TARGET:/scan:ro" \
  -v configsentinel-trivy-cache:/root/.cache/trivy \
  "$TRIVY_REF" config \
  --severity HIGH,CRITICAL \
  --timeout 15m \
  --exit-code 42 \
  --format table \
  /scan || STATUS=$?

case "$STATUS" in
    0)
        echo "SECURITY GATE: PASSED"
        exit 0
        ;;
    42)
        echo "SECURITY GATE: BLOCKED"
        echo "Insecure configurations detected"
        exit 42
        ;;
    *)
        echo "SECURITY GATE: SCANNER ERROR"
        echo "Release blocked"
        exit "$STATUS"
        ;;
esac
