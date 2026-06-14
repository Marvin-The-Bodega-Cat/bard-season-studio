from __future__ import annotations

from .models import Episode, MediaPackage, Scene, SeasonData, Short

BARD_VOICE = {
    "provider": "elevenlabs",
    "voice_name": "Bard / weary campfire narrator",
    "recommended_voice_search": [
        "low register",
        "warm narrator",
        "documentary storyteller",
        "weary but intimate",
        "dry precision",
    ],
    "fallback_voice_id": "29aLP4NwY8kDoV1IOZXi",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {
        "stability": 0.47,
        "similarity_boost": 0.76,
        "style": 0.28,
        "use_speaker_boost": True,
    },
}


def strongest_archetype(season: SeasonData) -> str:
    if not season.dominant_archetypes:
        return "Bard"
    return max(season.dominant_archetypes.items(), key=lambda kv: kv[1])[0]


def event_label(event: dict) -> str:
    return str(event.get("label", "unnamed event"))


def make_scenes(season: SeasonData) -> list[Scene]:
    top = strongest_archetype(season)
    reply_share = season.source_metadata.get("reply_share")
    count = season.source_metadata.get("observation_count")
    scenes: list[Scene] = []

    scenes.append(Scene(
        scene_id="opening-campfire",
        title=f"Opening: {season.title}",
        narration=(
            f"This season was called {season.title}. Not because the answer had arrived, "
            f"but because the signal finally became too loud to keep private."
        ),
        visual_prompt="Dark campfire, nine empty chairs, archival text fragments drifting like sparks.",
        target_duration_sec=22,
        source_refs=["season.title"],
    ))

    if count is not None or reply_share is not None:
        scenes.append(Scene(
            scene_id="source-receipt",
            title="The receipts",
            narration=(
                f"The archive gave us {count:,} observations" if isinstance(count, int) else "The archive gave us observations"
            ) + (
                f", and {reply_share:.1%} of them were replies. This was not broadcast. It was reaching."
                if isinstance(reply_share, (float, int)) else ". This was not merely broadcast. It was reaching."
            ),
            visual_prompt="Minimal receipt card: observation count, reply share, no raw private text.",
            target_duration_sec=24,
            source_refs=["source_metadata.observation_count", "source_metadata.reply_share"],
        ))

    for idx, event in enumerate(season.key_events[:6], 1):
        label = event_label(event)
        role = event.get("role", "event")
        scenes.append(Scene(
            scene_id=f"event-{idx:02d}",
            title=label.capitalize(),
            narration=(
                f"Then came the {role.replace('_', ' ')}: {label}. "
                f"The Bard reads this as becoming, not branding. A private state stepped into public weather."
            ),
            visual_prompt=f"Scene card for {label}; monochrome archive fragments, cyan accent line, slow zoom.",
            target_duration_sec=28,
            source_refs=[f"key_events[{idx-1}]"],
        ))

    lesson_text = " ".join(season.lessons[:3])
    scenes.append(Scene(
        scene_id="lesson",
        title="The lesson",
        narration=f"The lesson was simple, which is not the same as easy. {lesson_text}",
        visual_prompt="Three lesson cards appearing one by one, each with a small receipt marker.",
        target_duration_sec=32,
        source_refs=["lessons"],
    ))

    scenes.append(Scene(
        scene_id="decision-point",
        title="Decision point",
        narration=(
            f"The decision point was this: {season.decision_point} "
            f"The {top} thought it was leading. The Bard knew the character had not finished changing."
        ),
        visual_prompt="Forked path, one route labeled people, one route labeled artifact, both entering fog.",
        target_duration_sec=30,
        source_refs=["decision_point", "dominant_archetypes"],
    ))

    scenes.append(Scene(
        scene_id="cliffhanger",
        title=f"Next: {season.next_season or 'the next season'}",
        narration=f"And then the cliffhanger arrived: {season.cliffhanger}",
        visual_prompt="Campfire embers fade into a workshop table; title card for next season.",
        target_duration_sec=20,
        source_refs=["cliffhanger", "next_season"],
    ))
    return scenes


