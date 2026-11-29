"""Local open-weight models served by Ollama (http://localhost:11434). No cost, no data leaves
the machine. The exact model build is recorded through its manifest digest."""

from __future__ import annotations

import json
import os
import time
import urllib.request

from plim.providers.base import GenerationParams, GenerationResponse, LLMProvider

BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")


def _post(path: str, payload: dict, timeout: float = 600) -> dict:
    req = urllib.request.Request(
        f"{BASE_URL}{path}", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310 - local, fixed host
        return json.loads(r.read())


def model_digest(model_id: str) -> str | None:
    with urllib.request.urlopen(f"{BASE_URL}/api/tags", timeout=10) as r:  # noqa: S310
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model_id or m.get("model") == model_id:
                return m.get("digest")
    return None


class OllamaProvider(LLMProvider):
    name = "ollama"
    paid = False

    def __init__(self, num_ctx: int | None = None):
        # Ollama's default context window is smaller than the model's: prompts beyond it are
        # silently truncated (observed in EXP-PILOT-LOCAL-01 / EXP-DIAG-G5-01 v1). Always set it.
        self.num_ctx = num_ctx

    def generate(self, prompt: str, model_id: str, params: GenerationParams) -> GenerationResponse:
        t0 = time.perf_counter()
        options = {"temperature": params.temperature, "top_p": params.top_p, "num_predict": params.max_tokens}
        if params.seed is not None:
            options["seed"] = params.seed
        if self.num_ctx:
            options["num_ctx"] = self.num_ctx
        data = _post(
            "/api/generate", {"model": model_id, "prompt": prompt, "stream": False, "options": options}
        )
        return GenerationResponse(
            provider=self.name,
            model_id=f"{model_id}@{model_digest(model_id) or 'unknown-digest'}|num_ctx={self.num_ctx or 'default'}",
            text=data.get("response", ""),
            input_tokens=int(data.get("prompt_eval_count", 0)),
            output_tokens=int(data.get("eval_count", 0)),
            cost_usd=0.0,
            latency_s=time.perf_counter() - t0,
            error=None if data.get("done") else f"incomplete: {data.get('done_reason')}",
        )

    def estimate_cost(self, input_tokens: int, output_tokens: int, model_id: str) -> float:
        return 0.0
