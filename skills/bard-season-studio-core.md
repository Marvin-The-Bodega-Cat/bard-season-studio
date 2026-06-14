---
name: bard-season-studio-core
description: Turn season data into episodes, shorts, scenes, Bard narration, ElevenLabs voice payloads, and ffmpeg assembly plans.
---

# Bard Season Studio Core

Use this after Seasonizer or Council has produced a season object.

Workflow:

1. Load season data.
2. Extract story spine: inciting incident, pattern, wound, lesson, decision, cliffhanger.
3. Generate scenes first. Episodes and shorts should reuse scene beats, not invent a second story.
4. Generate one ElevenLabs payload per scene for editable timing.
5. Generate ffmpeg assembly plan with per-scene visual and voiceover assets.
6. Keep real media and private archive outputs under `outputs/`, `media/`, or `*.private.*`.

The Bard's job is transformation, not hype. Name the receipts. Name the wound. End with the cliffhanger.
