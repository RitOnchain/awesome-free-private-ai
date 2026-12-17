#!/usr/bin/env bash
# One request with curl, no SDK. Start the AI first (scripts/start.sh).
curl -s http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "private-ai",
    "messages": [{"role": "user", "content": "Give me three dinner ideas I can cook in 20 minutes."}]
  }'
echo
