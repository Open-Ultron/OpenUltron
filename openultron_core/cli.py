"""Command-line diagnostics for OpenUltron neural orb states, voice gate, and OmniRoute."""

import argparse
import json
from .omniroute import default_endpoints, select_completion_route
from .orb_state import transition_orb_state
from .voice_id import SpeakerProfile, verify_speaker


def build_status_report(offline: bool = False, skin: str = "orb") -> dict:
    route = select_completion_route(default_endpoints(), prefer_offline=offline)
    frame = transition_orb_state("think", effort="hard", hud_skin=skin)
    profile = SpeakerProfile("owner", (0.82, 0.41, 0.36, 0.14), threshold=0.78)
    owner_ok, owner_score = verify_speaker(profile, (0.81, 0.42, 0.35, 0.15))
    guest_ok, guest_score = verify_speaker(profile, (-0.12, 0.77, -0.44, 0.52))
    return {
        "app": "OpenUltron",
        "version": "1.1.0",
        "loopback_server": "127.0.0.1:8000",
        "route": {
            "endpoint": route.endpoint,
            "model_id": route.model_id,
            "mode": route.mode,
            "redaction": route.redaction_enabled,
        },
        "orb_frame": {
            "mode": frame.mode.value,
            "sheet_density": frame.sheet_density,
            "ring_rpm": frame.ring_rpm,
            "pulse_gain": frame.pulse_gain,
            "hud_skin": frame.hud_skin,
        },
        "voice_gate": {
            "owner_accepted": owner_ok,
            "owner_score": owner_score,
            "guest_accepted": guest_ok,
            "guest_score": guest_score,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="openultron", description="OpenUltron diagnostics CLI")
    parser.add_argument("command", nargs="?", default="status", choices=["status", "orb"])
    parser.add_argument("--offline", action="store_true", help="Force local Ollama fallback route")
    parser.add_argument("--skin", default="orb", choices=["orb", "humanoid"])
    args = parser.parse_args(argv)
    report = build_status_report(offline=args.offline, skin=args.skin)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
