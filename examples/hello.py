"""Ask your private AI one question.

    pip install openai
    python examples/hello.py
Start the AI first (scripts/start.sh).
"""
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="none")
resp = client.chat.completions.create(
    model="private-ai",
    messages=[{"role": "user", "content": "Write a polite two-line email asking to move a meeting to Friday."}],
)
print(resp.choices[0].message.content)
