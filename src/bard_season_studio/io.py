from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

from .models import SeasonData


def load_season(path: str) -> SeasonData:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return SeasonData(
        season_id=data["season_id"],
        title=data["title"],
        window=data.get("window", {}),
        dominant_archetypes=data.get("dominant_archetypes", {}),
        source_metadata=data.get("source_metadata", {}),
        key_events=data.get("key_events", []),
        lessons=data.get("lessons", []),
        decision_point=data.get("decision_point", ""),
        cliffhanger=data.get("cliffhanger", ""),
        next_season=data.get("next_season"),
    )


def to_plain(obj: Any):
    if is_dataclass(obj):
        return {k: to_plain(v) for k, v in asdict(obj).items()}
    if isinstance(obj, list):
        return [to_plain(x) for x in obj]
    if isinstance(obj, dict):
        return {k: to_plain(v) for k, v in obj.items()}
    return obj


def write_json(path: str, obj: Any):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(to_plain(obj), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
