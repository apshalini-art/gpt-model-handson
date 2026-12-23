"""OpenAI settings for the terminal demo."""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).with_name(".env"))


def setting(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        sys.exit(f"{name} is empty. Fill it in in the .env file.")
    return value


BASE_URL = "https://api.openai.com/v1"


def client() -> OpenAI:
    return OpenAI(base_url=BASE_URL, api_key=setting("OPENAI_API_KEY"))


def model() -> str:
    return os.getenv("OPENAI_MODEL", "").strip() or "gpt-5.4-mini"
