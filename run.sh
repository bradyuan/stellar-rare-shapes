#!/bin/sh
# Installs three @stellar/stellar-sdk versions in a temp folder, replays the corpus through each and compares with expected-output.txt.
# About 30 s. No keys, no account. Exit 0 = output matches.
P=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
for v in 17.2.0 17.2.1 17.5.0; do (mkdir "$W/v$v" && cd "$W/v$v" && npm init -y >/dev/null && npm i --ignore-scripts --no-audit --no-fund @stellar/stellar-sdk@$v >/dev/null 2>&1) & done; wait
for v in 17.2.0 17.2.1 17.5.0; do node "$P/replay.cjs" "$W/v$v"; node "$P/sightings.cjs" "$W/v$v"; done > "$W/out.txt" 2>&1
cat "$W/out.txt"
if diff "$P/expected-output.txt" "$W/out.txt" >/dev/null; then echo "MATCHES expected-output.txt"; else echo "DIFFERS from expected-output.txt"; exit 1; fi
