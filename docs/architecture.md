# Bard Season Studio Architecture

## Purpose

Convert season data into narrative media packages: episodes, shorts, scenes, narration, voice settings, and assembly plans.

## Pipeline

```text
Season data
  ↓
Story spine extraction
  ↓
Episode segmentation
  ↓
Shorts extraction
  ↓
Scene generation
  ↓
Bard narration
  ↓
ElevenLabs voice payloads
  ↓
Clip assembly plan
  ↓
Rendered media
```

## Inputs

A season object should contain:

- season id/title
- time window
- archetype emphasis
- source metadata
- key events
- lessons
- decision point
- cliffhanger / next season hook

## Bard personality

Dry, precise, lyrical when earned. The Bard does not hype. The Bard turns receipts into transformation.

Voice target: weary but intimate narrator; low register; slow-to-moderate pace; documentary campfire mood.

## Production surfaces

- Episode: 4-8 minute narrated arc.
- Short: 30-60 second vertical hook.
- Scene: 10-45 second visual/narrative unit.
- Assembly plan: deterministic instructions that can be rendered by ffmpeg or another video engine.

## Non-goals

This repo does not require real ElevenLabs credentials to run tests. Voice generation is optional and dry-run by default.
