#!/usr/bin/env bash
set -eu
for attempt in 1 2 3; do
  if python ops/smoke.py; then exit 0; fi
  if [ "$attempt" = 3 ]; then exit 1; fi
  sleep 20
done
