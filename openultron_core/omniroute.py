"""Loopback-only OmniRoute and local Ollama failover router for OpenUltron."""

from dataclasses import dataclass
from ipaddress import ip_address


@dataclass(frozen=True, slots=True)
class ProviderEndpoint:
    name: str
    host: str
    port: int
    model_id: str
    healthy: bool = True

    @property
    def is_loopback(self) -> bool:
        try:
            return ip_address(self.host).is_loopback
        except ValueError:
            return self.host == "localhost"


@dataclass(frozen=True, slots=True)
class RouteDecision:
    endpoint: str
    model_id: str
    mode: str
    redaction_enabled: bool


def default_endpoints() -> list[ProviderEndpoint]:
    return [
        ProviderEndpoint("nvidia-nemotron", "127.0.0.1", 20128, "ultron-free/nemotron-nano", True),
        ProviderEndpoint("openrouter-free", "127.0.0.1", 20128, "ultron-free/openrouter", True),
        ProviderEndpoint("ollama-local", "127.0.0.1", 11434, "qwen3.5:2b", True),
    ]


def select_completion_route(
    endpoints: list[ProviderEndpoint],
    prefer_offline: bool = False,
) -> RouteDecision:
    """Pick the highest-priority loopback endpoint, falling back to local Ollama."""
    loopback_only = [ep for ep in endpoints if ep.is_loopback and ep.healthy]
    if prefer_offline:
        for ep in loopback_only:
            if ep.name.startswith("ollama"):
                return RouteDecision(f"http://{ep.host}:{ep.port}", ep.model_id, "offline-local", True)
    if loopback_only:
        ep = loopback_only[0]
        return RouteDecision(f"http://{ep.host}:{ep.port}", ep.model_id, ep.name, True)
    return RouteDecision("http://127.0.0.1:11434", "qwen3.5:2b", "emergency-ollama", True)
