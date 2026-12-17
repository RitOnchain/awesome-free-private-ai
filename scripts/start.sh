#!/usr/bin/env bash
# Start your private AI (chat page + OpenAI-compatible API).
#   bash scripts/start.sh            only this computer can use it   -> http://127.0.0.1:8080
#   bash scripts/start.sh --phone    phones on the same Wi-Fi can use it too
#   bash scripts/start.sh [--phone] [extra llama-server flags...]
# Env: CTX (chat memory in tokens, default 16384, max 262144), PORT (default 8080),
#      GPU_LAYERS (default 99; use 0 to force CPU), API_KEY (optional password for --phone)
set -euo pipefail
cd "$(dirname "$0")/.."

MODEL="models/private-ai-6gb.gguf"
BIN="engine/llama.cpp/build/bin/llama-server"
PORT="${PORT:-8080}"
HOST="127.0.0.1"

if [ "${1:-}" = "--phone" ]; then HOST="0.0.0.0"; shift; fi

[ -f "$MODEL" ] || { echo "Model not found. Run: bash scripts/install.sh" >&2; exit 1; }
[ -x "$BIN" ]   || { echo "Engine not found. Run: bash scripts/install.sh" >&2; exit 1; }

lan_ip() {
  if [ "$(uname)" = "Darwin" ]; then ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || true
  else hostname -I 2>/dev/null | awk '{print $1}' || true; fi
}

echo
echo "  On this computer:  http://127.0.0.1:$PORT"
if [ "$HOST" = "0.0.0.0" ]; then
  IP="$(lan_ip)"
  [ -n "$IP" ] || IP="YOUR-COMPUTER-WIFI-ADDRESS"
  echo "  On your phone:     http://$IP:$PORT   (same Wi-Fi only)"
  [ -n "${API_KEY:-}" ] || echo "  Tip: set a password with  API_KEY=something bash scripts/start.sh --phone"
fi
echo "  Stop it with Ctrl+C."
echo

EXTRA=()
[ -n "${API_KEY:-}" ] && EXTRA+=(--api-key "$API_KEY")

exec "$BIN" \
  --model "$MODEL" \
  --alias private-ai \
  --ctx-size "${CTX:-16384}" \
  --gpu-layers "${GPU_LAYERS:-99}" \
  --flash-attn on \
  --jinja \
  --reasoning-format deepseek \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 \
  --presence-penalty 1.5 \
  --host "$HOST" --port "$PORT" \
  ${EXTRA[@]+"${EXTRA[@]}"} "$@"
