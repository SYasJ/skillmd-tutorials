#!/usr/bin/env bash
# Usage: ./check-ollama.sh [PUBLIC_IP]
# 1) shows where Ollama listens on this machine  2) optional: tests a public address (run step 2 from ANOTHER network)
set -u
echo "== Local listener on port 11434"
if command -v lsof >/dev/null; then lsof -nP -iTCP:11434 -sTCP:LISTEN || echo "nothing listening on 11434"; else ss -ltnp 2>/dev/null | grep 11434 || echo "nothing listening on 11434"; fi
echo "   127.0.0.1:11434 = local only (default) · *:11434 or 0.0.0.0:11434 = all network interfaces"
if [ $# -ge 1 ]; then
  echo "== Testing http://$1:11434/api/tags (5 s timeout)"
  if curl -s -m 5 "http://$1:11434/api/tags" | grep -q '"models"'; then echo "OPEN: this address answers with your model list. Close it (see README)."; else echo "No answer from this network (good)."; fi
fi
