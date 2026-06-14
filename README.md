# Bard Season Studio

A production layer for the Council/Seasonizer/Beamline stack.

It takes season data and produces:

- episode plans
- vertical shorts
- scene cards
- Bard narration scripts
- ElevenLabs voice payloads
- ffmpeg assembly plans

The Bard is not just a narrator. The Bard tracks transformation: who the player was, what changed, what wound was exposed, and what cliffhanger pulls the next season forward.

## Install

```bash
python3 -m pip install -e .
```

## Run synthetic example

```bash
bard-studio --season examples/season_01_summoning.json --output examples/season_01_package.json --dry-run-voice
```

## Outputs

The package contains:

- `episodes`: long-form story structure
- `shorts`: vertical clips with hook/body/turn/CTA
- `scenes`: storyboardable scene units
- `voice`: ElevenLabs-ready Bard voice settings and payloads
- `assembly`: ffmpeg-oriented clip assembly instructions

## Privacy boundary

Commit public-safe synthetic examples only. Real archive outputs belong under `outputs/`, `media/`, or `*.private.*`. The Bard can tell the story without leaking the diary. A low bar, apparently still necessary.
