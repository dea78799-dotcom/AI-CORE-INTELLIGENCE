"""Provider-neutral contracts; no vendor SDK or API key is required."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


class ModelProvider(Protocol):
    """Contract implemented by an optional model-provider adapter."""

    @property
    def name(self) -> str:
        ...

    def generate(self, messages: list[ChatMessage]) -> str:
        """Return a response from the configured provider."""
        ...
