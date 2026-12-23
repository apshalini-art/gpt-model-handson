"""Chat with GPT in the terminal. Run: uv run chat.py"""
from openai import OpenAIError

import config


def main() -> None:
    client, model = config.client(), config.model()
    system = {"role": "system", "content": "You are a helpful assistant."}
    messages = []
    print(f"Chatting with {model}. Type 'exit' to stop.")
    while True:
        try:
            text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if text.lower() in {"exit", "quit"}:
            return
        if not text:
            continue
        messages.append({"role": "user", "content": text})
        print("ChatGPT: ", end="", flush=True)
        try:
            response = client.chat.completions.create(
                model=model, messages=[system, *messages[-9:]], max_completion_tokens=1000)
            reply = response.choices[0].message.content or ""
            print(reply)
        except OpenAIError as error:
            print(f"\nRequest failed ({type(error).__name__}). Check your connection, key and model.")
            messages.pop()
            continue
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
