#!/usr/bin/env bash
set -euo pipefail

manifest=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --manifest) manifest="${2:?missing manifest}"; shift 2 ;;
    *) printf 'unknown argument: %s\n' "$1" >&2; exit 2 ;;
  esac
done

[[ -n "$manifest" && -f "$manifest" ]] || { echo 'manifest is required' >&2; exit 2; }
command -v sha256sum >/dev/null

digest="$(sha256sum "$manifest" | awk '{print $1}')"
printf '{"event":"worker.ready","manifestDigest":"sha256:%s","pid":%d}\n' "$digest" "$$"

# Production workers read a framed, authenticated IPC stream. This scaffold
# intentionally performs no arbitrary command execution from the manifest.
