"""Ollama API client for running LLM inference locally."""

import json
import httpx
from config.settings import OLLAMA_BASE_URL, REQUEST_TIMEOUT, TEMPERATURE, TOP_P, MAX_TOKENS


class ModelClient:
    def __init__(self, model: str):
        self.model = model
        self.base_url = OLLAMA_BASE_URL.rstrip("/")

    def generate(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": TEMPERATURE,
                "top_p": TOP_P,
                "num_predict": MAX_TOKENS,
            },
        }
        resp = httpx.post(
            f"{self.base_url}/api/generate",
            json=payload,
            timeout=REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
        return resp.json()["response"].strip()

    def list_models(self) -> list[str]:
        resp = httpx.get(f"{self.base_url}/api/tags", timeout=10)
        resp.raise_for_status()
        return [m["name"] for m in resp.json().get("models", [])]
