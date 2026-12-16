"""State machine mapping OpenUltron runtime phases to WebGL2 HUD particle regimes."""

from dataclasses import dataclass
from enum import StrEnum


class OrbVisualMode(StrEnum):
    IDLE = "idle"
    WAKE_AMBER = "wake_word"
    LISTENING = "listening"
    THINK_LOW = "thinking_easy"
    THINK_MEDIUM = "thinking_normal"
    THINK_HIGH = "thinking_hard"
    TOOL_RINGS = "tool_running"
    SPEAKING = "speaking"
    ERROR = "error"


@dataclass(frozen=True, slots=True)
class OrbStateFrame:
    mode: OrbVisualMode
    sheet_density: float
    ring_rpm: float
    pulse_gain: float
    hud_skin: str = "orb"


_PROFILES: dict[OrbVisualMode, tuple[float, float, float]] = {
    OrbVisualMode.IDLE: (0.18, 0.0, 0.15),
    OrbVisualMode.WAKE_AMBER: (0.35, 0.0, 0.72),
    OrbVisualMode.LISTENING: (0.42, 0.0, 0.85),
    OrbVisualMode.THINK_LOW: (0.55, 0.2, 0.45),
    OrbVisualMode.THINK_MEDIUM: (0.76, 0.4, 0.58),
    OrbVisualMode.THINK_HIGH: (0.94, 0.7, 0.74),
    OrbVisualMode.TOOL_RINGS: (0.64, 2.4, 0.68),
    OrbVisualMode.SPEAKING: (0.52, 0.0, 0.96),
    OrbVisualMode.ERROR: (0.28, 0.0, 0.90),
}


def transition_orb_state(
    event_kind: str,
    effort: str = "normal",
    hud_skin: str = "orb",
) -> OrbStateFrame:
    """Resolve an /v1/ultron/reply/stream event into an interpolated HUD frame."""
    skin = hud_skin if hud_skin in {"orb", "humanoid"} else "orb"
    if event_kind == "wake":
        mode = OrbVisualMode.WAKE_AMBER
    elif event_kind == "listen":
        mode = OrbVisualMode.LISTENING
    elif event_kind == "tool":
        mode = OrbVisualMode.TOOL_RINGS
    elif event_kind == "speak":
        mode = OrbVisualMode.SPEAKING
    elif event_kind == "error":
        mode = OrbVisualMode.ERROR
    elif event_kind == "think":
        mapping = {
            "easy": OrbVisualMode.THINK_LOW,
            "hard": OrbVisualMode.THINK_HIGH,
        }
        mode = mapping.get(effort, OrbVisualMode.THINK_MEDIUM)
    else:
        mode = OrbVisualMode.IDLE

    density, rpm, gain = _PROFILES[mode]
    return OrbStateFrame(
        mode=mode,
        sheet_density=density,
        ring_rpm=rpm,
        pulse_gain=gain,
        hud_skin=skin,
    )
