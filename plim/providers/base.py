"""Provider-agnostic LLM interface.

The offline ``MockProvider`` (tests) and the local ``OllamaProvider`` (open-weight models,
no cost) are implemented. Paid providers (OpenAI, Anthropic, Google, hosted open models) are declared
in ``configs/models.yaml`` with ``enabled: false``; their model identifiers must be filled
with exact, existing identifiers at execution time and their adapters must be added
behind this interface. No paid call can happen unless ``allow_paid_calls`` is true in the
experiment config *and* an explicit budget is set.
"""

from __future__ import annotations

import hashlib
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class GenerationParams:
    temperature: float = 0.7
    top_p: float = 1.0
    max_tokens: int = 800
    seed: int | None = None


@dataclass
class GenerationResponse:
    provider: str
    model_id: str
    text: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    latency_s: float
    refusal: bool = False
    error: str | None = None


class LLMProvider(ABC):
    name: str
    paid: bool

    @abstractmethod
    def generate(self, prompt: str, model_id: str, params: GenerationParams) -> GenerationResponse: ...

    @abstractmethod
    def estimate_cost(self, input_tokens: int, output_tokens: int, model_id: str) -> float: ...


class MockProvider(LLMProvider):
    """Deterministic offline provider for tests and dry runs.

    The returned text is a fixed placeholder derived from the prompt hash. It is *not* a
    stylistic imitation and must never be analysed as experimental output.
    """

    name = "mock"
    paid = False

    def generate(self, prompt: str, model_id: str, params: GenerationParams) -> GenerationResponse:
        t0 = time.perf_counter()
        digest = hashlib.sha256(f"{model_id}|{params.seed}|{prompt}".encode()).hexdigest()[:16]
        text = f"[MOCK OUTPUT {digest}] Respuesta simulada sin valor experimental."
        return GenerationResponse(
            provider=self.name,
            model_id=model_id,
            text=text,
            input_tokens=approx_tokens(prompt),
            output_tokens=approx_tokens(text),
            cost_usd=0.0,
            latency_s=time.perf_counter() - t0,
        )

    def estimate_cost(self, input_tokens: int, output_tokens: int, model_id: str) -> float:
        return 0.0


def approx_tokens(text: str) -> int:
    """Rough token estimate (~4 characters per token) used only for budgeting."""
    return max(1, len(text) // 4)


PROVIDERS: dict[str, type[LLMProvider]] = {"mock": MockProvider}


def get_provider(name: str, **options) -> LLMProvider:
    if name == "openrouter":
        from plim.providers.openrouter import OpenRouterProvider

        return OpenRouterProvider(**options)
    if name == "ollama":
        from plim.providers.ollama import OllamaProvider

        return OllamaProvider(**options)
    if name not in PROVIDERS:
        raise NotImplementedError(
            f"provider '{name}' has no adapter yet; implement it behind LLMProvider and register it in PROVIDERS"
        )
    return PROVIDERS[name]()
