"""Local speaker voiceprint gate bound exclusively to loopback storage."""

import math
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SpeakerProfile:
    owner_label: str
    embedding: tuple[float, ...]
    threshold: float = 0.78


def cosine_similarity(vec_a: tuple[float, ...], vec_b: tuple[float, ...]) -> float:
    """Compute bounded cosine similarity between two voiceprint embeddings."""
    if not vec_a or len(vec_a) != len(vec_b):
        return 0.0
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return max(-1.0, min(1.0, dot / (norm_a * norm_b)))


def verify_speaker(profile: SpeakerProfile, candidate: tuple[float, ...]) -> tuple[bool, float]:
    """Accept speech only when similarity clears the enrolled owner threshold."""
    score = cosine_similarity(profile.embedding, candidate)
    return score >= profile.threshold, round(score, 4)
