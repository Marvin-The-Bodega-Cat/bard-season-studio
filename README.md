# Bard Season Studio

A production layer for the Council/Seasonizer/Beamline stack.

It takes season data and produces:

- episode plans
- vertical shorts
- scene cards
- Bard narration scripts
- ElevenLabs voice payloads
- ffmpeg assembly plans
- Time War campaign slates with hook, audience, desired action, source receipt, field location, future tease, and falsifier
- 12-week Time War video schedules: 84 daily short frame tests + 12 weekly longform metadata plans

The Bard is not just a narrator. The Bard tracks transformation: who the player was, what changed, what wound was exposed, and what cliffhanger pulls the next season forward.

## Install

```bash
python3 -m pip install -e .
```

## Run synthetic example

```bash
bard-studio --season examples/season_01_summoning.json --output examples/season_01_package.json --dry-run-voice
```

## Narrative engine

The first campaign frame is `Dispatches From the Time War`.

- `docs/time-war-narrative-engine.md` — strategy and operating rules for shorts.
- `schemas/time_war_short_slate.schema.json` — machine-readable slate schema.
- `examples/time_war_short_slate.json` — first six-short campaign slate.
- `docs/time-war-12-week-schedule.md` — operating rules for the 12-week daily/weekly video loop.
- `schemas/time_war_12_week_schedule.schema.json` — machine-readable 84-short/12-longform schedule schema.
- `examples/time_war_12_week_schedule.json` — planned metadata for 84 daily frame tests and 12 weekly longform videos.

Every Time War short must have:

- a hook
- a target audience
- a desired action
- a Bard field location
- a source receipt
- a future tease
- a distribution hypothesis
- a falsifier

The desired action is always: visit the website and sign up to ride the time machine as part of the Time War. Use `{{TIME_MACHINE_SIGNUP_URL}}` until the live URL is known.

## Outputs

The package contains:

- `episodes`: long-form story structure
- `shorts`: vertical clips with hook/body/turn/CTA
- `scenes`: storyboardable scene units
- `voice`: ElevenLabs-ready Bard voice settings and payloads
- `assembly`: ffmpeg-oriented clip assembly instructions

## Privacy boundary

Commit public-safe synthetic examples only. Real archive outputs belong under `outputs/`, `media/`, or `*.private.*`. The Bard can tell the story without leaking the diary. A low bar, apparently still necessary.
