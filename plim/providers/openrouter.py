"""OpenRouter adapter (https://openrouter.ai/api/v1, OpenAI-compatible chat completions).

* The API key is read from the OPENROUTER_API_KEY environment variable or from the repo's
  untracked .env file; it is never logged or written to any record.
* Every record stores the model that actually served the request (response ``model``), the
  upstream provider and the response id, because OpenRouter may route a model id to different
  providers or snapshots.
* Cost comes from ``usage.cost`` returned by OpenRouter; budgeting before a run uses the public
  model catalogue prices (GET /api/v1/models), cached per process.
* ``provider_preferences`` is passed through unchanged (e.g. {"data_collection": "deny"}).
The provider is ``paid``: the runner refuses to call it unless the run config sets
``allow_paid_calls: true`` and the estimated cost fits the budget (free ``:free`` models
estimate at 0, so they can run with ``budget_usd: 0``).
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from functools import lru_cache

from plim.paths import ROOT
from plim.providers.base import GenerationParams, GenerationResponse, LLMProvider

BASE_URL = "https://openrouter.ai/api/v1"


def _api_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY")
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("OPENROUTER_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not set (environment or .env)")
    return key


@lru_cache(maxsize=1)
def catalogue() -> dict[str, dict]:
    with urllib.request.urlopen(f"{BASE_URL}/models", timeout=30) as r:  # noqa: S310 - fixed https host
        return {m["id"]: m for m in json.loads(r.read())["data"]}


def price_per_token(model_id: str) -> tuple[float, float]:
    m = catalogue().get(model_id)
    if m is None:
        raise KeyError(f"model '{model_id}' is not in the OpenRouter catalogue today")
    return float(m["pricing"]["prompt"]), float(m["pricing"]["completion"])


class OpenRouterProvider(LLMProvider):
    name = "openrouter"
    paid = True

    def __init__(
        self, provider_preferences: dict | None = None, reasoning: dict | None = None, timeout: float = 300
    ):
        self.preferences = provider_preferences or {}
        # Uniform reasoning control for every model in a run (ignored by non-reasoning models).
        self.reasoning = reasoning
        self.timeout = timeout

    def _post(self, payload: dict) -> dict:
        req = urllib.request.Request(
            f"{BASE_URL}/chat/completions",
            data=json.dumps(payload).encode(),
            headers={
                "Authorization": f"Bearer {_api_key()}",
                "Content-Type": "application/json",
                "X-Title": "PLIM Research Lab",
            },
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as r:  # noqa: S310
            return json.loads(r.read())

    def generate(self, prompt: str, model_id: str, params: GenerationParams) -> GenerationResponse:
        payload: dict = {
            "model": model_id,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": params.temperature,
            "top_p": params.top_p,
            "max_tokens": params.max_tokens,
        }
        if params.seed is not None:
            payload["seed"] = params.seed
        if self.preferences:
            payload["provider"] = self.preferences
        if self.reasoning:
            payload["reasoning"] = self.reasoning
        t0 = time.perf_counter()
        try:
            data = self._post(payload)
        except urllib.error.HTTPError as exc:
            body = exc.read().decode(errors="replace")[:500]
            return GenerationResponse(
                self.name, model_id, "", 0, 0, 0.0, time.perf_counter() - t0, error=f"HTTP {exc.code}: {body}"
            )
        choice = (data.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        usage = data.get("usage") or {}
        reasoning_tokens = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
        served = (
            f"{data.get('model', model_id)}|provider={data.get('provider', '?')}|id={data.get('id', '?')}"
            f"|reasoning_tokens={reasoning_tokens}|finish={choice.get('finish_reason')}"
        )
        refusal = bool(msg.get("refusal")) or choice.get("finish_reason") == "content_filter"
        return GenerationResponse(
            provider=self.name,
            model_id=served,
            text=msg.get("content") or "",
            input_tokens=int(usage.get("prompt_tokens", 0)),
            output_tokens=int(usage.get("completion_tokens", 0)),
            cost_usd=float(usage.get("cost", 0.0) or 0.0),
            latency_s=time.perf_counter() - t0,
            refusal=refusal,
            error=None
            if msg.get("content")
            else f"empty response (finish_reason={choice.get('finish_reason')})",
        )

    def estimate_cost(self, input_tokens: int, output_tokens: int, model_id: str) -> float:
        pin, pout = price_per_token(model_id)
        return input_tokens * pin + output_tokens * pout
