"""Check OpenAI chat and tool calling. Run: uv run check.py"""
import sys

import httpx

import config

url, key, name = config.BASE_URL, config.setting("OPENAI_API_KEY"), config.model()
http = httpx.Client(headers={"Authorization": f"Bearer {key}"}, timeout=120)


def call(label: str, address: str, body: dict) -> dict | None:
    try:
        response = http.post(address, json={"model": name, **body})
        response.raise_for_status()
        data = response.json()
    except httpx.HTTPStatusError as error:
        print(f"FAIL  {label}: HTTP {error.response.status_code}")
    except (httpx.HTTPError, ValueError) as error:
        print(f"FAIL  {label}: {error}")
    else:
        print(f"OK    {label}")
        return data
    return None


weather = [{"role": "user", "content": "What is the weather in Delhi? Use the tool."}]
schema = {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}

chat = call("Chat", f"{url}/chat/completions",
            {"messages": [{"role": "user", "content": "Say hello in five words."}], "max_completion_tokens": 1000})
if chat:
    print(f"        GPT said: {chat['choices'][0]['message']['content']}")

tools = call("Tool request accepted", f"{url}/chat/completions",
             {"messages": weather, "max_completion_tokens": 1000, "tools": [
                 {"type": "function", "function": {"name": "get_weather", "parameters": schema}}]})
if tools:
    used = bool(tools["choices"][0]["message"].get("tool_calls"))
    print("OK    Model called the tool" if used else "NOTE  Model answered without calling the tool")

http.close()
sys.exit(0 if chat else 1)
