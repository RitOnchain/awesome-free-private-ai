#!/usr/bin/env bash
# Faster answers: turn the "thinking" step off for one request. Start the AI first (scripts/start.sh).
curl -s http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "private-ai",
    "chat_template_kwargs": {"enable_thinking": false},
    "messages": [{"role": "user", "content": "Reply with one word: ready?"}]
  }'
echo