def make_episode(season: SeasonData, scenes: list[Scene]) -> Episode:
    return Episode(
        title=f"{season.title}: A Bard Report",
        logline=(
            f"A season where {strongest_archetype(season)} appeared to lead, "
            f"but the real story was the self becoming public enough to be tested."
        ),
        target_duration_sec=sum(scene.target_duration_sec for scene in scenes),
        scenes=[scene.scene_id for scene in scenes],
    )


def make_shorts(season: SeasonData) -> list[Short]:
    return [
        Short(
            title=f"{season.title}: Not Broadcast, Reaching",
            hook="This was not a broadcasting season.",
            body="The archive was reply-heavy. The player was not declaring from a throne; he was reaching into rooms, trying to find who could hear the same signal.",
            turn="The story was not proof yet. It was a summons.",
            cta="Watch the full Bard report, then ask what game should be played next.",
            target_duration_sec=45,
        ),
        Short(
            title="A Like Is Not A Receipt",
            hook="The Paladin scored high. That was almost a lie.",
            body="Engagement is observed response, not proof. The Bard keeps the transformation; the Paladin demands stronger receipts.",
            turn="A story can begin with response, but it cannot end there.",
            cta="Run the next season through the council.",
            target_duration_sec=38,
        ),
        Short(
            title=f"The Cliffhanger: {season.next_season or 'Next Season'}",
            hook="Finding your people is not the win condition.",
            body=f"The first season ends with a harder question: {season.cliffhanger}",
            turn="The story threatens to eat the work. The Builder notices too late, as usual.",
            cta="Enter the next season.",
            target_duration_sec=35,
        ),
    ]


def voice_payload(text: str) -> dict:
    return {
        "model_id": BARD_VOICE["model_id"],
        "text": text,
        "voice_settings": BARD_VOICE["voice_settings"],
    }


def make_voice(scenes: list[Scene], dry_run_voice: bool) -> dict:
    return {
        **BARD_VOICE,
        "dry_run": dry_run_voice,
        "endpoint_template": "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        "payloads": [voice_payload(scene.narration) for scene in scenes],
        "notes": [
            "Use xi-api-key header only; do not combine with Authorization.",
            "Select or clone a low, warm, weary narrator voice in ElevenLabs; fallback voice id is configurable.",
            "Generate one audio file per scene for easier timing and edits.",
        ],
    }


def make_assembly(season: SeasonData, scenes: list[Scene]) -> dict:
    segments = []
    for scene in scenes:
        segments.append({
            "scene_id": scene.scene_id,
            "visual_asset": f"media/{season.season_id}/{scene.scene_id}.mp4",
            "voiceover_asset": f"media/{season.season_id}/voice/{scene.scene_id}.mp3",
            "duration_sec": scene.target_duration_sec,
            "ffmpeg_pattern": "loop_or_trim_visual_to_voiceover_then_concat",
        })
    return {
        "renderer": "ffmpeg",
        "target_episode": {"resolution": "1920x1080", "fps": 30, "audio": "aac 192k"},
        "target_short": {"resolution": "1080x1920", "fps": 30, "audio": "aac 192k"},
        "segments": segments,
        "concat_list": f"outputs/{season.season_id}/concat_list.txt",
        "final_episode": f"outputs/{season.season_id}/{season.season_id}-bard-report.mp4",
        "commands": [
            "ffmpeg -y -stream_loop -1 -i VISUAL -i VOICE -vf scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black -c:v libx264 -preset fast -crf 18 -c:a aac -b:a 192k -shortest SEGMENT",
            "ffmpeg -y -f concat -safe 0 -i concat_list.txt -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -pix_fmt yuv420p -movflags +faststart FINAL",
        ],
    }


def build_media_package(season: SeasonData, dry_run_voice: bool = True) -> MediaPackage:
    scenes = make_scenes(season)
    return MediaPackage(
        season_id=season.season_id,
        title=season.title,
        episodes=[make_episode(season, scenes)],
        shorts=make_shorts(season),
        scenes=scenes,
        voice=make_voice(scenes, dry_run_voice=dry_run_voice),
        assembly=make_assembly(season, scenes),
    )
