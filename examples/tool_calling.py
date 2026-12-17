"""Tool calling: the AI decides when to call your function (adapted from the model card).

    pip install openai
    python examples/tool_calling.py
Start the AI first (scripts/start.sh). The presence penalty of 1.5 is the model makers' setting for tool calls.
"""
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="none")
resp = client.chat.completions.create(
    model="private-ai",
    presence_penalty=1.5,
    messages=[{"role": "user", "content": "What is the weather in Lisbon right now?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Current temperature in a city",
            "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]},
        },
    }],
)
msg = resp.choices[0].message
if msg.tool_calls:
    for call in msg.tool_calls:
        print(f"The AI wants to call {call.function.name}({call.function.arguments})")
else:
    print(msg.content)
