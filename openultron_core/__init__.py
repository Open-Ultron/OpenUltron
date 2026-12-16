"""OpenUltron local-first voice router, speaker gate, and HUD orb state machine."""

__version__ = "1.1.0"

from .orb_state import OrbVisualMode, OrbStateFrame, transition_orb_state
from .omniroute import ProviderEndpoint, RouteDecision, select_completion_route
from .voice_id import SpeakerProfile, cosine_similarity, verify_speaker

__all__ = [
    "__version__",
    "OrbVisualMode",
    "OrbStateFrame",
    "transition_orb_state",
    "ProviderEndpoint",
    "RouteDecision",
    "select_completion_route",
    "SpeakerProfile",
    "cosine_similarity",
    "verify_speaker",
]
