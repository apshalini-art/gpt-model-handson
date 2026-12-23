# Terminal chat with OpenAI

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and open the project directory.

1. If you don't have a local `.env`, copy `.env.example` to `.env` with `cp .env.example .env` or PowerShell's `Copy-Item .env.example .env`.
2. Paste your [OpenAI API key](https://platform.openai.com/api-keys) after `OPENAI_API_KEY=` in `.env`. Git ignores this file. Keep the example blank. Existing environment variables take precedence.
3. Run `uv run check.py` to send two API requests testing chat and function calling. The weather function is a sample and never fetches weather.
4. Run `uv run chat.py`. Type `exit` or `quit` to stop.

Both scripts use [GPT-5.4 mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini) by default. Set `OPENAI_MODEL` to another Chat Completions model if needed. API usage may incur charges. Each chat request includes your current message and up to four previous exchanges.
