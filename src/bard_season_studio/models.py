from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class SeasonData:
    season_id: str
    title: str
    window: dict[str, str]
    dominant_archetypes: dict[str, float]
    source_metadata: dict[str, Any]
    key_events: list[dict[str, Any]]
    lessons: list[str]
    decision_point: str
    cliffhanger: str
    next_season: str | None = None


@dataclass
class Episode:
    title: str
    logline: str
    target_duration_sec: int
    scenes: list[str]


@dataclass
class Short:
    title: str
    hook: str
    body: str
    turn: str
    cta: str
    target_duration_sec: int
    aspect_ratio: str = "9:16"


@dataclass
class Scene:
    scene_id: str
    title: str
    narration: str
    visual_prompt: str
    target_duration_sec: int
    source_refs: list[str] = field(default_factory=list)


@dataclass
class MediaPackage:
    season_id: str
    title: str
    episodes: list[Episode]
    shorts: list[Short]
    scenes: list[Scene]
    voice: dict[str, Any]
    assembly: dict[str, Any]
