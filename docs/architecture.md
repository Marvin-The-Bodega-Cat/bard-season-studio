# Bard Season Studio Architecture

## Purpose

Convert season data into narrative media packages: episodes, shorts, scenes, narration, voice settings, and assembly plans.

## Pipeline

```text
Season data + campaign slate
  ↓
Story spine extraction
  ↓
Time War narrative positioning
  ↓
Episode segmentation
  ↓
Shorts extraction with hook / audience / action / receipt / falsifier
  ↓
Scene generation from reusable Bard field locations
  ↓
Bard narration
  ↓
ElevenLabs voice payloads
  ↓
Clip assembly plan
  ↓
Rendered media
  ↓
Outcome log: signups, P+ replies, wrong-audience pull, reused phrases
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
- Campaign slate: a sequence of shorts with hook, target audience, desired action, field location, source receipt, future tease, distribution hypothesis, and falsifier.
- Assembly plan: deterministic instructions that can be rendered by ffmpeg or another video engine.

## Time War campaign layer

The first campaign is `Dispatches From the Time War`.

The desired action is not passive attention. The desired action is:

> Visit the website and sign up to ride the time machine as part of the Time War.

The Bard reports from recurring field locations:

- The Ruined Mall, 2031
- The Empty Reply Hall
- The Museum of Failed Futures
- The War Room Outside Time
- The Archive Engine Room
- The Broadcast Tower After Midnight
- The Recruitment Desk at the End of the Timeline

The Bard may mix seasons if each season has a role: origin, mutation, proof, warning, or omen. More than three seasons in one short is usually lore sludge.

## Non-goals

This repo does not require real ElevenLabs credentials to run tests. Voice generation is optional and dry-run by default.
