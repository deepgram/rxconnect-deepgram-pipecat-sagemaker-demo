"""Deepgram-hosted LLM (/v1/think) as a Pipecat OpenAI-compatible LLM service.

/v1/think follows the OpenAI Chat Completions format, with three differences
this class handles:

1. The path is /v1/think, not /v1/chat/completions.
2. Auth uses the `Token` scheme with a Deepgram API key, not `Bearer`.
3. It rejects any top-level field outside a small allowlist (for example
   max_tokens, top_p, seed and tool_choice return 400).

Deepgram LLMs are in Early Access: the project behind DEEPGRAM_API_KEY must be
enrolled. See https://developers.deepgram.com/docs/llm
"""

import httpx
from openai import AsyncOpenAI

from pipecat.services.openai.llm import OpenAILLMService

DEEPGRAM_THINK_BASE_URL = "https://agent.deepgram.com/v1"

# Every top-level field /v1/think accepts. Anything else is rejected.
_ALLOWED_FIELDS = {
    "model",
    "messages",
    "temperature",
    "reasoning_effort",
    "tools",
    "stream",
    "stream_options",
    "mip_opt_out",
}


async def _rewrite_to_think(request: httpx.Request) -> None:
    if request.url.path.endswith("/chat/completions"):
        request.url = request.url.copy_with(
            path=request.url.path.replace("/chat/completions", "/think")
        )


class DeepgramLLMService(OpenAILLMService):
    """OpenAILLMService pointed at Deepgram's /v1/think endpoint."""

    def __init__(self, *, api_key: str, model: str = "think-fast", **kwargs):
        super().__init__(api_key=api_key, model=model, base_url=DEEPGRAM_THINK_BASE_URL, **kwargs)

    def create_client(self, api_key=None, base_url=None, **kwargs):
        return AsyncOpenAI(
            api_key=api_key,
            base_url=base_url or DEEPGRAM_THINK_BASE_URL,
            default_headers={"Authorization": f"Token {api_key}"},
            http_client=httpx.AsyncClient(event_hooks={"request": [_rewrite_to_think]}),
        )

    def build_chat_completion_params(self, params_from_context) -> dict:
        params = super().build_chat_completion_params(params_from_context)
        return {k: v for k, v in params.items() if k in _ALLOWED_FIELDS}
